from inventory import Inventory
from item import Item

inventory = Inventory()
inventory.add(Item("batteri", "Lite kallt."))

print(inventory.get("batteri"))
print(inventory.get("passerkort"))
print(inventory.has("batteri"))
print(inventory.has("passerkort"))