
"""Daily occupancy-based electricity cost allocation."""

from datetime import date

from src.utils.money import money, to_decimal, add_money


def calculate_electricity_charges(
    meter_readings,
    occupancy_records
):
    """
    Divide each room's daily electricity cost equally
    among residents occupying that room on that date.

    meter_readings example:
    [
        {
            "room_id": "R001",
            "date": date(2026, 11, 1),
            "cost": 120
        }
    ]

    occupancy_records example:
    [
        {
            "room_id": "R001",
            "resident_id": "RES001",
            "start_date": date(2026, 11, 1),
            "end_date": date(2026, 11, 30)
        }
    ]

    Returns:
        Dictionary mapping resident IDs to electricity charges.
    """

    charges = {}
    unallocated_cost = money(0)

    for reading in meter_readings:

        room_id = reading["room_id"]
        reading_date = reading["date"]
        daily_cost = to_decimal(reading["cost"])

        if not isinstance(reading_date, date):
            raise TypeError("Meter reading date must be a date object")

        if daily_cost < 0:
            raise ValueError("Electricity cost cannot be negative")

        occupants = []

        for record in occupancy_records:

            if record["room_id"] != room_id:
                continue

            if (
                record["start_date"]
                <= reading_date
                <= record["end_date"]
            ):
                resident_id = record["resident_id"]

                if resident_id not in occupants:
                    occupants.append(resident_id)

        occupants.sort()

        if not occupants:
            unallocated_cost = add_money(
                unallocated_cost,
                daily_cost
            )
            continue

        share = money(
            daily_cost / len(occupants)
        )

        allocated = money(0)

        for index, resident_id in enumerate(occupants):

            # Give any rounding remainder to the final resident.
            if index == len(occupants) - 1:
                resident_share = money(
                    daily_cost - allocated
                )
            else:
                resident_share = share

            charges[resident_id] = add_money(
                charges.get(resident_id, money(0)),
                resident_share
            )

            allocated = add_money(
                allocated,
                resident_share
            )

    return {
        "resident_charges": charges,
        "unallocated_cost": money(unallocated_cost)
    }
