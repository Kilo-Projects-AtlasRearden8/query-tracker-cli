"""Tests for query_tracker.py — runs offline, no network or secrets required."""

import csv
import json
import os

import query_tracker


def test_add_and_load_query(tmp_path):
    data_file = tmp_path / "queries.json"
    query = query_tracker.add_query(
        date="2026-01-05",
        agent="Example Agent",
        manuscript="The Massive AI Manual",
        status="pending",
        response="",
        path=str(data_file),
    )
    assert query == {
        "date": "2026-01-05",
        "agent": "Example Agent",
        "manuscript": "The Massive AI Manual",
        "status": "pending",
        "response": "",
    }
    queries = query_tracker.load_queries(path=str(data_file))
    assert len(queries) == 1
    assert queries[0]["status"] == "pending"


def test_list_queries_filters_by_status(tmp_path):
    data_file = tmp_path / "queries.json"
    query_tracker.add_query(
        date="2026-01-05", agent="Agent A", manuscript="Book One",
        status="rejected", response="Pass", path=str(data_file),
    )
    query_tracker.add_query(
        date="2026-01-06", agent="Agent B", manuscript="Book One",
        status="pending", response="", path=str(data_file),
    )
    pending = query_tracker.list_queries(status="pending", path=str(data_file))
    assert len(pending) == 1
    assert pending[0]["agent"] == "Agent B"
    all_queries = query_tracker.list_queries(path=str(data_file))
    assert len(all_queries) == 2


def test_missing_data_file_returns_empty(tmp_path):
    data_file = tmp_path / "does_not_exist.json"
    assert query_tracker.load_queries(path=str(data_file)) == []


def test_export_json(tmp_path):
    data_file = tmp_path / "queries.json"
    out_file = tmp_path / "export.json"
    query_tracker.add_query(
        date="2026-02-01", agent="Agent C", manuscript="Book Two",
        status="accepted", response="Yes!", path=str(data_file),
    )
    query_tracker.export_queries(fmt="json", out=str(out_file), path=str(data_file))
    with open(out_file, "r", encoding="utf-8") as handle:
        exported = json.load(handle)
    assert len(exported) == 1
    assert exported[0]["status"] == "accepted"


def test_export_csv(tmp_path):
    data_file = tmp_path / "queries.json"
    out_file = tmp_path / "export.csv"
    query_tracker.add_query(
        date="2026-03-01", agent="Agent D", manuscript="Book Three",
        status="withdrawn", response="Withdrew", path=str(data_file),
    )
    query_tracker.export_queries(fmt="csv", out=str(out_file), path=str(data_file))
    with open(out_file, "r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
    assert len(rows) == 1
    assert rows[0]["manuscript"] == "Book Three"
    assert rows[0]["response"] == "Withdrew"


def test_format_table_empty():
    assert query_tracker.format_table([]) == "No queries found."


def test_format_table_non_empty(tmp_path):
    data_file = tmp_path / "queries.json"
    query_tracker.add_query(
        date="2026-04-01", agent="Agent E", manuscript="Book Four",
        status="sent", response="", path=str(data_file),
    )
    table = query_tracker.format_table(
        query_tracker.list_queries(path=str(data_file))
    )
    assert "Book Four" in table
    assert "Agent E" in table
    assert "sent" in table
