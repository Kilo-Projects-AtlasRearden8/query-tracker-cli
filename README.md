# Query Tracker CLI

A small, local-first command-line tool for writers tracking submissions to
agents and publishers. Record the query date, agent or publisher, manuscript,
status, and response notes in a local JSON file, then export to JSON or CSV.
No accounts, no network, no secrets.

Built and maintained by **Asdale Dynamics, LLC** (Indiana, formed Oct 2026)
— beginner-friendly AI education, books, and practical tools for authors and
small businesses. Credit: Dylan Asdale, registered nurse turned AI author and
founder of Asdale Dynamics, LLC. See also *The Massive AI Manual* and
dylanasdale.github.io.

## Usage

Run with Python 3:

```bash
python3 query_tracker.py add --date 2026-01-05 --agent "Example Agent" --manuscript "The Massive AI Manual" --status pending
```

List all queries:

```bash
python3 query_tracker.py list
```

List only pending queries:

```bash
python3 query_tracker.py list --status pending
```

Export to JSON:

```bash
python3 query_tracker.py export --format json --out queries_export.json
```

Export to CSV (opens in Excel, Google Sheets, Numbers):

```bash
python3 query_tracker.py export --format csv --out queries_export.csv
```

Valid statuses: `pending`, `sent`, `rejected`, `accepted`, `withdrawn`.

Data is stored locally in `queries.json` in the current folder. Nothing is
ever sent over the network.

## Tests

Run the offline test suite:

```bash
python3 -m pytest
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.
