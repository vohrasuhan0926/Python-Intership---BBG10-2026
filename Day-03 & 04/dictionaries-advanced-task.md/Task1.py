# 1. Dictionary comprehension for products priced above 100
products = {
    "Pen": 25,
    "Notebook": 120,
    "Mouse": 450,
    "Eraser": 15,
    "Keyboard": 850,
    "Water Bottle": 180
}
expensive_products = {item: price for item, price in products.items() if price > 100}
print("1. Products above 100:", expensive_products)
