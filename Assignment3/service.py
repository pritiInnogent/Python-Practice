# ---------- services.py ----------

from models import Product, FoodProduct

LOW_STOCK = 5

inventory = [
    Product("Rice", 10, 50.0, "shelf-1", {"grocery"}),
    FoodProduct("Milk", 4, 25.0, "shelf-2", {"grocery", "clearance"}, "2025-12-10"),
    Product("Soap", 3, 20.0, "shelf-3", {"grocery"}),
]

def list_all():
    print("\n--- Product List ---")
    for p in inventory:
        print(p.describe())
    print()

def low_stock():
    print("\n--- Low Stock Products ---")
    for p in inventory:
        if p.stock < LOW_STOCK:
            print(f"{p.name} (Stock: {p.stock})")
    print()

def add_product():
    name = input("Enter product name: ")
    stock = int(input("Enter stock: "))
    price = float(input("Enter price: "))
    location = input("Enter location: ")
    tags = input("Enter tags (comma separated): ").split(",")
    is_food = input("Is this a food product? (y/n): ").lower() == "y"

    if is_food:
        expiry = input("Enter expiry date (YYYY-MM-DD): ")
        product = FoodProduct(name, stock, price, location, tags, expiry)
    else:
        product = Product(name, stock, price, location, tags)

    inventory.append(product)
    print(f"{name} added successfully!\n")

def update_stock():
    name = input("Enter product name to update: ")
    for p in inventory:
        if p.name.lower() == name.lower():
            p.stock = int(input("Enter new stock: "))
            print("Stock updated successfully!\n")
            return
    print("Product not found.\n")

def delete_product():
    name = input("Enter product name to delete: ")
    for p in inventory:
        if p.name.lower() == name.lower():
            inventory.remove(p)
            print("Deleted successfully!\n")
            return
    print("Product not found.\n")

def total_value():
    total = sum(p.value() for p in inventory)
    print(f"\nTotal value of inventory: ₹{total}\n")

def apply_discount():
    print("\n--- Discounted Items (Tag: 'clearance') ---")
    for p in inventory:
        if "clearance" in p.tags:
            new_price = p.price * 0.5
            print(f"{p.name} | Old Price: ₹{p.price} | New Price: ₹{new_price}")
    print()
