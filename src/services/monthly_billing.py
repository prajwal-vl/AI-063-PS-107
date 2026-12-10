"""Build resident-wise monthly bills from the project's CSV inputs."""

from datetime import date
from decimal import Decimal

from src.config.rate_cards import MEAL_PLAN_ALIASES, get_meal_rate
from src.services.billing import generate_monthly_bill
from src.utils.dates import days_in_month, month_end, month_start
from src.utils.money import add_money, money


def _parse_date(value, field_name, *, optional=False):
    value = (value or "").strip()
    if not value and optional:
        return None
    if not value:
        raise ValueError(f"Missing required date: {field_name}")
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(
            f"Invalid date '{value}' in field '{field_name}'. Use YYYY-MM-DD."
        ) from exc


def _meal_plan_for_rate_card(plan):
    """Translate CSV plan labels to configured rate-card labels.

    The sample data uses STANDARD/PREMIUM while the provisional rate card
    currently defines TWO_MEALS/FULL. This mapping is configurable and must
    be confirmed against the team's approved pricing rules.
    """
    normalized = (plan or "NONE").strip().upper()
    return MEAL_PLAN_ALIASES.get(normalized, normalized)


def build_monthly_bills(data, year, month):
    """Return resident bills and vacant-room/unallocated electricity cost.

    Expected input is the dictionary returned by CSVLoader.load_all().
    Dates in CSV files must use YYYY-MM-DD. Electricity cost is calculated as
    (current_reading - previous_reading) * rate_per_unit.
    """
    start_of_month = month_start(year, month)
    end_of_month = month_end(year, month)

    residents = data.get("residents", [])
    events = data.get("events", [])
    meter_rows = data.get("meter_readings", [])

    resident_ids = {row["resident_id"] for row in residents}
    if len(resident_ids) != len(residents):
        raise ValueError("Duplicate resident_id found in residents.csv")

    # Build occupancy periods and electricity cost records once for the month.
    occupancy_records = []
    rent_periods_by_resident = {}
    for resident in residents:
        resident_id = resident["resident_id"]
        joined = _parse_date(resident.get("joining_date"), "joining_date")
        left = _parse_date(
            resident.get("leaving_date"), "leaving_date", optional=True
        ) or end_of_month

        if left < joined:
            raise ValueError(
                f"Resident {resident_id}: leaving_date precedes joining_date"
            )

        occupancy_records.append({
            "room_id": resident["room_id"],
            "resident_id": resident_id,
            "start_date": joined,
            "end_date": left,
        })
        rent_periods_by_resident[resident_id] = [{
            "room_type": resident["room_type"],
            "ac": resident["ac_type"].strip().upper() == "AC",
            "start_date": joined,
            "end_date": left,
        }]

    room_month_costs = []
    seen_room_months = set()
    month_days = days_in_month(year, month)
    for row in meter_rows:
        reading_date = _parse_date(row.get("reading_date"), "reading_date")
        if (reading_date.year, reading_date.month) != (year, month):
            continue

        room_month_key = (row["room_id"], year, month)
        if room_month_key in seen_room_months:
            raise ValueError(
                f"Multiple monthly meter readings found for room {row['room_id']} "
                f"in {year}-{month:02d}; consolidate or define reading periods"
            )
        seen_room_months.add(room_month_key)

        previous = Decimal(row["previous_reading"])
        current = Decimal(row["current_reading"])
        rate = Decimal(row["rate_per_unit"])
        units = current - previous
        if units < 0:
            raise ValueError(
                f"Meter reading {row.get('reading_id', '')}: current reading "
                "cannot be lower than previous reading"
            )
        if rate < 0:
            raise ValueError("Electricity rate cannot be negative")
        room_month_costs.append((row["room_id"], money(units * rate)))

    # The provided meter CSV has one cumulative reading per room per month.
    # Allocate its total cost day-by-day across the billing month. Residents
    # share each day's cost equally; vacant-day cost remains unallocated.
    electricity_exact = {}
    unallocated_exact = Decimal("0")
    for room_id, monthly_cost in room_month_costs:
        daily_cost = Decimal(monthly_cost) / Decimal(month_days)
        for day_number in range(1, month_days + 1):
            reading_day = date(year, month, day_number)
            occupants = sorted({
                record["resident_id"]
                for record in occupancy_records
                if record["room_id"] == room_id
                and record["start_date"] <= reading_day <= record["end_date"]
            })
            if not occupants:
                unallocated_exact += daily_cost
                continue
            share = daily_cost / Decimal(len(occupants))
            for resident_id in occupants:
                electricity_exact[resident_id] = (
                    electricity_exact.get(resident_id, Decimal("0")) + share
                )

    electricity_by_resident = {
        resident_id: money(amount)
        for resident_id, amount in electricity_exact.items()
    }
    unallocated_electricity = money(unallocated_exact)

    bills = []
    for resident in residents:
        resident_id = resident["resident_id"]
        meal_subscriptions = []
        addon_total = money(0)

        for event in events:
            if event.get("resident_id") != resident_id:
                continue

            event_type = event.get("event_type", "").strip().upper()
            event_start = _parse_date(event.get("start_date"), "event.start_date")
            event_end = _parse_date(
                event.get("end_date"), "event.end_date", optional=True
            ) or event_start

            if event_end < event_start:
                raise ValueError(
                    f"Event {event.get('event_id', '')}: end_date precedes start_date"
                )

            # Only events overlapping this billing month are relevant.
            if event_end < start_of_month or event_start > end_of_month:
                continue

            if event_type == "MEAL_SUBSCRIPTION":
                csv_plan = event.get("meal_plan", "NONE")
                rate_plan = _meal_plan_for_rate_card(csv_plan)
                # Fail clearly rather than silently under/over-charge.
                get_meal_rate(rate_plan)
                meal_subscriptions.append({
                    "plan": rate_plan,
                    "start_date": event_start,
                    "end_date": event_end,
                })
            elif event_type == "ADDON":
                # Add-on events are one-time charges on their start date.
                if start_of_month <= event_start <= end_of_month:
                    addon_total += money(event.get("amount", "0") or "0")

        bill = generate_monthly_bill(
            resident_id=resident_id,
            year=year,
            month=month,
            rent_periods=rent_periods_by_resident[resident_id],
            meal_subscriptions=meal_subscriptions,
            meter_readings=[],
            occupancy_records=occupancy_records,
            addons=addon_total,
        )
        bill["electricity"] = electricity_by_resident.get(resident_id, money(0))
        bill["total"] = add_money(
            bill["rent"], bill["meals"], bill["electricity"], bill["addons"]
        )
        bill["unallocated_electricity"] = unallocated_electricity
        bills.append(bill)

    unallocated = unallocated_electricity

    return {
        "billing_month": f"{year}-{month:02d}",
        "bills": bills,
        "unallocated_electricity": unallocated,
    }
