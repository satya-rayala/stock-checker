# Stock checker

A small Python tool that reads a stock list (CSV) and shows which items are at or below their reorder level, most urgent first.

This is week 1 of my path to becoming a Forward Deployed Engineer. Later versions will add a database, an API and an AI assistant that answers stock questions in plain English.

## How to run

You need Python 3.

```
python stock_checker.py
```

Example output:

```
5 item(s) need reordering:
- Hand sanitiser 250ml: 8 left (reorder at 20)
- Ibuprofen 200mg (24): 30 left (reorder at 40)
- Cetirizine 10mg (30): 15 left (reorder at 25)
- Thermometer (digital): 5 left (reorder at 10)
- Omeprazole 20mg (28): 22 left (reorder at 22)
```

## CSV format

| Column | Meaning |
| --- | --- |
| item | Product name |
| quantity | How many are in stock |
| reorder_level | Reorder when stock falls to this number |

The sample data in `stock.csv` is made up.

## Next steps

- [ ] Add tests with pytest
- [ ] Store stock in PostgreSQL
- [ ] Add a FastAPI endpoint: `GET /low-stock`
- [ ] Add an AI assistant that answers "What do I need to reorder?"
