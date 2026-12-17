# CE Credit Logger CLI

Local-first command-line tool for nurses to log continuing-education (CE) hours,
courses, providers, and renewal dates for license renewal. Data is stored in a
local JSON file; export to CSV for state audits. No account, no subscription, no
network required.

Built and maintained by **Asdale Dynamics, LLC** (Indiana) — beginner-friendly,
plain-English tools that work offline.

## Usage

Install in editable mode:

```bash
pip install -e .
```

Add a CE entry:

```bash
ce-log add --course "Opioid Prescribing Safety" --provider "Indiana Nurses CE" \
  --hours 2 --date 2026-02-10 --category opioid
```

List all entries with a running total:

```bash
ce-log list
```

Export entries to CSV for a license audit:

```bash
ce-log export --out ce_hours.csv
```

Check progress toward a renewal goal:

```bash
ce-log renewal --renewal-date 2026-12-31 --required-hours 30
```

Run the test suite:

```bash
pytest
```

## Commands

- `add` — record a CE entry (course, provider, hours, date, category). Dates are validated as real calendar dates and hours must be greater than zero.
- `list` — print all entries and total hours.
- `export` — write all entries to a CSV file.
- `renewal` — show completed vs. required hours before a renewal date.

## Storage

Entries are stored in `ce_entries.json` in the current folder by default. Use
`--storage <path>` with any command to keep the log somewhere else. All data
stays on your machine; nothing is ever sent over the network.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

## About

Asdale Dynamics, LLC is Dylan Asdale's Indiana LLC focused on beginner-friendly
AI education, books, and practical open-source tools. The CE Credit Logger is a
life-admin helper for healthcare workers — education only, never medical advice.
