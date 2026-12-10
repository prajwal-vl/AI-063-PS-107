"""Bed allocation with availability and duplicate-assignment checks."""
from src.models.bed import Bed
from src.models.enums import BedStatus
from src.models.occupancy import Occupancy


def allocate_bed(room, resident, occupancy_id, start_date):
    if resident.room_id != room.room_id:
        raise ValueError('Resident room does not match selected room')
    bed = next((b for b in room.beds if b.bed_id == resident.bed_id), None)
    if bed is None:
        raise ValueError('Resident bed does not exist in room')
    if bed.status != BedStatus.AVAILABLE:
        raise ValueError('Bed is not available')
    bed.occupy()
    return Occupancy(occupancy_id, resident.resident_id, bed.bed_id, start_date)


def release_bed(room, bed_id, end_date):
    bed = next((b for b in room.beds if b.bed_id == bed_id), None)
    if bed is None:
        raise ValueError('Bed not found')
    if bed.status != BedStatus.OCCUPIED:
        raise ValueError('Bed is not occupied')
    bed.vacate()
    return end_date


def find_available_beds(rooms):
    return [(room, bed) for room in rooms for bed in room.get_available_beds()]
