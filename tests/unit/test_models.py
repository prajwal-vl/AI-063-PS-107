from datetime import date
from decimal import Decimal
import pytest

from src.models.absence import Absence
from src.models.bed import Bed
from src.models.bill import Bill
from src.models.enums import ACType, BedStatus, MealPlan, RoomType
from src.models.event import Event
from src.models.ledger import Ledger
from src.models.meal_subscription import MealSubscription
from src.models.occupancy import Occupancy
from src.models.payment import Payment
from src.models.property import Property
from src.models.resident import Resident
from src.models.room import Room
from src.models.waitlist_entry import WaitlistEntry


def test_property_room_bed_relationship():
    prop = Property("P001", "Sunshine PG", "Bangalore")
    room = Room("101", "P001", RoomType.DOUBLE, ACType.AC)
    bed = Bed("B101", "101")
    prop.add_room(room)
    room.add_bed(bed)
    assert prop.get_room_count() == 1
    assert room.get_bed_count() == 1
    assert room.get_available_beds() == [bed]
    bed.occupy()
    assert bed.status == BedStatus.OCCUPIED
    assert room.get_available_beds() == []
    bed.vacate()
    assert bed.status == BedStatus.AVAILABLE


def test_property_rejects_room_from_other_property():
    prop = Property("P001", "Sunshine PG", "Bangalore")
    room = Room("101", "P002", RoomType.DOUBLE, ACType.AC)
    with pytest.raises(ValueError):
        prop.add_room(room)


def test_resident_active_and_checkout():
    resident = Resident("R001", "Aarav", "P001", "101", "B101", "DOUBLE", "AC", date(2026, 1, 1))
    assert resident.is_active(date(2026, 1, 10))
    resident.check_out(date(2026, 1, 20))
    assert not resident.is_active(date(2026, 1, 21))


def test_occupancy_and_meal_subscription_dates():
    occupancy = Occupancy("O1", "R1", "B1", date(2026, 1, 1), date(2026, 1, 10))
    subscription = MealSubscription("S1", "R1", MealPlan.STANDARD, date(2026, 1, 1), date(2026, 1, 10))
    assert occupancy.is_active(date(2026, 1, 10))
    assert not occupancy.is_active(date(2026, 1, 11))
    assert subscription.is_active(date(2026, 1, 5))


def test_bill_total():
    bill = Bill("BILL1", "R001", "2026-01", 1000, 500, 100, 50)
    assert bill.total == Decimal("1650")


def test_ledger_balance():
    ledger = Ledger("L1", "R001")
    ledger.add_entry("CHARGE", "1000.00", "Rent")
    ledger.add_entry("PAYMENT", "600.00", "UPI payment")
    assert ledger.get_balance() == Decimal("400.00")


def test_payment_positive_amount():
    payment = Payment("PAY1", "R001", "500", date(2026, 1, 5), "UPI")
    assert payment.amount == Decimal("500")
    with pytest.raises(ValueError):
        Payment("PAY2", "R001", "0", date(2026, 1, 5), "UPI")


def test_absence_duration():
    absence = Absence("A1", "R001", date(2026, 1, 2), date(2026, 1, 4))
    assert absence.get_absence_days() == 3
    assert absence.includes_date(date(2026, 1, 3))


def test_waitlist_allocation():
    entry = WaitlistEntry("W1", "R001", "P001", "DOUBLE", date(2026, 1, 1))
    entry.allocate("B101")
    assert entry.status == "ALLOCATED"
    assert entry.allocated_bed_id == "B101"
    with pytest.raises(ValueError):
        entry.cancel()


def test_event_duration():
    event = Event("E1", "R001", "MEAL_SUBSCRIPTION", date(2026, 1, 1), date(2026, 1, 31), "STANDARD", "0", "Monthly plan")
    assert event.get_duration() == 31
    assert event.amount == Decimal("0")
