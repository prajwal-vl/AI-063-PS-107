"""Occupancy records for resident bed assignments."""
from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Occupancy:
    occupancy_id: str
    resident_id: str
    bed_id: str
    start_date: date
    end_date: Optional[date] = None

    def __post_init__(self):
        if self.end_date is not None and self.end_date < self.start_date:
            raise ValueError("Invalid occupancy dates")

    def is_active(self, check_date):
        return self.start_date <= check_date and (
            self.end_date is None or check_date <= self.end_date
        )
