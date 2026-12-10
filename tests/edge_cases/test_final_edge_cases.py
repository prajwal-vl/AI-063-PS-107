from datetime import date
from decimal import Decimal

import pytest

from src.models.bed import Bed
from src.models.enums import RoomType, ACType, BedStatus
from src.models.ledger import Ledger
from src.models.payment import Payment
from src.models.resident import Resident
from src.models.room import Room
from src.models.waitlist_entry import WaitlistEntry
from src.services.allocation import allocate_bed, release_bed
from src.services.payments import record_payment
from src.services.waitlist import next_waiting


def test_negative_ledger_entry_is_rejected():
    ledger = Ledger('L1', 'R1')
    with pytest.raises(ValueError):
        ledger.add_entry('CHARGE', '-1')


def test_overpayment_can_be_rejected():
    ledger = Ledger('L1', 'R1')
    ledger.add_entry('CHARGE', '500')
    payment = Payment('P1', 'R1', Decimal('600'), date(2026, 1, 5), 'UPI')
    with pytest.raises(ValueError, match='exceeds outstanding'):
        record_payment(ledger, payment, allow_overpayment=False)


def test_duplicate_bed_allocation_is_rejected():
    room = Room('RM1', 'P1', RoomType.DOUBLE, ACType.AC, [Bed('B1', 'RM1')])
    resident = Resident('R1', 'A', 'P1', 'RM1', 'B1', 'DOUBLE', 'AC', date(2026, 1, 1))
    allocate_bed(room, resident, 'O1', date(2026, 1, 1))
    with pytest.raises(ValueError, match='not available'):
        allocate_bed(room, resident, 'O2', date(2026, 1, 2))


def test_allocation_rejects_resident_room_mismatch():
    room = Room('RM1', 'P1', RoomType.DOUBLE, ACType.AC, [Bed('B1', 'RM1')])
    resident = Resident('R1', 'A', 'P1', 'RM2', 'B1', 'DOUBLE', 'AC', date(2026, 1, 1))
    with pytest.raises(ValueError, match='does not match'):
        allocate_bed(room, resident, 'O1', date(2026, 1, 1))


def test_release_of_available_bed_is_rejected():
    room = Room('RM1', 'P1', RoomType.DOUBLE, ACType.AC, [Bed('B1', 'RM1')])
    with pytest.raises(ValueError, match='not occupied'):
        release_bed(room, 'B1', date(2026, 1, 10))


def test_waitlist_returns_none_when_no_matching_request():
    entry = WaitlistEntry('W1', 'R1', 'P1', 'DOUBLE', date(2026, 1, 1))
    assert next_waiting([entry], property_id='P2', room_type='DOUBLE') is None
