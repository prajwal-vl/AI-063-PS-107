"""Room domain model."""
from dataclasses import dataclass, field
from src.models.enums import RoomType, ACType, BedStatus


@dataclass
class Room:
    room_id: str
    property_id: str
    room_type: RoomType
    ac_type: ACType
    beds: list = field(default_factory=list)

    def add_bed(self, bed):
        if bed.room_id != self.room_id:
            raise ValueError("Bed belongs to another room")
        if any(item.bed_id == bed.bed_id for item in self.beds):
            raise ValueError("Bed already exists")
        self.beds.append(bed)

    def get_bed_count(self):
        return len(self.beds)

    def get_available_beds(self):
        return [bed for bed in self.beds if bed.status == BedStatus.AVAILABLE]
