# ---------- main.py ----------

from service import *
from stats import show_stats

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
        print("8. Stats Report (NumPy)")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1": list_all()
        elif choice == "2": low_stock()
        elif choice == "3": add_product()
        elif choice == "4": update_stock()
        elif choice == "5": delete_product()
        elif choice == "6": total_value()
        elif choice == "7": apply_discount()
        elif choice == "8": show_stats()
        elif choice == "9":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice.\n")

if __name__ == "__main__":
    main()

