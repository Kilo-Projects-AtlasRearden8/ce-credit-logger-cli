"""Tests for JSON storage round-trip behavior."""

import json

from ce_logger.models import Entry
from ce_logger.storage import Storage


def test_storage_round_trip(tmp_path):
    path = tmp_path / "entries.json"
    storage = Storage(str(path))
    entry = Entry(
        id="abc-123",
        course="Opioid Safety",
        provider="Indiana CE",
        hours=2.0,
        date="2026-02-10",
        category="opioid",
        created_at="2026-02-10T09:00:00+00:00",
    )
    storage.add(entry)
    entries = storage.all()
    assert len(entries) == 1
    assert entries[0].course == "Opioid Safety"

    with open(path) as handle:
        data = json.load(handle)
    assert data[0]["hours"] == 2.0


def test_storage_missing_file_returns_empty(tmp_path):
    path = tmp_path / "missing.json"
    storage = Storage(str(path))
    assert storage.all() == []


def test_storage_corrupt_file_returns_empty(tmp_path):
    path = tmp_path / "corrupt.json"
    path.write_text("{ not valid json", encoding="utf-8")
    storage = Storage(str(path))
    assert storage.all() == []
