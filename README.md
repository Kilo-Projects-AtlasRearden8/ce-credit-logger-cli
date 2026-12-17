# CE Credit Logger CLI

A local-first command-line tool for nurses to log continuing-education (CE)
hours, courses, providers, and renewal dates for license renewal. Everything is
stored in a plain JSON file on your own computer, and you can export to CSV for
any state audit. No account, no subscription, no network, no API keys.

Built and maintained by **Asdale Dynamics, LLC** (Indiana) — beginner-friendly,
plain-English tools that work offline, written "like a friend would": clear,
step by step, never condescending.

## Who this is for

Registered nurses, licensed practical nurses, and advanced practice registered
nurses who need to track CE hours — including category-specific requirements such
as opioid prescribing or pain management — to prove they met state
license-renewal rules. If you currently copy certificates into a spreadsheet or
paper notebook and worry about a miscounted hour or a missed renewal date, this
tool is for you.

## Usage

You can run the tool without installing anything:

```bash
python3 -m ce_logger.cli add --course "Opioid Prescribing Safety" \
  --provider "Indiana Nurses CE" --hours 2 --date 2026-02-10 --category opioid
```

Or install it as a `ce-log` command (use `--break-system-packages` if your
Python refuses installs, as on some managed systems):

```bash
pip install -e .
ce-log add --course "Opioid Prescribing Safety" --provider "Indiana Nurses CE" \
  --hours 2 --date 2026-02-10 --category opioid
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

- `add` — record a CE entry (course, provider, hours, date, category). Dates are
  validated as real calendar dates and hours must be greater than zero.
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
