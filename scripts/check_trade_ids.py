#!/usr/bin/env python3
"""Validate stable trade IDs across the catalog in ``trades/``.

Every numbered entry (a line such as ``12. Framing Carpenter``) in the
Markdown files under ``trades/`` carries a stable trade ID. This check
collects those IDs and reports:

* gaps       - IDs in 1..N that do not appear in any file
* duplicates - IDs that appear more than once (with every location)
* out-of-range IDs - IDs below 1 or above N

It exits 0 only when each ID from 1 to N (default 108) appears exactly once.
Paths are resolved relative to this script, so it can be run from any
working directory. Only the Python standard library is used.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TRADES_DIR = REPO_ROOT / "trades"
DEFAULT_EXPECTED_COUNT = 108

# A numbered Markdown list entry: optional indentation, digits, a period, text.
ENTRY_RE = re.compile(r"^\s*(\d+)\.\s+\S")


def collect_ids(trades_dir: Path) -> dict[int, list[str]]:
    """Map each trade ID to the ``file:line`` locations where it appears."""
    locations: dict[int, list[str]] = defaultdict(list)
    for path in sorted(trades_dir.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        for lineno, line in enumerate(text.splitlines(), start=1):
            match = ENTRY_RE.match(line)
            if match:
                locations[int(match.group(1))].append(f"{path.name}:{lineno}")
    return dict(locations)


def find_problems(locations: dict[int, list[str]], expected_count: int) -> list[str]:
    """Return human-readable problems; an empty list means the catalog is valid."""
    problems: list[str] = []

    gaps = [i for i in range(1, expected_count + 1) if i not in locations]
    if gaps:
        problems.append(f"Gaps ({len(gaps)}): missing IDs {', '.join(map(str, gaps))}")

    duplicates = {i: locs for i, locs in sorted(locations.items()) if len(locs) > 1}
    for trade_id, locs in duplicates.items():
        problems.append(f"Duplicate ID {trade_id} ({len(locs)}x): {', '.join(locs)}")

    out_of_range = {
        i: locs for i, locs in sorted(locations.items()) if not 1 <= i <= expected_count
    }
    for trade_id, locs in out_of_range.items():
        problems.append(
            f"Out-of-range ID {trade_id} (expected 1-{expected_count}): {', '.join(locs)}"
        )

    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--trades-dir",
        type=Path,
        default=DEFAULT_TRADES_DIR,
        help=f"directory of trade Markdown files (default: {DEFAULT_TRADES_DIR})",
    )
    parser.add_argument(
        "--expected-count",
        type=int,
        default=DEFAULT_EXPECTED_COUNT,
        help=f"IDs must cover 1..N exactly once (default: {DEFAULT_EXPECTED_COUNT})",
    )
    args = parser.parse_args(argv)

    if not args.trades_dir.is_dir():
        print(f"error: trades directory not found: {args.trades_dir}", file=sys.stderr)
        return 2

    locations = collect_ids(args.trades_dir)
    problems = find_problems(locations, args.expected_count)
    total = sum(len(locs) for locs in locations.values())

    if problems:
        print(f"FAIL: trade ID check found {len(problems)} problem(s) in {total} entries")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    print(f"OK: {total} entries, IDs 1-{args.expected_count} each appear exactly once")
    return 0


if __name__ == "__main__":
    sys.exit(main())
