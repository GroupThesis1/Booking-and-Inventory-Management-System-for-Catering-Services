from src.models.customer import Customer
from src.subsystem_core.inventory_manager import InventoryManager
from src.subsystem_core.booking_manager import BookingManager

# Setup inventory and booking system
inventory = InventoryManager()
inventory.add_item("Chicken", 50)
inventory.add_item("Rice", 100)
inventory.add_item("Drinks", 200)

booking_system = BookingManager(inventory)

# Create customer
customer1 = Customer("Juan Dela Cruz", "09123456789", "2026-03-15")

# Make a booking
booking_id = booking_system.add_booking(customer1, {"Chicken": 10, "Rice": 20})
print("Booking confirmed:", booking_id)

# List bookings
print("Current bookings:", booking_system.list_bookings())

# Show inventory after booking
print("Remaining inventory:", inventory.list_inventory())