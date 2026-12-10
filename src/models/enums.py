"""Shared enumerations for domain models."""
from enum import Enum


class RoomType(str, Enum):
    SINGLE = "SINGLE"
    DOUBLE = "DOUBLE"
    TRIPLE = "TRIPLE"


class ACType(str, Enum):
    AC = "AC"
    NON_AC = "NON_AC"


class BedStatus(str, Enum):
    AVAILABLE = "AVAILABLE"
    OCCUPIED = "OCCUPIED"
    MAINTENANCE = "MAINTENANCE"


class MealPlan(str, Enum):
    STANDARD = "STANDARD"
    PREMIUM = "PREMIUM"


class EventType(str, Enum):
    MEAL_SUBSCRIPTION = "MEAL_SUBSCRIPTION"
    CHECK_IN = "CHECK_IN"
    CHECK_OUT = "CHECK_OUT"
    ABSENCE = "ABSENCE"
    ADDON = "ADDON"
    PAYMENT = "PAYMENT"
