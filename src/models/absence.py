"""Resident absence records."""
from dataclasses import dataclass
from datetime import date


@dataclass
class Absence:
    absence_id: str
    resident_id: str
    start_date: date
    end_date: date
    reason: str = ""

    def __post_init__(self):
        if self.end_date < self.start_date:
            raise ValueError("Invalid absence dates")

    def get_absence_days(self):
        return (self.end_date - self.start_date).days + 1

    def includes_date(self, check_date):
        return self.start_date <= check_date <= self.end_date
