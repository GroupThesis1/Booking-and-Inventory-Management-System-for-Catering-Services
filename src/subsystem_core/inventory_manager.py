class InventoryManager:
    """Manages catering inventory items."""

    def __init__(self):
        self.inventory = {}

    def add_item(self, item, qty):
        """Add items to inventory."""
        self.inventory[item] = self.inventory.get(item, 0) + qty

    def remove_item(self, item, qty):
        """Remove items if available."""
        if item in self.inventory and self.inventory[item] >= qty:
            self.inventory[item] -= qty
        else:
            raise ValueError("Not enough stock or item missing.")

    def check_availability(self, item, qty):
        """Check if required quantity is available."""
        return self.inventory.get(item, 0) >= qty

    def list_inventory(self):
        """Return inventory summary."""
        return {item: qty for item, qty in self.inventory.items()}