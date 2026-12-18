#!/usr/bin/env python3
"""query_tracker.py — local-first CLI for writers tracking submissions to agents and publishers.

Tracks query date, agent/publisher, manuscript, status, and response notes in a
local JSON file. Exports to JSON or CSV. No network, no accounts, no secrets.

Built for writers who want a simple, private way to stay on top of submissions.
"""

import argparse
import csv
import json
import os
import re
import sys
from datetime import datetime

DATA_FILE = "queries.json"
VALID_STATUSES = {"pending", "sent", "rejected", "accepted", "withdrawn"}
FIELDS = ["date", "agent", "manuscript", "status", "response"]
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def validate_date(date_str):
    """Return True if date_str matches YYYY-MM-DD and is a valid calendar date."""
    if not DATE_PATTERN.match(date_str):
        return False
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def load_queries(path=DATA_FILE):
    """Return the list of query records stored at path (empty list if missing)."""
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list):
        raise ValueError(f"corrupt data file {path}: expected a JSON list")
    return data


def save_queries(queries, path=DATA_FILE):
    """Persist the list of query records to path as JSON."""
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(queries, handle, indent=2)
        handle.write("\n")


def add_query(date, agent, manuscript, status, response="", path=DATA_FILE):
    """Append a query record and return it."""
    if not validate_date(date):
        raise ValueError(f"invalid date format: {date} (expected YYYY-MM-DD)")
    query = {
        "date": date,
        "agent": agent,
        "manuscript": manuscript,
        "status": status,
        "response": response,
    }
    queries = load_queries(path)
    queries.append(query)
    save_queries(queries, path)
    return query


def update_query(index, date=None, agent=None, manuscript=None, status=None, response=None, path=DATA_FILE):
    """Update a query record at the given index (0-based). Returns updated query or None if not found."""
    queries = load_queries(path)
    if index < 0 or index >= len(queries):
        return None
    query = queries[index]
    if date is not None:
        if not validate_date(date):
            raise ValueError(f"invalid date format: {date} (expected YYYY-MM-DD)")
        query["date"] = date
    if agent is not None:
        query["agent"] = agent
    if manuscript is not None:
        query["manuscript"] = manuscript
    if status is not None:
        if status not in VALID_STATUSES:
            raise ValueError(f"invalid status: {status}")
        query["status"] = status
    if response is not None:
        query["response"] = response
    save_queries(queries, path)
    return query


def list_queries(status=None, sort_by=None, path=DATA_FILE):
    """Return all queries, optionally filtered by status and sorted."""
    queries = load_queries(path)
    if status is not None:
        queries = [q for q in queries if q.get("status") == status]
    if sort_by == "date":
        queries = sorted(queries, key=lambda q: q.get("date", ""))
    elif sort_by == "agent":
        queries = sorted(queries, key=lambda q: q.get("agent", "").lower())
    elif sort_by == "manuscript":
        queries = sorted(queries, key=lambda q: q.get("manuscript", "").lower())
    return queries


