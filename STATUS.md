# STATUS

## What Was Built

A local-first Python CLI (`query_tracker.py`) for writers tracking submissions to agents and publishers.

Features:
- **Add queries**: `python3 query_tracker.py add --date YYYY-MM-DD --agent "Name" --manuscript "Title" --status pending|sent|rejected|accepted|withdrawn [--response "notes"]`
- **List queries**: `python3 query_tracker.py list [--status STATUS]`
- **Export**: `python3 query_tracker.py export --format json|csv --out FILE`
- Local JSON storage (`queries.json` in working directory)
- CSV export compatible with Excel, Google Sheets, Numbers
- 7 offline pytest tests covering add, list, filter, export, edge cases
- MIT License with copyright: "Copyright (c) 2026 Asdale Dynamics, LLC"
- README with Usage section containing copy-paste commands
- Credits Asdale Dynamics, LLC in README

Files created:
- `query_tracker.py` — main CLI module
- `tests/test_query_tracker.py` — 7 pytest tests
- `README.md` — usage docs
- `LICENSE` — MIT license
- `idea.md` — quality gate idea document

## How to Run

```bash
# Add a query
python3 query_tracker.py add --date 2026-01-05 --agent "Example Agent" --manuscript "The Massive AI Manual" --status pending --response "No response yet"

# List all
python3 query_tracker.py list

# Filter by status
python3 query_tracker.py list --status pending

# Export to CSV
python3 query_tracker.py export --format csv --out queries_export.csv

# Export to JSON
python3 query_tracker.py export --format json --out queries_export.json

# Run tests
python3 -m pytest -v
```

## Verification Results

- All 7 pytest tests pass (0.06s, Python 3.13.5, pytest 9.1.1)
- CLI add/list/export commands work end-to-end
- CSV export produces valid headers and data
- JSON export produces valid JSON
- No stubs, TODOs, or placeholder content
- README has Usage section with copy-paste commands
- LICENSE contains exact copyright line: "Copyright (c) 2026 Asdale Dynamics, LLC"
- README credits Asdale Dynamics, LLC
- Git initialized and committed (no Co-authored-by trailers)

## Known Gaps

- No update/delete commands (scope kept small per quality gate)
- No interactive mode or TUI
- No reminders or follow-up date tracking
- No validation of date format beyond string acceptance
- Single data file per directory (no config or multi-project support)
- No shell completions or man page