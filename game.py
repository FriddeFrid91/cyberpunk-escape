from dataclasses import dataclass

@dataclass
class Item:
    name: str
    description: str

class Inventory:
    def __init__(self):
        self._items: list[Item] = []

    def add(self, item: Item) -> None:
        self._items.append(item)

inventory = Inventory()
inventory.add(Item("batteri", "Lite kallt."))
print(inventory._items)