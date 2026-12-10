"""Waitlist entry model."""
from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class WaitlistEntry:
    entry_id: str
    resident_id: str
    property_id: str
    requested_room_type: str
    request_date: date
    status: str = "WAITING"
    allocated_bed_id: Optional[str] = None

    def allocate(self, bed_id):
        if self.status != "WAITING":
            raise ValueError("Entry is not waiting")
        if not bed_id:
            raise ValueError("Bed ID cannot be empty")
        self.allocated_bed_id = bed_id
        self.status = "ALLOCATED"

    def cancel(self):
        if self.status == "ALLOCATED":
            raise ValueError("Cannot cancel an allocated entry")
        if self.status != "WAITING":
            raise ValueError("Only waiting entries can be cancelled")
        self.status = "CANCELLED"
