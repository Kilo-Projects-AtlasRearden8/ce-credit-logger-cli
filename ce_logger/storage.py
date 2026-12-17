"""JSON storage for CE log entries."""

import json
import os

from .models import Entry


class Storage:
    def __init__(self, path):
        self.path = path

    def load(self):
        if not os.path.exists(self.path):
            return []
        try:
            with open(self.path, "r", encoding="utf-8") as handle:
                data = json.load(handle)
        except (json.JSONDecodeError, OSError):
            return []
        if not isinstance(data, list):
            return []
        return [Entry.from_dict(item) for item in data]

    def save(self, entries):
        directory = os.path.dirname(os.path.abspath(self.path))
        os.makedirs(directory, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as handle:
            json.dump([entry.to_dict() for entry in entries], handle, indent=2)

    def add(self, entry):
        entries = self.load()
        entries.append(entry)
        self.save(entries)
        return entries

    def all(self):
        return self.load()
