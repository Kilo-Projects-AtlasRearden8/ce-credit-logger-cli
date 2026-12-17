"""Command-line interface for the CE credit logger."""

import argparse
import sys
import uuid
from datetime import datetime, timezone

from .export import to_csv
from .models import Entry
from .storage import Storage
from .validators import validate_entry


def build_parser():
    parser = argparse.ArgumentParser(
        prog="ce-log",
        description="Log continuing-education hours for nurse license renewal (local JSON storage).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Add a CE entry")
    add_p.add_argument("--course", required=True)
    add_p.add_argument("--provider", required=True)
    add_p.add_argument("--hours", required=True, type=float)
    add_p.add_argument("--date", required=True)
    add_p.add_argument("--category", required=True)
    add_p.add_argument("--storage", default="ce_entries.json")

    list_p = sub.add_parser("list", help="List CE entries")
    list_p.add_argument("--storage", default="ce_entries.json")

    export_p = sub.add_parser("export", help="Export entries to CSV")
    export_p.add_argument("--out", required=True)
    export_p.add_argument("--storage", default="ce_entries.json")

    renewal_p = sub.add_parser("renewal", help="Check progress toward a renewal goal")
    renewal_p.add_argument("--renewal-date", required=True)
    renewal_p.add_argument("--required-hours", required=True, type=float)
    renewal_p.add_argument("--storage", default="ce_entries.json")

    return parser


def cmd_add(args):
    errors = validate_entry(args.course, args.provider, args.hours, args.date, args.category)
    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 1
    storage = Storage(args.storage)
    entry = Entry(
        id=str(uuid.uuid4()),
        course=args.course.strip(),
        provider=args.provider.strip(),
        hours=float(args.hours),
        date=args.date,
        category=args.category.strip(),
        created_at=datetime.now(timezone.utc).isoformat(),
    )
    storage.add(entry)
    print(f"added {entry.hours} hours: {entry.course} ({entry.provider})")
    return 0


def cmd_list(args):
    storage = Storage(args.storage)
    entries = storage.all()
    if not entries:
        print("no entries yet")
        return 0
    total = sum(e.hours for e in entries)
    print(f"{'DATE':<12} {'HOURS':<7} {'CATEGORY':<14} {'PROVIDER':<28} COURSE")
    for entry in entries:
        print(
            f"{entry.date:<12} {entry.hours:<7} {entry.category:<14} "
            f"{entry.provider:<28} {entry.course}"
        )
    print(f"total hours: {total}")
    return 0


def cmd_export(args):
    storage = Storage(args.storage)
    entries = storage.all()
    to_csv(entries, args.out)
    print(f"exported {len(entries)} entries to {args.out}")
    return 0


def cmd_renewal(args):
    from .validators import validate_date

    ok, error = validate_date(args.renewal_date)
    if not ok:
        print(f"error: {error}", file=sys.stderr)
        return 1
    storage = Storage(args.storage)
    entries = storage.all()
    completed = sum(e.hours for e in entries if e.date <= args.renewal_date)
    remaining = max(args.required_hours - completed, 0.0)
    print(f"renewal date: {args.renewal_date}")
    print(f"required hours: {args.required_hours}")
    print(f"completed hours: {completed}")
    print(f"remaining hours: {remaining}")
    return 0


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "add":
        return cmd_add(args)
    if args.command == "list":
        return cmd_list(args)
    if args.command == "export":
        return cmd_export(args)
    if args.command == "renewal":
        return cmd_renewal(args)
    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
