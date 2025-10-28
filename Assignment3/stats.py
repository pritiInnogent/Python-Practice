# ---------- stats.py ----------

import numpy as np
from service import inventory

def show_stats():
    print("\n--- Inventory Statistics ---")
    prices = np.array([p.price for p in inventory])
    stocks = np.array([p.stock for p in inventory])
    total_values = prices * stocks

    print(f"Average price of items: ₹{np.mean(prices):.2f}")
    print(f"Most expensive item price: ₹{np.max(prices):.2f}")
    print(f"Total count of all items in stock: {np.sum(stocks)}")
    print("\nIndividual product total values:")
    for p, val in zip(inventory, total_values):
        print(f"{p.name}: ₹{val:.2f}")

    # Tag-specific analysis
    tag = input("\nEnter tag for filtered stats (e.g. clearance): ").strip()
    filtered = [p for p in inventory if tag in p.tags]
    if filtered:
        prices_f = np.array([p.price for p in filtered])
        values_f = np.array([p.value() for p in filtered])
        print(f"\n--- Stats for Tag '{tag}' ---")
        print(f"Average Price: ₹{np.mean(prices_f):.2f}")
        print(f"Total Value: ₹{np.sum(values_f):.2f}")
    else:
        print(f"No products found with tag '{tag}'.")
    print()
