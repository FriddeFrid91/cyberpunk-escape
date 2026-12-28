from handheld import Handheld
from inventory import Inventory
from item import Item

def test_battery_powers_handheld():
    pocket = Inventory()
    pocket.add(Item("batteri", "Lite kallt."))
    handheld = Handheld()

    assert handheld.insert_battery(pocket) is True
    assert handheld.powered is True
    assert pocket.has("batteri") is False

def test_handheld_without_battery():
    pocket = Inventory()
    handheld = Handheld()
    assert handheld.insert_battery(pocket) is False
    assert handheld.powered is False
    assert pocket.has("batteri") is False