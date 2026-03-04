import pytest
from src.subsystem_core.inventory_manager import InventoryManager

def test_add_item():
    inv = InventoryManager()
    inv.add_item("Chicken", 10)
    assert inv.inventory["Chicken"] == 10

def test_remove_item_success():
    inv = InventoryManager()
    inv.add_item("Rice", 20)
    inv.remove_item("Rice", 5)
    assert inv.inventory["Rice"] == 15

def test_remove_item_fail():
    inv = InventoryManager()
    inv.add_item("Drinks", 2)
    with pytest.raises(ValueError):
        inv.remove_item("Drinks", 5)

def test_check_availability():
    inv = InventoryManager()
    inv.add_item("Chicken", 10)
    assert inv.check_availability("Chicken", 5) is True
    assert inv.check_availability("Chicken", 20) is False