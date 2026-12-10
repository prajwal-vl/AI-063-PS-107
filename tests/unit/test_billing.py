"""Unit tests for billing."""

import unittest
from datetime import date
from decimal import Decimal

from src.services.billing import calculate_rent


class TestRentCalculation(unittest.TestCase):

    def test_full_month_rent(self):
        periods = [{
            "room_type": "DOUBLE",
            "ac": False,
            "start_date": date(2026, 11, 1),
            "end_date": date(2026, 11, 30)
        }]

        result = calculate_rent(periods, 2026, 11)

        self.assertEqual(result, Decimal("9500.00"))

    def test_half_month_rent(self):
        periods = [{
            "room_type": "DOUBLE",
            "ac": False,
            "start_date": date(2026, 11, 16),
            "end_date": date(2026, 11, 30)
        }]

        result = calculate_rent(periods, 2026, 11)

        self.assertEqual(result, Decimal("4750.00"))

    def test_no_occupancy(self):
        result = calculate_rent([], 2026, 11)

        self.assertEqual(result, Decimal("0.00"))


if __name__ == "__main__":
    unittest.main()
