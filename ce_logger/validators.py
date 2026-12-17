"""Validation for CE log entries and dates."""

import re
from datetime import date

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def validate_date(value):
    """Return (ok, error). value must be YYYY-MM-DD and a real calendar date."""
    if not isinstance(value, str) or not DATE_RE.match(value):
        return False, f"invalid date '{value}': use YYYY-MM-DD"
    try:
        date.fromisoformat(value)
    except ValueError:
        return False, f"invalid date '{value}': not a real calendar date"
    return True, None


def validate_hours(value):
    """Return (ok, hours_or_error). hours must be a number greater than zero."""
    try:
        hours = float(value)
    except (TypeError, ValueError):
        return False, f"invalid hours '{value}': must be a number"
    if hours <= 0:
        return False, f"invalid hours {hours}: must be greater than zero"
    if hours > 24:
        return False, f"invalid hours {hours}: a single course cannot exceed 24 hours"
    return True, hours


def validate_entry(course, provider, hours, date_value, category):
    """Return list of error messages for a candidate entry."""
    errors = []
    if not course or not course.strip():
        errors.append("course is required")
    if not provider or not provider.strip():
        errors.append("provider is required")
    ok, hours_or_error = validate_hours(hours)
    if not ok:
        errors.append(hours_or_error)
    ok, date_error = validate_date(date_value)
    if not ok:
        errors.append(date_error)
    if not category or not category.strip():
        errors.append("category is required")
    return errors
