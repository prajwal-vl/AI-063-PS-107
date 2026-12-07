"""Persistence operations for properties."""
from src.repositories.base_repository import SQLiteRepository

class PropertyRepository(SQLiteRepository):
    def __init__(self, db_path='data/ps107.db'):
        super().__init__(db_path, 'properties')

    def save_property(self, property_obj):
        return self.save(property_obj.property_id, property_obj)

    def get_property(self, property_id):
        return self.get(property_id)

    def get_all_properties(self):
        return self.get_all()
