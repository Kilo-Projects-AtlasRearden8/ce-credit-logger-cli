# STATUS

## What was built

A local-first Python CLI for nurses to log continuing-education (CE) hours,
courses, providers, and renewal dates for license renewal. Data is stored in a
local JSON file (`ce_entries.json` by default) and can be exported to CSV for
state audits. No account, subscription, API key, or network access required.

## Files

- `ce_logger/cli.py` — argparse CLI: `add`, `list`, `export`, `renewal`
- `ce_logger/models.py` — `Entry` and `RenewalGoal` data models
- `ce_logger/validators.py` — date (ISO calendar date) and hours (>0, <=24)
  validation plus whole-entry validation
- `ce_logger/storage.py` — read/append/write JSON storage
- `ce_logger/export.py` — CSV export with header row
- `tests/test_validators.py` — date logic and entry validation tests
- `tests/test_storage.py` — JSON round-trip and missing-file tests
- `tests/test_cli.py` — CLI end-to-end tests (add/list/export/renewal)
- `pyproject.toml` — package metadata and `ce-log` entry point
- `README.md` — usage instructions with copy-paste commands
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `idea.md` — STEP 0 problem framing with VERDICT: BUILD
- `.gitignore` — excludes bytecode, pytest cache, and the data file

## How to run it

```bash
# install (editable) — use --break-system-packages if required by your Python
pip install -e .

# add a CE entry
ce-log add --course "Opioid Prescribing Safety" --provider "Indiana Nurses CE" \
  --hours 2 --date 2026-02-10 --category opioid

# list entries with total hours
ce-log list

# export to CSV for an audit
ce-log export --out ce_hours.csv

# check progress toward a renewal goal
ce-log renewal --renewal-date 2026-12-31 --required-hours 30

# run tests
pytest
```

The package can also be run without installing:
`python3 -m ce_logger.cli <command> ...`

## Verification results

- `pytest`: 11 passed in 0.05s (validators, storage round-trip, CLI end-to-end)
- Manual CLI smoke test: add, list, export, and renewal all ran successfully
  and produced correct CSV output
- No stubs, TODOs, or placeholder content in the codebase
- No `.github/workflows` files; no API keys or personal data in any file

## Known gaps

- `pip install -e .` fails on this machine because the Python environment is
  externally managed (PEP 668); use `pip install --break-system-packages -e .`
  or run `python3 -m ce_logger.cli` directly instead.
- Storage is a single JSON file rewritten on each add — fine for personal use,
  not designed for concurrent writers.
- Entry categories are free text; there is no predefined category list or
  state-specific requirement validation beyond the renewal check.
