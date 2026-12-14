# Stock checker

A Python tool that reads a stock list (CSV), finds every item at or below its reorder level, shows them most urgent first, and saves a reorder list ready to send to a supplier.

Built as week 1 of my path to becoming a Forward Deployed Engineer, based on the kind of stock tracking I do in pharmacy logistics.

## Features

- Reads stock from a CSV file
- Flags items at or below their reorder level, sorted by how short they are
- Groups items by category (Medicine, Hygiene, First aid…)
- Saves the results to `reorder_list.csv`
- Friendly messages instead of crashes for a missing file or bad numbers
- 5 automated tests with pytest

## How to run

You need Python 3.

```
python stock_checker.py
```

Example output:

```
5 item(s) need reordering:
- [Hygiene] Hand sanitiser 250ml: 8 left (reorder at 20, short by 12)
- [Medicine] Ibuprofen 200mg (24): 30 left (reorder at 40, short by 10)
- [Medicine] Cetirizine 10mg (30): 15 left (reorder at 25, short by 10)
- [Devices] Thermometer (digital): 5 left (reorder at 10, short by 5)
- [Medicine] Omeprazole 20mg (28): 22 left (reorder at 22, short by 0)
Saved to reorder_list.csv
```

## Run the tests

```
pip install pytest
python -m pytest
```

## CSV format

| Column | Meaning |
| --- | --- |
| item | Product name |
| category | Group, e.g. Medicine or Hygiene |
| quantity | How many are in stock |
| reorder_level | Reorder when stock falls to this number |

The sample data in `stock.csv` is made up.

## Roadmap

- [x] Week 1: Python basics, CSV in and out, error handling, tests
- [ ] Week 3: store stock in PostgreSQL and add a FastAPI endpoint, `GET /low-stock`
- [ ] Week 5: run it in Docker and deploy to the cloud
- [ ] Week 7: add an AI assistant that answers "What do I need to reorder?"
