"""Payment transaction model."""
from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass
class Payment:
    payment_id: str
    resident_id: str
    amount: Decimal
    payment_date: date
    payment_mode: str
    reference: str = ""

    def __post_init__(self):
        self.amount = Decimal(str(self.amount))
        if self.amount <= 0:
            raise ValueError("Payment amount must be positive")

    def get_details(self):
        return {
            "payment_id": self.payment_id,
            "resident_id": self.resident_id,
            "amount": self.amount,
            "payment_date": self.payment_date,
            "payment_mode": self.payment_mode,
            "reference": self.reference,
        }
