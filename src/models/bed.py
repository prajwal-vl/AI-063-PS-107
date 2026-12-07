"""Bed domain model."""
from dataclasses import dataclass
from src.models.enums import BedStatus


@dataclass
class Bed:
    bed_id: str
    room_id: str
    status: BedStatus = BedStatus.AVAILABLE

    def occupy(self):
        if self.status != BedStatus.AVAILABLE:
            raise ValueError("Bed is not available")
        self.status = BedStatus.OCCUPIED

    def vacate(self):
        if self.status != BedStatus.OCCUPIED:
            raise ValueError("Bed is not occupied")
        self.status = BedStatus.AVAILABLE

    def mark_maintenance(self):
        self.status = BedStatus.MAINTENANCE
