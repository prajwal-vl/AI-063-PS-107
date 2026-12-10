"""Unit tests for meal plans."""

import unittest
from datetime import date
from decimal import Decimal

from src.services.meal_plan import calculate_meal_charges


class TestMealPlan(unittest.TestCase):

    def test_full_month_meal_plan(self):
        subscriptions = [{
            "plan": "FULL",
            "start_date": date(2026, 11, 1),
            "end_date": date(2026, 11, 30)
        }]

        result = calculate_meal_charges(
            subscriptions, 2026, 11
        )

        self.assertEqual(result, Decimal("6000.00"))

    def test_no_meal_plan(self):
        subscriptions = [{
            "plan": "NONE",
            "start_date": date(2026, 11, 1),
            "end_date": date(2026, 11, 30)
        }]

        result = calculate_meal_charges(
            subscriptions, 2026, 11
        )

        self.assertEqual(result, Decimal("0.00"))

    def test_half_month_meal_plan(self):
        subscriptions = [{
            "plan": "FULL",
            "start_date": date(2026, 11, 16),
            "end_date": date(2026, 11, 30)
        }]

        result = calculate_meal_charges(
            subscriptions, 2026, 11
        )

        self.assertEqual(result, Decimal("3000.00"))


if __name__ == "__main__":
    unittest.main()
