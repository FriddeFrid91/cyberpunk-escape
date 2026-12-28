from inventory import Inventory
from item import Item

class Room:
    def __init__(self):
        self._items: list[Item] = []

    def take(self, item: Item)