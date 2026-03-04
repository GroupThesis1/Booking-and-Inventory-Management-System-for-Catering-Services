import uuid

class BookingManager:
    """Handles catering bookings and integrates with inventory."""

    def __init__(self, inventory_manager):
        self.bookings = {}
        self.inventory_manager = inventory_manager

    def add_booking(self, customer, items):
        """Add a booking if inventory allows."""
        for item, qty in items.items():
            if not self.inventory_manager.check_availability(item, qty):
                raise ValueError(f"Item {item} not available in required quantity.")

        # Deduct inventory
        for item, qty in items.items():
            self.inventory_manager.remove_item(item, qty)

        booking_id = str(uuid.uuid4())
        self.bookings[booking_id] = {"customer": customer, "items": items}
        return booking_id

    def cancel_booking(self, booking_id):
        """Cancel booking and restore inventory."""
        if booking_id in self.bookings:
            booking = self.bookings.pop(booking_id)
            for item, qty in booking["items"].items():
                self.inventory_manager.add_item(item, qty)
        else:
            raise KeyError("Booking not found.")

    def list_bookings(self):
        """List all bookings with customer details."""
        return [
            f"{bid}: {data['customer'].get_details()}"
            for bid, data in self.bookings.items()
        ]