"""CSV export for CE log entries."""

import csv

FIELDS = ["id", "course", "provider", "hours", "date", "category", "created_at"]


def to_csv(entries, path):
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(FIELDS)
        for entry in entries:
            writer.writerow(
                [
                    entry.id,
                    entry.course,
                    entry.provider,
                    entry.hours,
                    entry.date,
                    entry.category,
                    entry.created_at,
                ]
            )
    return path
