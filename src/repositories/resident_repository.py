"""Persistence operations for residents."""
from src.repositories.base_repository import SQLiteRepository

class ResidentRepository(SQLiteRepository):
    def __init__(self, db_path='data/ps107.db'):
        super().__init__(db_path, 'residents')

    def save_resident(self, resident):
        return self.save(resident.resident_id, resident)

    def get_resident(self, resident_id):
        return self.get(resident_id)

    def get_all_residents(self):
        return self.get_all()

    def delete_resident(self, resident_id):
        return self.delete(resident_id)
