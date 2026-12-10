"""Unit tests for electricity billing."""

import unittest
from datetime import date
from decimal import Decimal

from src.services.electricity import calculate_electricity_charges


class TestElectricity(unittest.TestCase):

    def test_equal_sharing(self):
        readings = [{
            "room_id": "R001",
            "date": date(2026, 11, 1),
            "cost": 120
        }]

        occupants = [
            {
                "room_id": "R001",
                "resident_id": "RES001",
                "start_date": date(2026, 11, 1),
                "end_date": date(2026, 11, 30)
            },
            {
                "room_id": "R001",
                "resident_id": "RES002",
                "start_date": date(2026, 11, 1),
                "end_date": date(2026, 11, 30)
            },
            {
                "room_id": "R001",
                "resident_id": "RES003",
                "start_date": date(2026, 11, 1),
                "end_date": date(2026, 11, 30)
            }
        ]

        result = calculate_electricity_charges(
            readings, occupants
        )

        charges = result["resident_charges"]

        self.assertEqual(charges["RES001"], Decimal("40.00"))
        self.assertEqual(charges["RES002"], Decimal("40.00"))
        self.assertEqual(charges["RES003"], Decimal("40.00"))

    def test_vacant_room(self):
        readings = [{
            "room_id": "R001",
            "date": date(2026, 11, 1),
            "cost": 120
        }]

        result = calculate_electricity_charges(
            readings, []
        )

        self.assertEqual(
            result["unallocated_cost"],
            Decimal("120.00")
        )


if __name__ == "__main__":
    unittest.main()

