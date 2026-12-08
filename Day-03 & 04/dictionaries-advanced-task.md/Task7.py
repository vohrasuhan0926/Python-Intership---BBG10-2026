# 7. Small Inventory System
inventory = {"Laptop": 10, "Mouse": 25, "Keyboard": 15}

def add_stock(item, qty):
    inventory[item] = inventory.get(item, 0) + qty
    print(f"   Added {qty} {item}(s). Current stock: {inventory[item]}")

def sell_item(item, qty):
    if item not in inventory:
        print(f"   Error: '{item}' does not exist in inventory!")
    elif inventory[item] < qty:
        print(f"   Error: Not enough stock for '{item}'. Available: {inventory[item]}")
    else:
        inventory[item] -= qty
        print(f"   Sold {qty} {item}(s). Remaining stock: {inventory[item]}")

print("7. Inventory System:")
add_stock("Mouse", 5)
sell_item("Laptop", 3)
sell_item("Tablet", 2)  # Product that does not exist
print("   Final Inventory:", inventory)