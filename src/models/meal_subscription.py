"""Resident meal-plan subscription model."""
from dataclasses import dataclass
from datetime import date
from typing import Optional
from src.models.enums import MealPlan


@dataclass
class MealSubscription:
    subscription_id: str
    resident_id: str
    plan: MealPlan
    start_date: date
    end_date: Optional[date] = None

    def __post_init__(self):
        if self.end_date is not None and self.end_date < self.start_date:
            raise ValueError("Invalid subscription dates")

    def is_active(self, check_date):
        return self.start_date <= check_date and (
            self.end_date is None or check_date <= self.end_date
        )
