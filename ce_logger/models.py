"""CE credit logger data models."""

from dataclasses import asdict, dataclass


@dataclass
class Entry:
    id: str
    course: str
    provider: str
    hours: float
    date: str
    category: str
    created_at: str

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data["id"],
            course=data["course"],
            provider=data["provider"],
            hours=float(data["hours"]),
            date=data["date"],
            category=data["category"],
            created_at=data.get("created_at", ""),
        )


@dataclass
class RenewalGoal:
    renewal_date: str
    required_hours: float
