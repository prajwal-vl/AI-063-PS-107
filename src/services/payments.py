"""Payment posting and resident ledger operations."""
from decimal import Decimal
from src.models.ledger import Ledger


def post_charge(ledger, amount, description='Monthly bill'):
    ledger.add_entry('CHARGE', Decimal(str(amount)), description)
    return ledger.get_balance()


def record_payment(ledger, payment, allow_overpayment=True):
    amount = Decimal(str(payment.amount))
    balance = ledger.get_balance()
    if not allow_overpayment and amount > balance:
        raise ValueError('Payment exceeds outstanding balance')
    ledger.add_entry('PAYMENT', amount, f'{payment.payment_mode}: {payment.reference}'.strip())
    return ledger.get_balance()


def payment_status(ledger):
    balance = ledger.get_balance()
    if balance > 0:
        return 'PARTIAL' if any(e['type'] in ('PAYMENT','CREDIT') for e in ledger.entries) else 'UNPAID'
    if balance < 0:
        return 'OVERPAID'
    return 'PAID'


def create_ledger(resident_id, ledger_id=None):
    return Ledger(ledger_id or f'LED-{resident_id}', resident_id)
