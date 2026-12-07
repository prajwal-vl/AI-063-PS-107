"""Money and currency utilities."""

"""Money and currency utilities."""

from decimal import Decimal, ROUND_HALF_UP


def to_decimal(value):
    """Convert a number or string to Decimal safely."""
    return Decimal(str(value))


def money(value):
    """Round an amount to two decimal places."""
    return to_decimal(value).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


def add_money(*amounts):
    """Add multiple monetary amounts."""
    total = sum(
        (to_decimal(amount) for amount in amounts),
        Decimal("0.00")
    )
    return money(total)


def prorate(monthly_amount, chargeable_days, total_days):
    """Calculate rent or meal charges for part of a month."""
    if total_days <= 0:
        raise ValueError("Total days must be greater than zero")

    if chargeable_days < 0 or chargeable_days > total_days:
        raise ValueError("Invalid chargeable days")

    result = (
        to_decimal(monthly_amount)
        * Decimal(chargeable_days)
        / Decimal(total_days)
    )

    return money(result)

