"""Property domain model."""
from dataclasses import dataclass, field


@dataclass
class Property:
    property_id: str
    property_name: str
    address: str
    rooms: list = field(default_factory=list)

    def __post_init__(self):
        if not self.property_id.strip():
            raise ValueError("Property ID cannot be empty")

    def add_room(self, room):
        if room.property_id != self.property_id:
            raise ValueError("Room belongs to another property")
        if any(item.room_id == room.room_id for item in self.rooms):
            raise ValueError("Room already exists")
        self.rooms.append(room)

    def get_room_count(self):
        return len(self.rooms)
