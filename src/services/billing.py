
"""Rent calculation and monthly billing services."""
from src.services.meal_plan import calculate_meal_charges
from src.services.electricity import calculate_electricity_charges
from datetime import date

from src.config.rate_cards import get_rent_rate
from src.utils.dates import (
    get_billing_period,
    overlap_days,
    days_in_month,
)
from src.utils.money import money, prorate, add_money


def calculate_rent(rent_periods, year, month):
    """
    Calculate rent for a resident during a billing month.

    rent_periods example:
    [
        {
            "room_type": "DOUBLE",
            "ac": False,
            "start_date": date(2026, 11, 1),
            "end_date": date(2026, 11, 30)
        }
    ]

    The dates are inclusive.
    """
    period_start, period_end = get_billing_period(year, month)
    total_days = days_in_month(year, month)

    total_rent = money(0)

    for period in rent_periods:
        start = period["start_date"]
        end = period["end_date"]

        if not isinstance(start, date) or not isinstance(end, date):
            raise TypeError("Rent period dates must be date objects")

        occupied_days = overlap_days(
            start,
            end,
            period_start,
            period_end
        )

        if occupied_days == 0:
            continue

        monthly_rate = get_rent_rate(
            period["room_type"],
            period["ac"]
        )

        period_rent = prorate(
            monthly_rate,
            occupied_days,
            total_days
        )

        total_rent = add_money(total_rent, period_rent)

    return total_rent

def generate_monthly_bill(
    resident_id,
    year,
    month,
    rent_periods,
    meal_subscriptions,
    meter_readings,
    occupancy_records,
    addons=0
):
    """
    Generate a monthly bill for one resident.

    Rent, meal and electricity charges are calculated
    separately and combined into one invoice.
    """

    rent = calculate_rent(
        rent_periods,
        year,
        month
    )

    meals = calculate_meal_charges(
        meal_subscriptions,
        year,
        month
    )

    electricity_result = calculate_electricity_charges(
        meter_readings,
        occupancy_records
    )

    electricity = electricity_result[
        "resident_charges"
    ].get(resident_id, money(0))

    addons = money(addons)

    total = add_money(
        rent,
        meals,
        electricity,
        addons
    )

    return {
        "resident_id": resident_id,
        "billing_month": f"{year}-{month:02d}",
        "rent": rent,
        "meals": meals,
        "electricity": electricity,
        "addons": addons,
        "total": total,
        "unallocated_electricity": electricity_result[
            "unallocated_cost"
        ]
    }