def export_queries(fmt, out, path=DATA_FILE):
    """Export all queries to out in the given format (json or csv)."""
    queries = load_queries(path)
    if fmt == "json":
        with open(out, "w", encoding="utf-8") as handle:
            json.dump(queries, handle, indent=2)
            handle.write("\n")
    elif fmt == "csv":
        with open(out, "w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS)
            writer.writeheader()
            for query in queries:
                writer.writerow({field: query.get(field, "") for field in FIELDS})
    else:
        raise ValueError(f"unsupported export format: {fmt}")
    return queries


def get_stats(path=DATA_FILE):
    """Return a dict with counts by status."""
    queries = load_queries(path)
    stats = {s: 0 for s in VALID_STATUSES}
    for q in queries:
        st = q.get("status")
        if st in stats:
            stats[st] += 1
    stats["total"] = len(queries)
    return stats


def format_table(queries):
    """Render queries as a plain-text table for terminal display."""
    if not queries:
        return "No queries found."
    widths = {field: len(field) for field in FIELDS}
    for query in queries:
        for field in FIELDS:
            widths[field] = max(widths[field], len(str(query.get(field, ""))))
    header = " | ".join(field.ljust(widths[field]) for field in FIELDS)
    separator = "-+-".join("-" * widths[field] for field in FIELDS)
    rows = []
    for query in queries:
        rows.append(
            " | ".join(str(query.get(field, "")).ljust(widths[field]) for field in FIELDS)
        )
    return "\n".join([header, separator] + rows)


def format_stats(stats):
    """Render stats as a simple report."""
    lines = ["Submission Summary", "=================="]
    for status in sorted(VALID_STATUSES):
        lines.append(f"  {status.capitalize():12s}: {stats[status]}")
    lines.append(f"  {'Total':12s}: {stats['total']}")
    return "\n".join(lines)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="query_tracker.py",
        description="Track submissions to agents and publishers, local-first.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new query record")
    add_parser.add_argument("--date", required=True, help="Query date (YYYY-MM-DD)")
    add_parser.add_argument("--agent", required=True, help="Agent or publisher name")
    add_parser.add_argument("--manuscript", required=True, help="Manuscript or book title")
    add_parser.add_argument(
        "--status",
        required=True,
        choices=sorted(VALID_STATUSES),
        help="Submission status",
    )
    add_parser.add_argument("--response", default="", help="Response notes")

    list_parser = subparsers.add_parser("list", help="List query records")
    list_parser.add_argument(
        "--status",
        choices=sorted(VALID_STATUSES),
        help="Filter by status",
    )
    list_parser.add_argument(
        "--sort",
        choices=["date", "agent", "manuscript"],
        help="Sort results",
    )

    update_parser = subparsers.add_parser("update", help="Update an existing query by index")
    update_parser.add_argument("index", type=int, help="Index of query to update (0-based)")
    update_parser.add_argument("--date", help="New query date (YYYY-MM-DD)")
    update_parser.add_argument("--agent", help="New agent or publisher name")
    update_parser.add_argument("--manuscript", help="New manuscript or book title")
    update_parser.add_argument(
        "--status",
        choices=sorted(VALID_STATUSES),
        help="New submission status",
    )
    update_parser.add_argument("--response", help="New response notes")

    export_parser = subparsers.add_parser("export", help="Export queries to a file")
    export_parser.add_argument(
        "--format",
        choices=["json", "csv"],
        required=True,
        help="Export format",
    )
    export_parser.add_argument("--out", required=True, help="Output file path")

    stats_parser = subparsers.add_parser("stats", help="Show submission statistics")

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "add":
        try:
            query = add_query(
                date=args.date,
                agent=args.agent,
                manuscript=args.manuscript,
                status=args.status,
                response=args.response,
            )
        except (OSError, ValueError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        print(f"Added query: {query['date']} | {query['agent']} | {query['manuscript']} | {query['status']}")
        return 0

    if args.command == "list":
        try:
            queries = list_queries(status=args.status, sort_by=args.sort)
        except (OSError, ValueError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        print(format_table(queries))
        return 0

    if args.command == "update":
        try:
            updated = update_query(
                index=args.index,
                date=args.date,
                agent=args.agent,
                manuscript=args.manuscript,
                status=args.status,
                response=args.response,
            )
        except (OSError, ValueError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        if updated is None:
            print(f"error: no query at index {args.index}", file=sys.stderr)
            return 1
        print(f"Updated query {args.index}: {updated['date']} | {updated['agent']} | {updated['manuscript']} | {updated['status']}")
        return 0

    if args.command == "export":
        try:
            export_queries(fmt=args.format, out=args.out)
        except (OSError, ValueError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        print(f"Exported {args.format} to {args.out}")
        return 0

    if args.command == "stats":
        try:
            stats = get_stats()
        except (OSError, ValueError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        print(format_stats(stats))
        return 0

    parser.print_help(sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
