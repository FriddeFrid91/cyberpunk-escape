from inventory import Inventory

class Handheld:
    def __init__(self):
        self.powered = False

    def insert_battery(self, inventory: Inventory) -> bool:
        if not inventory.remove("batteri"):
            return False
        self.powered = True
        return True