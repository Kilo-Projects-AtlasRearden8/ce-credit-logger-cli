"""Tests for CSV export."""

import csv

from ce_logger.export import to_csv
from ce_logger.models import Entry


def test_to_csv_writes_header_and_rows(tmp_path):
    path = tmp_path / "hours.csv"
    entries = [
        Entry(
            id="abc-123",
            course="Opioid Safety",
            provider="Indiana CE",
            hours=2.0,
            date="2026-02-10",
            category="opioid",
            created_at="2026-02-10T09:00:00+00:00",
        ),
        Entry(
            id="def-456",
            course="Pain Management",
            provider="CE Plus",
            hours=3.0,
            date="2026-03-01",
            category="pain",
            created_at="2026-03-01T10:00:00+00:00",
        ),
    ]
    to_csv(entries, str(path))

    with open(path, newline="", encoding="utf-8") as handle:
        reader = list(csv.reader(handle))
    assert reader[0] == [
        "id",
        "course",
        "provider",
        "hours",
        "date",
        "category",
        "created_at",
    ]
    assert reader[1] == [
        "abc-123",
        "Opioid Safety",
        "Indiana CE",
        "2.0",
        "2026-02-10",
        "opioid",
        "2026-02-10T09:00:00+00:00",
    ]
    assert reader[2][1] == "Pain Management"
    assert reader[2][4] == "2026-03-01"


def test_to_csv_empty_entries_writes_only_header(tmp_path):
    path = tmp_path / "empty.csv"
    to_csv([], str(path))
    with open(path, encoding="utf-8") as handle:
        assert handle.read().strip() == "id,course,provider,hours,date,category,created_at"
