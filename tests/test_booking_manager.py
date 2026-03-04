import pytest
from src.subsystem_core.inventory_manager import InventoryManager
from src.subsystem_core.booking_manager import BookingManager
from src.models.customer import Customer

def test_add_booking_success():
    inv = InventoryManager()
    inv.add_item("Rice", 10)
    booking_system = BookingManager(inv)
    customer = Customer("Juan", "09123456789", "2026-03-15")
    booking_id = booking_system.add_booking(customer, {"Rice": 5})
    assert booking_id in booking_system.bookings

def test_add_booking_fail():
    inv = InventoryManager()
    booking_system = BookingManager(inv)
    customer = Customer("Maria", "09999999999", "2026-03-20")
    with pytest.raises(ValueError):
        booking_system.add_booking(customer, {"Chicken": 5})

def test_cancel_booking():
    inv = InventoryManager()
    inv.add_item("Drinks", 10)
    booking_system = BookingManager(inv)
    customer = Customer("Pedro", "08888888888", "2026-03-25")
    booking_id = booking_system.add_booking(customer, {"Drinks": 5})
    booking_system.cancel_booking(booking_id)
    assert "Drinks" in inv.inventory and inv.inventory["Drinks"] == 10