"""Domain event model loaded from events.csv."""
from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import Optional


@dataclass
class Event:
    event_id: str
    resident_id: str
    event_type: str
    start_date: date
    end_date: date
    meal_plan: Optional[str] = None
    amount: Decimal = Decimal("0.00")
    description: str = ""

    def __post_init__(self):
        self.amount = Decimal(str(self.amount))
        if self.end_date < self.start_date:
            raise ValueError("Invalid event dates")

    def get_duration(self):
        return (self.end_date - self.start_date).days + 1
