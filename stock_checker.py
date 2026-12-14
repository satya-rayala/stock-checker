"""Stock checker: lists items at or below their reorder level.

Usage:
    python stock_checker.py            # uses stock.csv
    python stock_checker.py other.csv  # uses another file

The CSV needs three columns: item, quantity, reorder_level.
"""
import csv
import sys


def load_stock(path):
    """Read the CSV file and return a list of rows (dictionaries)."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def low_stock(rows):
    """Return (item, quantity, reorder_level) for every item that needs reordering,
    most urgent first."""
    low = []
    for row in rows:
        qty = int(row["quantity"])
        reorder = int(row["reorder_level"])
        if qty <= reorder:
            low.append((row["item"], qty, reorder))
    return sorted(low, key=lambda x: x[1] - x[2])


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "stock.csv"
    items = low_stock(load_stock(path))
    if not items:
        print("All items are above their reorder level.")
        return
    print(f"{len(items)} item(s) need reordering:")
    for name, qty, reorder in items:
        print(f"- {name}: {qty} left (reorder at {reorder})")


if __name__ == "__main__":
    main()
