
"""Fixed pricing configuration for PG billing."""

from decimal import Decimal

# Monthly room rent based on room type and AC availability.
RENT_RATES = {
    ("SINGLE", True): Decimal("18000.00"),
    ("SINGLE", False): Decimal("14000.00"),
    ("DOUBLE", True): Decimal("12000.00"),
    ("DOUBLE", False): Decimal("9500.00"),
    ("TRIPLE", True): Decimal("9000.00"),
    ("TRIPLE", False): Decimal("7000.00"),
}

# Monthly meal-plan prices.
MEAL_RATES = {
    "NONE": Decimal("0.00"),
    "BREAKFAST": Decimal("2000.00"),
    "TWO_MEALS": Decimal("4500.00"),
    "FULL": Decimal("6000.00"),
}

# Provisional aliases used by the supplied sample events.csv.
# Confirm these mappings and the underlying rates with the project team.
MEAL_PLAN_ALIASES = {
    "STANDARD": "TWO_MEALS",
    "PREMIUM": "FULL",
}

CURRENCY = "INR"

# Deposit is two months' rent.
DEPOSIT_MONTHS = 2

# Electricity allocation method.
ELECTRICITY_ALLOCATION = "EQUAL_DAILY_OCCUPANCY"


def get_rent_rate(room_type, ac):
    """Return monthly rent for a room type and AC option."""

    if isinstance(ac, str):
        ac = ac.strip().lower() in ("true", "yes", "1")

    key = (str(room_type).strip().upper(), ac)

    if key not in RENT_RATES:
        raise ValueError(f"Invalid room configuration: {key}")

    return RENT_RATES[key]


def get_meal_rate(plan):
    """Return monthly price for a meal plan."""
    key = str(plan).upper()

    if key not in MEAL_RATES:
        raise ValueError(f"Invalid meal plan: {key}")

    return MEAL_RATES[key]
