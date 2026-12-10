"""Date and billing-period utilities."""

"""Date and billing-period utilities."""

import calendar
from datetime import date


def days_in_month(year, month):
    """Return the number of days in a month."""
    return calendar.monthrange(year, month)[1]


def month_start(year, month):
    """Return the first date of a month."""
    return date(year, month, 1)


def month_end(year, month):
    """Return the last date of a month."""
    return date(year, month, days_in_month(year, month))


def count_inclusive_days(start_date, end_date):
    """Count days including both start and end dates."""
    if end_date < start_date:
        return 0

    return (end_date - start_date).days + 1


def overlap_days(start1, end1, start2, end2):
    """Count inclusive days shared by two date ranges."""
    start = max(start1, start2)
    end = min(end1, end2)

    return count_inclusive_days(start, end)


def get_billing_period(year, month):
    """Return the start and end dates of a billing month."""
    return month_start(year, month), month_end(year, month)
