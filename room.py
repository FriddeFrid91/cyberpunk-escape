from inventory import Inventory
from item import Item

class Room:
    def __init__(self):
        self.items = Inventory()

    def take(self, name: str, inventory: Inventory) -> bool:
        item = self.items.get(name)
        if item is None:
            return False
        # 1. lägg item i inventory
        inventory.add(item)
        # 2. ta bort det ur rummet
        self.items.remove(name)
        
        return True
