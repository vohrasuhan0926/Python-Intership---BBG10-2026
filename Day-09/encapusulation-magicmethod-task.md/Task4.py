#4. Point (__eq__ and __str__).

class Inventory:
    def __init__(self, items=None):
        self.items = items if items is not None else []

    def __len__(self):
        return len(self.items)

    def __getitem__(self, index):
        return self.items[index]

# Test
inv = Inventory(["Laptop", "Mouse", "Keyboard"])
print("Total items:", len(inv))
print("First item:", inv[0])