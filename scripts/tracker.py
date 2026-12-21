#!/usr/bin/env python3
"""Add, list, filter, and summarize job-application rows in a CSV tracker.

Default file resolution:
  1. --file PATH
  2. workspace/my-applications.csv (created on `add` if missing)
  3. templates/application-tracker.csv (read-only fallback)

Examples:
  python3 scripts/tracker.py add --company Acme --role "Backend Engineer" \\
      --platform Himalayas --url https://himalayas.app/jobs/example --status Saved
  python3 scripts/tracker.py list
  python3 scripts/tracker.py filter --status Applied --platform Remotive
  python3 scripts/tracker.py summarize
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from datetime import date
from pathlib import Path

COLUMNS = [
    "Date",
    "Company",
    "Role",
    "Platform",
    "Job_URL",
    "Salary_Range",
    "ATS_Score",
    "Status",
    "Contact",
    "Follow_Up_Date",
    "Notes",
]

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "templates" / "application-tracker.csv"
WORKSPACE_TRACKER = ROOT / "workspace" / "my-applications.csv"


def resolve_path(explicit: str | None, create: bool) -> Path:
    if explicit:
        path = Path(explicit)
        if create and not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            write_rows(path, [])
        return path
    if WORKSPACE_TRACKER.exists() or create:
        if create and not WORKSPACE_TRACKER.exists():
            WORKSPACE_TRACKER.parent.mkdir(parents=True, exist_ok=True)
            seed = read_rows(TEMPLATE) if TEMPLATE.exists() else []
            write_rows(WORKSPACE_TRACKER, seed)
        return WORKSPACE_TRACKER
    if TEMPLATE.exists():
        return TEMPLATE
    print(
        "error: no tracker found. Run ./setup/install.sh init or pass --file.",
        file=sys.stderr,
    )
    raise SystemExit(1)


def read_rows(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            return []
        missing = [column for column in COLUMNS if column not in reader.fieldnames]
        if missing:
            print(
                f"error: {path} is missing columns: {', '.join(missing)}",
                file=sys.stderr,
            )
            raise SystemExit(1)
        rows = []
        for raw in reader:
            if not any((raw.get(column) or "").strip() for column in COLUMNS):
                continue
            rows.append({column: (raw.get(column) or "").strip() for column in COLUMNS})
        return rows


def write_rows(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({column: row.get(column, "") for column in COLUMNS})


def parse_score(value: str) -> float | None:
    text = value.strip().rstrip("%")
    if not text:
        return None
    try:
        return float(text)
    except ValueError:
        return None


def matches(row: dict[str, str], args: argparse.Namespace) -> bool:
    if args.status and row["Status"].lower() != args.status.lower():
        return False
    if args.platform and args.platform.lower() not in row["Platform"].lower():
        return False
    if args.company and args.company.lower() not in row["Company"].lower():
        return False
    if getattr(args, "query", None):
        haystack = " ".join(row.values()).lower()
        if args.query.lower() not in haystack:
            return False
    if getattr(args, "min_score", None) is not None:
        score = parse_score(row["ATS_Score"])
        if score is None or score < args.min_score:
            return False
    return True


def format_table(rows: list[dict[str, str]]) -> str:
    if not rows:
        return "No applications match."
    headers = ["#", "Date", "Company", "Role", "Platform", "ATS", "Status", "Follow-up"]
    body = []
    for index, row in enumerate(rows, start=1):
        body.append(
            [
                str(index),
                row["Date"],
                row["Company"],
                row["Role"],
                row["Platform"],
                row["ATS_Score"],
                row["Status"],
                row["Follow_Up_Date"],
            ]
        )
    widths = [
        max(len(headers[col]), *(len(line[col]) for line in body))
        for col in range(len(headers))
    ]
    def render(cells: list[str]) -> str:
        return "  ".join(cell.ljust(widths[i]) for i, cell in enumerate(cells))

    lines = [render(headers), render(["-" * width for width in widths])]
    lines.extend(render(cells) for cells in body)
    return "\n".join(lines)


def tracker_file(args: argparse.Namespace) -> str | None:
    return getattr(args, "file", None)


def cmd_add(args: argparse.Namespace) -> int:
    path = resolve_path(tracker_file(args), create=True)
    rows = read_rows(path)
    row = {
        "Date": args.date or date.today().isoformat(),
        "Company": args.company.strip(),
        "Role": args.role.strip(),
        "Platform": args.platform.strip(),
        "Job_URL": (args.url or "").strip(),
        "Salary_Range": (args.salary or "").strip(),
        "ATS_Score": (args.score or "").strip(),
        "Status": (args.status or "Saved").strip(),
        "Contact": (args.contact or "").strip(),
        "Follow_Up_Date": (args.follow_up or "").strip(),
        "Notes": (args.notes or "").strip(),
    }
    if not row["Company"] or not row["Role"] or not row["Platform"]:
        print("error: --company, --role, and --platform are required", file=sys.stderr)
        return 2
    rows.append(row)
    write_rows(path, rows)
    print(f"Added {row['Role']} at {row['Company']} ({row['Status']}) -> {path}")
    print(f"{len(rows)} application(s) in tracker.")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    path = resolve_path(tracker_file(args), create=False)
    rows = read_rows(path)
    if args.limit is not None:
        rows = rows[: args.limit]
    print(f"{path}  ({len(rows)} shown)")
    print(format_table(rows))
    return 0


def cmd_filter(args: argparse.Namespace) -> int:
    path = resolve_path(tracker_file(args), create=False)
    rows = [row for row in read_rows(path) if matches(row, args)]
    print(f"{path}  ({len(rows)} match)")
    print(format_table(rows))
    if args.urls:
        print()
        for row in rows:
            if row["Job_URL"]:
                print(row["Job_URL"])
    return 0


def cmd_summarize(args: argparse.Namespace) -> int:
    path = resolve_path(tracker_file(args), create=False)
    rows = read_rows(path)
    print(f"Tracker  {path}")
    print(f"Rows     {len(rows)}")
    if not rows:
        print("Nothing to summarize yet. Add a row with `tracker.py add`.")
        return 0

    by_status = Counter(row["Status"] or "(blank)" for row in rows)
    by_platform = Counter(row["Platform"] or "(blank)" for row in rows)
    scores = [score for row in rows if (score := parse_score(row["ATS_Score"])) is not None]
    followups = [
        row for row in rows if row["Follow_Up_Date"] and row["Status"].lower() not in {"rejected", "withdrawn", "offer"}
    ]

    print("\nBy status")
    for name, count in sorted(by_status.items(), key=lambda item: (-item[1], item[0].lower())):
        print(f"  {count:3d}  {name}")
    print("\nBy platform")
    for name, count in sorted(by_platform.items(), key=lambda item: (-item[1], item[0].lower())):
        print(f"  {count:3d}  {name}")
    if scores:
        print(f"\nATS score   n={len(scores)}  avg={sum(scores) / len(scores):.1f}  "
              f"min={min(scores):.1f}  max={max(scores):.1f}")
    else:
        print("\nATS score   none recorded")
    print(f"Open follow-ups   {len(followups)}")
    for row in followups[:8]:
        print(f"  {row['Follow_Up_Date']}  {row['Company']} — {row['Role']}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    file_parent = argparse.ArgumentParser(add_help=False)
    file_parent.add_argument(
        "--file",
        default=argparse.SUPPRESS,
        help="CSV path (default: workspace/my-applications.csv, else templates/application-tracker.csv)",
    )
    parser = argparse.ArgumentParser(
        prog="tracker.py",
        description="CLI for the AI Job Hunter OS application tracker CSV.",
        parents=[file_parent],
    )
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", parents=[file_parent], help="Append one application row")
    add.add_argument("--company", required=True)
    add.add_argument("--role", required=True)
    add.add_argument("--platform", required=True, help="Himalayas, We Work Remotely, Remote OK, Remotive, Wellfound, or Other")
    add.add_argument("--url", default="")
    add.add_argument("--date", default="", help="YYYY-MM-DD (default: today)")
    add.add_argument("--salary", default="")
    add.add_argument("--score", default="", help="ATS score, e.g. 72")
    add.add_argument("--status", default="Saved", help="Saved, Applied, Interview, Offer, Rejected, Withdrawn")
    add.add_argument("--contact", default="")
    add.add_argument("--follow-up", dest="follow_up", default="", help="YYYY-MM-DD")
    add.add_argument("--notes", default="")
    add.set_defaults(func=cmd_add)

    listing = sub.add_parser("list", parents=[file_parent], help="Print tracker rows")
    listing.add_argument("--limit", type=int, default=None)
    listing.set_defaults(func=cmd_list)

    filt = sub.add_parser("filter", parents=[file_parent], help="Filter rows by status, platform, company, text, or score")
    filt.add_argument("--status", default="")
    filt.add_argument("--platform", default="")
    filt.add_argument("--company", default="")
    filt.add_argument("--query", default="", help="Case-insensitive substring across every column")
    filt.add_argument("--min-score", dest="min_score", type=float, default=None)
    filt.add_argument("--urls", action="store_true", help="Also print matching job URLs")
    filt.set_defaults(func=cmd_filter)

    summary = sub.add_parser("summarize", parents=[file_parent], help="Counts by status and platform, plus score stats")
    summary.set_defaults(func=cmd_summarize)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
