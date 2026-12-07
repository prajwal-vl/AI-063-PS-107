
"""Day-wise resident meal-plan billing."""

from datetime import date

from src.config.rate_cards import get_meal_rate
from src.utils.dates import (
    get_billing_period,
    overlap_days,
    days_in_month,
)
from src.utils.money import money, prorate, add_money


def calculate_meal_charges(
    subscriptions,
    year,
    month
):
    """
    Calculate meal charges for a billing month.

    subscriptions example:
    [
        {
            "plan": "FULL",
            "start_date": date(2026, 11, 1),
            "end_date": date(2026, 11, 30)
        }
    ]

    Subscription dates are inclusive.
    """

    period_start, period_end = get_billing_period(year, month)
    total_days = days_in_month(year, month)

    total_charge = money(0)

    for subscription in subscriptions:

        start = subscription["start_date"]
        end = subscription["end_date"]

        if not isinstance(start, date) or not isinstance(end, date):
            raise TypeError("Subscription dates must be date objects")

        eligible_days = overlap_days(
            start,
            end,
            period_start,
            period_end
        )

        if eligible_days == 0:
            continue

        monthly_rate = get_meal_rate(
            subscription["plan"]
        )

        charge = prorate(
            monthly_rate,
            eligible_days,
            total_days
        )

        total_charge = add_money(
            total_charge,
            charge
        )

    return total_charge
