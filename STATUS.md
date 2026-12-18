# STATUS

## What Was Built

A local-first Python CLI (`query_tracker.py`) for writers tracking submissions to agents and publishers.

Features:
- **Add queries**: `python3 query_tracker.py add --date YYYY-MM-DD --agent "Name" --manuscript "Title" --status pending|sent|rejected|accepted|withdrawn [--response "notes"]`
- **List queries**: `python3 query_tracker.py list [--status STATUS] [--sort date|agent|manuscript]`
- **Update queries**: `python3 query_tracker.py update INDEX [--date] [--agent] [--manuscript] [--status] [--response]`
- **Statistics**: `python3 query_tracker.py stats` — summary counts by status
- **Export**: `python3 query_tracker.py export --format json|csv --out FILE`
- Date validation (YYYY-MM-DD format, real calendar dates)
- Local JSON storage (`queries.json` in working directory)
- CSV export compatible with Excel, Google Sheets, Numbers
- 16 offline pytest tests covering add, list, filter, sort, update, stats, export, edge cases, validation
- MIT License with copyright: "Copyright (c) 2026 Asdale Dynamics, LLC"
- README with Usage section containing copy-paste commands, warm tone, examples
- Credits Asdale Dynamics, LLC in README

Files created:
- `query_tracker.py` — main CLI module (~10KB)
- `tests/test_query_tracker.py` — 16 pytest tests
- `README.md` — usage docs with examples
- `LICENSE` — MIT license
- `idea.md` — quality gate idea document
- `STATUS.md` — this file

## How to Run

```bash
# Add a query
python3 query_tracker.py add --date 2026-01-15 --agent "Jane Doe Literary" --manuscript "The Massive AI Manual" --status sent --response "Requested full"

# List all (with optional filter and sort)
python3 query_tracker.py list
python3 query_tracker.py list --status pending --sort date

# Update a query (index from list output, 0-based)
python3 query_tracker.py update 0 --status accepted --response "Offer received!"

# Show statistics
python3 query_tracker.py stats

# Export to CSV
python3 query_tracker.py export --format csv --out submissions.csv

# Export to JSON
python3 query_tracker.py export --format json --out submissions.json

# Run tests
python3 -m pytest -v
```

## Verification Results

- All 16 pytest tests pass (0.07s, Python 3.13.5, pytest 9.1.1)
- CLI add/list/update/stats/export commands work end-to-end
- Date validation rejects invalid formats (MM-DD-YYYY, invalid month/day)
- Status validation rejects invalid statuses
- Sorting works by date, agent, manuscript
- CSV export produces valid headers and data
- JSON export produces valid JSON
- No stubs, TODOs, or placeholder content
- README has Usage section with copy-paste commands and examples
- LICENSE contains exact copyright line: "Copyright (c) 2026 Asdale Dynamics, LLC"
- README credits Asdale Dynamics, LLC with warm, polished tone
- Git initialized and committed (no Co-authored-by trailers)
- No secrets, no .github/workflows, no personal data

## Known Gaps

- No delete command (scope kept focused)
- No interactive mode or TUI
- No reminders or follow-up date tracking
- No config file for custom data file location
- No shell completions or man page
- Single data file per directory (no multi-project support)
- No import from CSV/JSON (export only)