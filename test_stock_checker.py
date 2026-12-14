"""Tests for stock_checker.py. Run with:  python -m pytest"""
import csv

from stock_checker import low_stock, save_reorder_list


def test_finds_low_items_most_urgent_first():
    rows = [
        {"item": "A", "category": "Medicine", "quantity": "30", "reorder_level": "40"},
        {"item": "B", "category": "Hygiene", "quantity": "5", "reorder_level": "20"},
        {"item": "C", "category": "Medicine", "quantity": "100", "reorder_level": "10"},
    ]
    result = low_stock(rows)
    assert [x["item"] for x in result] == ["B", "A"]  # B is 15 short, A is 10 short
    assert result[0]["shortfall"] == 15


def test_nothing_low():
    rows = [{"item": "A", "category": "Medicine", "quantity": "50", "reorder_level": "10"}]
    assert low_stock(rows) == []


def test_item_exactly_at_reorder_level_counts_as_low():
    rows = [{"item": "A", "category": "Medicine", "quantity": "22", "reorder_level": "22"}]
    assert len(low_stock(rows)) == 1


def test_bad_number_is_skipped_not_crashed():
    rows = [
        {"item": "A", "category": "Medicine", "quantity": "lots", "reorder_level": "10"},
        {"item": "B", "category": "Medicine", "quantity": "1", "reorder_level": "10"},
    ]
    assert [x["item"] for x in low_stock(rows)] == ["B"]


def test_save_reorder_list(tmp_path):
    out = tmp_path / "reorder.csv"
    items = [{"item": "A", "category": "Medicine", "quantity": 1,
              "reorder_level": 10, "shortfall": 9}]
    save_reorder_list(items, out)
    with open(out, newline="", encoding="utf-8") as f:
        saved = list(csv.DictReader(f))
    assert saved[0]["item"] == "A"
    assert saved[0]["shortfall"] == "9"
