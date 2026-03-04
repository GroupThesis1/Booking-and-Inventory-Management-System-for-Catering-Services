import tkinter as tk
from tkinter import messagebox
from src.subsystem_core.inventory_manager import InventoryManager
from src.subsystem_core.booking_manager import BookingManager
from src.models.customer import Customer


class CateringGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Booking & Inventory Management System")

        # Initialize subsystem
        self.inventory = InventoryManager()
        self.booking_system = BookingManager(self.inventory)

        # --- Inventory Section ---
        tk.Label(root, text="Add Inventory Item").grid(row=0, column=0, columnspan=2)

        tk.Label(root, text="Item:").grid(row=1, column=0)
        self.item_entry = tk.Entry(root)
        self.item_entry.grid(row=1, column=1)

        tk.Label(root, text="Quantity:").grid(row=2, column=0)
        self.qty_entry = tk.Entry(root)
        self.qty_entry.grid(row=2, column=1)

        tk.Button(root, text="Add Item", command=self.add_item).grid(row=3, column=0, columnspan=2)

        # --- Booking Section ---
        tk.Label(root, text="Create Booking").grid(row=4, column=0, columnspan=2)

        tk.Label(root, text="Customer Name:").grid(row=5, column=0)
        self.name_entry = tk.Entry(root)
        self.name_entry.grid(row=5, column=1)

        tk.Label(root, text="Contact Info:").grid(row=6, column=0)
        self.contact_entry = tk.Entry(root)
        self.contact_entry.grid(row=6, column=1)

        tk.Label(root, text="Event Date:").grid(row=7, column=0)
        self.date_entry = tk.Entry(root)
        self.date_entry.grid(row=7, column=1)

        tk.Label(root, text="Booking Item:").grid(row=8, column=0)
        self.booking_item_entry = tk.Entry(root)
        self.booking_item_entry.grid(row=8, column=1)

        tk.Label(root, text="Quantity:").grid(row=9, column=0)
        self.booking_qty_entry = tk.Entry(root)
        self.booking_qty_entry.grid(row=9, column=1)

        tk.Button(root, text="Add Booking", command=self.add_booking).grid(row=10, column=0, columnspan=2)

        # --- Display Section ---
        tk.Button(root, text="Show Inventory", command=self.show_inventory).grid(row=11, column=0)
        tk.Button(root, text="Show Bookings", command=self.show_bookings).grid(row=11, column=1)

    def add_item(self):
        item = self.item_entry.get()
        qty = int(self.qty_entry.get())
        self.inventory.add_item(item, qty)
        messagebox.showinfo("Success", f"Added {qty} {item}(s) to inventory.")

    def add_booking(self):
        name = self.name_entry.get()
        contact = self.contact_entry.get()
        date = self.date_entry.get()
        item = self.booking_item_entry.get()
        qty = int(self.booking_qty_entry.get())

        customer = Customer(name, contact, date)
        try:
            booking_id = self.booking_system.add_booking(customer, {item: qty})
            messagebox.showinfo("Booking Confirmed", f"Booking ID: {booking_id}")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def show_inventory(self):
        inv = self.inventory.list_inventory()
        messagebox.showinfo("Inventory", str(inv))

    def show_bookings(self):
        bookings = self.booking_system.list_bookings()
        messagebox.showinfo("Bookings", "\n".join(bookings))

if __name__ == "__main__":
    root = tk.Tk()
    app = CateringGUI(root)
    root.mainloop()