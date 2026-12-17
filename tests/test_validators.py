"""Tests for date and entry validation logic."""

from ce_logger.validators import validate_date, validate_hours, validate_entry


def test_validate_date_accepts_iso():
    ok, error = validate_date("2026-02-10")
    assert ok is True
    assert error is None


def test_validate_date_rejects_bad_format():
    ok, error = validate_date("02-10-2026")
    assert ok is False
    assert error is not None


def test_validate_date_rejects_impossible_date():
    ok, error = validate_date("2026-02-30")
    assert ok is False
    assert error is not None


def test_validate_hours_accepts_positive():
    ok, hours = validate_hours("2.5")
    assert ok is True
    assert hours == 2.5


def test_validate_hours_rejects_zero_and_negative():
    for bad in ["0", "-1", "abc", ""]:
        ok, _ = validate_hours(bad)
        assert ok is False


def test_validate_entry_accepts_valid():
    errors = validate_entry("Opioid Safety", "Indiana CE", 2, "2026-02-10", "opioid")
    assert errors == []


def test_validate_entry_rejects_missing_and_bad():
    errors = validate_entry("", "Indiana CE", -1, "2026-02-30", "")
    assert len(errors) == 4
