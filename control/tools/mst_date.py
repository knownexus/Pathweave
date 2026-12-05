#!/usr/bin/env python3
"""Multiversal Standard Time (MST) dates for ASCENDANT.

Format: "93rd era, Year 18, Day 109, 20:00 MST" (time optional).
Calendar: 360-day years of 24-hour days. Year 1, Day 1 is the day of Earth's
integration (elapsed day 0). Rules: canons/ASCENDANT/07b_Mechanics_Reference.md
(Multiversal Standard Time).

  python control/tools/mst_date.py --elapsed 6228          # elapsed days -> date
  python control/tools/mst_date.py --date "Year 18, Day 109" [--add 3]
  python control/tools/mst_date.py --check                  # state Time line uses the format
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

DAYS_PER_YEAR = 360
ERA = "93rd era"
ROOT = Path(__file__).resolve().parents[2]
STATE = ROOT / "canons/ASCENDANT/00_CURRENT_STATE.md"
PATTERN = re.compile(r"Year (\d+), Day (\d+)(?:, (?:about )?(\d{1,2}):(\d{2}) MST)?")


def to_date(elapsed: int) -> tuple[int, int]:
    if elapsed < 0:
        raise ValueError("elapsed days must be >= 0")
    return elapsed // DAYS_PER_YEAR + 1, elapsed % DAYS_PER_YEAR + 1


def to_elapsed(year: int, day: int) -> int:
    if year < 1 or not 1 <= day <= DAYS_PER_YEAR:
        raise ValueError(f"invalid date Year {year}, Day {day}")
    return (year - 1) * DAYS_PER_YEAR + (day - 1)


def fmt(year: int, day: int, time: str | None = None) -> str:
    out = f"{ERA}, Year {year}, Day {day}"
    return out + (f", {time} MST" if time else "")


def parse(text: str) -> tuple[int, int, str | None]:
    m = PATTERN.search(text)
    if not m:
        raise ValueError(f"no 'Year N, Day N' date in: {text!r}")
    year, day = int(m.group(1)), int(m.group(2))
    to_elapsed(year, day)
    time = None
    if m.group(3) is not None:
        hh, mm = int(m.group(3)), int(m.group(4))
        if hh > 23 or mm > 59:
            raise ValueError(f"invalid time {hh}:{mm:02d}")
        time = f"{hh:02d}:{mm:02d}"
    return year, day, time


def check_state(text: str) -> list[str]:
    line = next((l for l in text.splitlines() if l.startswith("**Time:**")), None)
    if line is None:
        return ["state has no **Time:** line"]
    if ERA not in line or " MST" not in line:
        return [f"state **Time:** line must use '{ERA}, Year N, Day N, HH:MM MST'"]
    try:
        parse(line)
    except ValueError as exc:
        return [f"state **Time:** line: {exc}"]
    return []


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--elapsed", type=int, help="days since the integration (0 = Year 1, Day 1)")
    ap.add_argument("--date", help='a date such as "Year 18, Day 109, 20:00 MST"')
    ap.add_argument("--add", type=int, default=0, help="days to add (negative to subtract)")
    ap.add_argument("--check", action="store_true", help="check the state's Time line")
    a = ap.parse_args()
    if a.check:
        errors = check_state(STATE.read_text(encoding="utf-8"))
        for e in errors:
            print("ERROR: " + e)
        print(f"MST date check: {len(errors)} error(s)")
        return 1 if errors else 0
    if a.elapsed is not None:
        elapsed, time = a.elapsed, None
    elif a.date:
        y, d, time = parse(a.date)
        elapsed = to_elapsed(y, d)
    else:
        ap.error("give --elapsed, --date or --check")
    elapsed += a.add
    y, d = to_date(elapsed)
    print(f"{fmt(y, d, time)}  (elapsed day {elapsed:,})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
