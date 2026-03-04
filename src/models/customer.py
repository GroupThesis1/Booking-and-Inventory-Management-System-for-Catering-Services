class Customer:
    """Represents a catering customer with booking details."""

    def __init__(self, name, contact_info, event_date):
        self.name = name
        self.contact_info = contact_info
        self.event_date = event_date

    def get_details(self):
        """Return formatted customer details."""
        return f"{self.name} ({self.contact_info}) - Event on {self.event_date}"