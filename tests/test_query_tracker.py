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


def test_add_query_validates_date(tmp_path):
    data_file = tmp_path / "queries.json"
    try:
        query_tracker.add_query(
            date="05-01-2026",
            agent="Agent",
            manuscript="Book",
            status="pending",
            path=str(data_file),
        )
        assert False, "should have raised ValueError"
    except ValueError as e:
        assert "invalid date format" in str(e)
    try:
        query_tracker.add_query(
            date="2026-13-01",
            agent="Agent",
            manuscript="Book",
            status="pending",
            path=str(data_file),
        )
        assert False, "should have raised ValueError"
    except ValueError as e:
        assert "invalid date format" in str(e)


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


def test_list_queries_sorts_by_date(tmp_path):
    data_file = tmp_path / "queries.json"
    query_tracker.add_query(
        date="2026-01-10", agent="Agent A", manuscript="Book One",
        status="pending", response="", path=str(data_file),
    )
    query_tracker.add_query(
        date="2026-01-05", agent="Agent B", manuscript="Book Two",
        status="pending", response="", path=str(data_file),
    )
    sorted_queries = query_tracker.list_queries(sort_by="date", path=str(data_file))
    assert sorted_queries[0]["date"] == "2026-01-05"
    assert sorted_queries[1]["date"] == "2026-01-10"


def test_list_queries_sorts_by_agent(tmp_path):
    data_file = tmp_path / "queries.json"
    query_tracker.add_query(
        date="2026-01-05", agent="Zebra Agent", manuscript="Book One",
        status="pending", response="", path=str(data_file),
    )
    query_tracker.add_query(
        date="2026-01-06", agent="Alpha Agent", manuscript="Book Two",
        status="pending", response="", path=str(data_file),
    )
    sorted_queries = query_tracker.list_queries(sort_by="agent", path=str(data_file))
    assert sorted_queries[0]["agent"] == "Alpha Agent"
    assert sorted_queries[1]["agent"] == "Zebra Agent"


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


def test_update_query(tmp_path):
    data_file = tmp_path / "queries.json"
    query_tracker.add_query(
        date="2026-01-05", agent="Agent A", manuscript="Book One",
        status="pending", response="", path=str(data_file),
    )
    updated = query_tracker.update_query(
        index=0, status="rejected", response="Not a fit",
        path=str(data_file),
    )
    assert updated is not None
    assert updated["status"] == "rejected"
    assert updated["response"] == "Not a fit"
    queries = query_tracker.load_queries(path=str(data_file))
    assert queries[0]["status"] == "rejected"


def test_update_query_invalid_index(tmp_path):
    data_file = tmp_path / "queries.json"
    updated = query_tracker.update_query(
        index=5, status="rejected", path=str(data_file),
    )
    assert updated is None


def test_update_query_validates_date(tmp_path):
    data_file = tmp_path / "queries.json"
    query_tracker.add_query(
        date="2026-01-05", agent="Agent A", manuscript="Book One",
        status="pending", response="", path=str(data_file),
    )
    try:
        query_tracker.update_query(index=0, date="invalid", path=str(data_file))
        assert False, "should have raised ValueError"
    except ValueError as e:
        assert "invalid date format" in str(e)


def test_update_query_validates_status(tmp_path):
    data_file = tmp_path / "queries.json"
    query_tracker.add_query(
        date="2026-01-05", agent="Agent A", manuscript="Book One",
        status="pending", response="", path=str(data_file),
    )
    try:
        query_tracker.update_query(index=0, status="invalid_status", path=str(data_file))
        assert False, "should have raised ValueError"
    except ValueError as e:
        assert "invalid status" in str(e)


def test_get_stats(tmp_path):
    data_file = tmp_path / "queries.json"
    query_tracker.add_query(
        date="2026-01-05", agent="Agent A", manuscript="Book One",
        status="pending", response="", path=str(data_file),
    )
    query_tracker.add_query(
        date="2026-01-06", agent="Agent B", manuscript="Book Two",
        status="rejected", response="Pass", path=str(data_file),
    )
    query_tracker.add_query(
        date="2026-01-07", agent="Agent C", manuscript="Book Three",
        status="rejected", response="Pass", path=str(data_file),
    )
    stats = query_tracker.get_stats(path=str(data_file))
    assert stats["total"] == 3
    assert stats["pending"] == 1
    assert stats["rejected"] == 2
    assert stats["accepted"] == 0


def test_format_stats():
    stats = {"total": 5, "pending": 2, "sent": 1, "rejected": 1, "accepted": 1, "withdrawn": 0}
    out = query_tracker.format_stats(stats)
    assert "Submission Summary" in out
    assert "Pending" in out
    assert "2" in out