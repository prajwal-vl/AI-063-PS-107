"""Resident monthly bill model."""
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Bill:
    bill_id: str
    resident_id: str
    billing_month: str
    rent: Decimal = Decimal("0.00")
    meals: Decimal = Decimal("0.00")
    electricity: Decimal = Decimal("0.00")
    addons: Decimal = Decimal("0.00")

    def __post_init__(self):
        self.rent = Decimal(str(self.rent))
        self.meals = Decimal(str(self.meals))
        self.electricity = Decimal(str(self.electricity))
        self.addons = Decimal(str(self.addons))

    @property
    def total(self):
        return self.rent + self.meals + self.electricity + self.addons

    def get_bill_details(self):
        return {
            "bill_id": self.bill_id,
            "resident_id": self.resident_id,
            "billing_month": self.billing_month,
            "rent": self.rent,
            "meals": self.meals,
            "electricity": self.electricity,
            "addons": self.addons,
            "total": self.total,
        }
