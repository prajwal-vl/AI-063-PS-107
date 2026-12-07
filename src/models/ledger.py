"""Resident financial ledger model."""
from dataclasses import dataclass, field
from decimal import Decimal


@dataclass
class Ledger:
    ledger_id: str
    resident_id: str
    entries: list = field(default_factory=list)

    def add_entry(self, entry_type, amount, description=""):
        amount = Decimal(str(amount))
        if amount < 0:
            raise ValueError("Ledger amount cannot be negative")
        if entry_type not in ("CHARGE", "DEBIT", "PAYMENT", "CREDIT"):
            raise ValueError("Unsupported ledger entry type")
        self.entries.append({
            "type": entry_type,
            "amount": amount,
            "description": description,
        })

    def get_balance(self):
        balance = Decimal("0.00")
        for entry in self.entries:
            if entry["type"] in ("CHARGE", "DEBIT"):
                balance += entry["amount"]
            else:
                balance -= entry["amount"]
        return balance
