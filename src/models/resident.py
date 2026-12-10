"""Resident domain model."""
from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Resident:
    resident_id: str
    resident_name: str
    property_id: str
    room_id: str
    bed_id: str
    room_type: str
    ac_type: str
    joining_date: date
    leaving_date: Optional[date] = None

    def is_active(self, check_date=None):
        check_date = check_date or date.today()
        return self.joining_date <= check_date and (
            self.leaving_date is None or check_date <= self.leaving_date
        )

    def check_out(self, leaving_date):
        if leaving_date < self.joining_date:
            raise ValueError("Leaving date cannot precede joining date")
        self.leaving_date = leaving_date
