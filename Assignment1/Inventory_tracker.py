# ---------- Assignment 1: Inventory Tracker (Single File) ----------

LOW_STOCK = 5

# Sample data
inventory = [
    {"name": "Rice", "stock": 10, "price": 50.0, "location": "shelf-1", "tags": {"grocery"}},
    {"name": "Soap", "stock": 3, "price": 20.0, "location": "shelf-2", "tags": {"grocery", "clearance"}},
    {"name": "Biscuits", "stock": 15, "price": 30.0, "location": "shelf-3", "tags": {"grocery"}},
]

def list_all():
    print("\n--- Product List ---")
    for p in inventory:
        print(f"{p['name']} | Stock: {p['stock']} | Price: ₹{p['price']} | Location: {p['location']} | Tags: {p['tags']}")
    print()

def low_stock():
    print("\n--- Low Stock Products ---")
    for p in inventory:
        if p["stock"] < LOW_STOCK:
            print(f"{p['name']} (Stock: {p['stock']})")
    print()

def add_product():
    name = input("Enter product name: ")
    stock = int(input("Enter stock quantity: "))
    price = float(input("Enter price: "))
    location = input("Enter location: ")
    tags = set(input("Enter tags (comma separated): ").split(","))
    inventory.append({"name": name, "stock": stock, "price": price, "location": location, "tags": tags})
    print(f"{name} added successfully!\n")

def update_stock():
    name = input("Enter product name to update: ")
    for p in inventory:
        if p["name"].lower() == name.lower():
            p["stock"] = int(input("Enter new stock: "))
            print("Stock updated successfully!\n")
            return
    print("Product not found.\n")

def delete_product():
    name = input("Enter product name to delete: ")
    for p in inventory:
        if p["name"].lower() == name.lower():
            inventory.remove(p)
            print("Product deleted successfully!\n")
            return
    print("Product not found.\n")

def total_value():
    total = sum(p["stock"] * p["price"] for p in inventory)
    print(f"\nTotal value of all products in stock: ₹{total}\n")

def apply_discount():
    print("\n--- Discounted Items (Tag: 'clearance') ---")
    for p in inventory:
        if "clearance" in p["tags"]:
            discounted = p["price"] * 0.5
            print(f"{p['name']} | Original: ₹{p['price']} | Discounted: ₹{discounted}")
    print()

def main():
    while True:
        print("----- Inventory Tracker Menu -----")
        print("1. List all products")
        print("2. Low stock warnings")
        print("3. Add product")
        print("4. Update stock")
        print("5. Delete product")
        print("6. Print total value")
        print("7. Apply discount by tag")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1": list_all()
        elif choice == "2": low_stock()
        elif choice == "3": add_product()
        elif choice == "4": update_stock()
        elif choice == "5": delete_product()
        elif choice == "6": total_value()
        elif choice == "7": apply_discount()
        elif choice == "8":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice, please try again.\n")

if __name__ == "__main__":
    main()
