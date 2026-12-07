from datetime import date
from decimal import Decimal
import pytest
from src.models.bed import Bed
from src.models.bill import Bill
from src.models.enums import BedStatus, RoomType, ACType
from src.models.ledger import Ledger
from src.models.payment import Payment
from src.models.resident import Resident
from src.models.room import Room
from src.models.waitlist_entry import WaitlistEntry
from src.repositories.resident_repository import ResidentRepository
from src.services.allocation import allocate_bed, find_available_beds
from src.services.payments import post_charge, record_payment, payment_status
from src.services.waitlist import add_to_waitlist, next_waiting


def test_repository_round_trip(tmp_path):
    repo = ResidentRepository(tmp_path / 'test.db')
    resident = Resident('R1','A','P1','RM1','B1','SINGLE','AC',date(2026,1,1))
    repo.save_resident(resident)
    assert repo.get_resident('R1')['resident_name'] == 'A'


def test_charge_payment_and_status():
    ledger = Ledger('L1','R1')
    post_charge(ledger, '1000')
    assert payment_status(ledger) == 'UNPAID'
    p = Payment('P1','R1',Decimal('400'),date(2026,1,5),'UPI')
    assert record_payment(ledger,p) == Decimal('600')
    assert payment_status(ledger) == 'PARTIAL'
    p2 = Payment('P2','R1',Decimal('600'),date(2026,1,6),'CASH')
    record_payment(ledger,p2)
    assert payment_status(ledger) == 'PAID'


def test_allocation_and_waitlist_fifo():
    room = Room('RM1','P1',RoomType.DOUBLE,ACType.AC,[Bed('B1','RM1')])
    resident = Resident('R1','A','P1','RM1','B1','DOUBLE','AC',date(2026,1,1))
    occ = allocate_bed(room,resident,'O1',date(2026,1,1))
    assert occ.bed_id == 'B1' and room.beds[0].status == BedStatus.OCCUPIED
    assert find_available_beds([room]) == []
    waitlist=[]
    late=WaitlistEntry('W2','R2','P1','DOUBLE',date(2026,1,3))
    early=WaitlistEntry('W1','R3','P1','DOUBLE',date(2026,1,2))
    add_to_waitlist(waitlist,late); add_to_waitlist(waitlist,early)
    assert next_waiting(waitlist,'P1','DOUBLE').entry_id == 'W1'


def test_duplicate_waitlist_rejected():
    w=WaitlistEntry('W1','R1','P1','DOUBLE',date(2026,1,1))
    with pytest.raises(ValueError): add_to_waitlist([w],w)
