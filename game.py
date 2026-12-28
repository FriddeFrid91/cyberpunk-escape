from inventory import Inventory
from item import Item
from room import Room
from handheld import Handheld

room = Room()
room.items.add(Item("batteri", "Lite kallt."))
pocket = Inventory()
handheld = Handheld()

print(handheld.insert_battery(pocket))  # False, inget batteri än
print(room.take("batteri", pocket))     # True
print(handheld.insert_battery(pocket))  # True
print(handheld.powered)                 # True
print(pocket.has("batteri"))            # False