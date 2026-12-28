from item import Item

class Inventory:
    def __init__(self):
        self._items: list[Item] = []

    def get(self, name: str) -> None:
        for item in self._items:
            if name == item.name:
                return item
        return None

    def add(self, item: Item) -> None:
        self._items.append(item)

    def has(self, name: str) -> bool:
        return self.get(name) is not None

    def remove(self, name: str) -> bool:
        for item in self._items:
            if name == item.name:
                self._items.remove(item)
                return True
        return False


inventory = Inventory()
inventory.add(Item("batteri", "Lite kallt."))
print(inventory._items)

