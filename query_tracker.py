#!/usr/bin/env python3
"""query_tracker.py — local-first CLI for writers tracking submissions to agents and publishers.

Tracks query date, agent/publisher, manuscript, status, and response notes in a
local JSON file. Exports to JSON or CSV. No network, no accounts, no secrets.
"""

import argparse
import csv
import json
import os
import sys

DATA_FILE = "queries.json"
VALID_STATUSES = {"pending", "sent", "rejected", "accepted", "withdrawn"}
FIELDS = ["date", "agent", "manuscript", "status", "response"]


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


def list_queries(status=None, path=DATA_FILE):
    """Return all queries, optionally filtered by status."""
    queries = load_queries(path)
    if status is not None:
        queries = [q for q in queries if q.get("status") == status]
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

    export_parser = subparsers.add_parser("export", help="Export queries to a file")
    export_parser.add_argument(
        "--format",
        choices=["json", "csv"],
        required=True,
        help="Export format",
    )
    export_parser.add_argument("--out", required=True, help="Output file path")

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
            queries = list_queries(status=args.status)
        except (OSError, ValueError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        print(format_table(queries))
        return 0

    if args.command == "export":
        try:
            export_queries(fmt=args.format, out=args.out)
        except (OSError, ValueError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        print(f"Exported {args.format} to {args.out}")
        return 0

    parser.print_help(sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
