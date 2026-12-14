"""Stock checker: lists items at or below their reorder level.

Usage:
    python stock_checker.py                 # reads stock.csv
    python stock_checker.py other.csv       # reads another file

The CSV needs four columns: item, category, quantity, reorder_level.
Items that need reordering are printed (most urgent first) and saved
to reorder_list.csv.
"""
import csv
import sys

OUTPUT_FILE = "reorder_list.csv"


def load_stock(path):
    """Read the CSV file and return a list of rows (dictionaries).

    Raises FileNotFoundError if the file does not exist.
    """
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def low_stock(rows):
    """Return the items that need reordering, most urgent first.

    Each result is a dictionary with item, category, quantity,
    reorder_level and shortfall (how many below the reorder level).
    Rows with a missing or non-number quantity are skipped with a warning.
    """
    low = []
    for row in rows:
        try:
            qty = int(row["quantity"])
            reorder = int(row["reorder_level"])
        except (ValueError, KeyError, TypeError):
            print(f"Warning: skipped a row with bad numbers: {row}")
            continue
        if qty <= reorder:
            low.append({
                "item": row.get("item", "Unknown item"),
                "category": row.get("category", "Uncategorised"),
                "quantity": qty,
                "reorder_level": reorder,
                "shortfall": reorder - qty,
            })
    # Biggest shortfall first = most urgent first
    return sorted(low, key=lambda x: x["shortfall"], reverse=True)


def save_reorder_list(items, path=OUTPUT_FILE):
    """Save the items that need reordering to a CSV file."""
    fields = ["item", "category", "quantity", "reorder_level", "shortfall"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(items)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "stock.csv"

    try:
        rows = load_stock(path)
    except FileNotFoundError:
        print(f"Sorry, I can't find '{path}'. Check the file name and try again.")
        return

    items = low_stock(rows)
    if not items:
        print("All items are above their reorder level.")
        return

    print(f"{len(items)} item(s) need reordering:")
    for x in items:
        print(f"- [{x['category']}] {x['item']}: {x['quantity']} left "
              f"(reorder at {x['reorder_level']}, short by {x['shortfall']})")

    save_reorder_list(items)
    print(f"Saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
