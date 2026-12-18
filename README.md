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

## Why This Exists

Writers submitting manuscripts to agents and publishers often lose track of
who they've queried, when, and what the response was. Spreadsheets get messy,
sticky notes get lost, and follow-up deadlines slip by. Query Tracker gives
you a simple, private, local tool that lives right in your project folder.

## Installation

Requires Python 3.8+. No extra dependencies.

```bash
# Clone or download query_tracker.py, then run directly:
python3 query_tracker.py --help
```

## Usage

### Add a new submission

```bash
python3 query_tracker.py add \
  --date 2026-01-15 \
  --agent "Jane Doe Literary" \
  --manuscript "The Massive AI Manual" \
  --status sent \
  --response "Requested full manuscript"
```

Valid statuses: `pending`, `sent`, `rejected`, `accepted`, `withdrawn`.

### List all submissions

```bash
python3 query_tracker.py list
```

Output:

```
date       | agent             | manuscript            | status   | response
-----------+-------------------+-----------------------+----------+---------------------
2026-01-15 | Jane Doe Literary | The Massive AI Manual | sent     | Requested full
```

### Filter by status

```bash
python3 query_tracker.py list --status pending
```

### Sort results

```bash
python3 query_tracker.py list --sort date      # oldest first
python3 query_tracker.py list --sort agent     # alphabetical by agent
python3 query_tracker.py list --sort manuscript
```

### Update a submission (by index)

```bash
# First, list to see indices (0-based):
python3 query_tracker.py list

# Then update:
python3 query_tracker.py update 0 \
  --status accepted \
  --response "Offer received!"
```

You can update any field: `--date`, `--agent`, `--manuscript`, `--status`, `--response`.

### Show statistics

```bash
python3 query_tracker.py stats
```

Output:

```
Submission Summary
==================
  Pending     : 3
  Sent        : 2
  Rejected    : 5
  Accepted    : 1
  Withdrawn   : 0
  Total       : 11
```

### Export to CSV (for Excel, Google Sheets, Numbers)

```bash
python3 query_tracker.py export --format csv --out submissions.csv
```

### Export to JSON

```bash
python3 query_tracker.py export --format json --out submissions.json
```

## Data Storage

All data lives in `queries.json` in the current working directory. It's a
plain JSON array — you can back it up, copy it, or version-control it with
git. Nothing ever leaves your machine.

## Tests

Run the offline test suite:

```bash
python3 -m pytest -v
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

## Credits

Built with care by **Asdale Dynamics, LLC**. For more writer-friendly tools,
beginner AI guides, and practical publishing resources, visit
dylanasdale.github.io.
