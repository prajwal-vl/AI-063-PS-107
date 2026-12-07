"""Persistence operations for payments."""
from src.repositories.base_repository import SQLiteRepository

class PaymentRepository(SQLiteRepository):
    def __init__(self, db_path='data/ps107.db'):
        super().__init__(db_path, 'payments')

    def save_payment(self, payment):
        return self.save(payment.payment_id, payment)

    def get_payment(self, payment_id):
        return self.get(payment_id)

    def get_all_payments(self):
        return self.get_all()
