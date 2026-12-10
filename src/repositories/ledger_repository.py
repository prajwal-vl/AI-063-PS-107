"""Persistence operations for resident ledgers."""
from src.repositories.base_repository import SQLiteRepository

class LedgerRepository(SQLiteRepository):
    def __init__(self, db_path='data/ps107.db'):
        super().__init__(db_path, 'ledgers')

    def save_ledger(self, ledger):
        return self.save(ledger.ledger_id, ledger)

    def get_ledger(self, ledger_id):
        return self.get(ledger_id)

    def get_all_ledgers(self):
        return self.get_all()
