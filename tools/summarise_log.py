#!/usr/bin/env python3
"""Summarise an agent job-application log into aggregate outcome counts.

Reads the "## Log" section of a playbook file (lines of the form
`date | company | title | location | result | link`) and prints counts only:
outcome buckets, hand-back reasons and entries per day. It never prints
company names, titles or links, so its output is safe to share.

Usage:
    python3 tools/summarise_log.py examples/sample-log.md
    python3 tools/summarise_log.py private/apply-playbook.md --human-label "needs human"
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

LOG_LINE = re.compile(r"^\d{4}-\d{2}-\d{2}\s*\|")


def read_log(path: Path) -> list[list[str]]:
    rows, in_log = [], False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            in_log = line.lower().startswith("## log")
            continue
        if in_log and LOG_LINE.match(line):
            rows.append([c.strip() for c in line.split(" | ")])
    return rows


def outcome(result: str, human: str) -> str:
    r = result.lower()
    if re.match(rf"^(submitted by {human}|signed in by {human}|{human} signed in)", r):
        return "done by the human directly"
    if r.startswith("submitted"):
        return "submitted by agent"
    if re.match(r"^(skipped|never apply|excluded)", r):
        return "skipped by a written rule"
    if re.match(rf"^(needs|held for) {human}\b", r) or re.search(rf"still needs {human}\b", r):
        return "handed back to the human"
    return "other (notes, research, paused, not tried, no fit)"


def handback_reason(result: str) -> str:
    r = result.lower()
    if re.search(r"captcha|cloudflare|verify you are human", r):
        return "CAPTCHA / bot check"
    if re.search(r"account|sign in|sign-in|signed in|login|sign-up|popup|password", r):
        return "account creation or sign-in"
    if re.search(r"upload|link \(url\)|writing sample|audio", r):
        return "file upload / work sample / recording"
    if re.search(r"downgrade|restricted|her call|his call|judgement", r):
        return "judgement call (pay level, eligibility)"
    if re.search(r"external form|google form", r):
        return "external form outside the flow"
    return "question with no pre-approved answer"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("playbook", type=Path, help="playbook or log file with a '## Log' section")
    p.add_argument("--human-label", default="human",
                   help="word used in results for the person, e.g. 'human' or a first name")
    a = p.parse_args()

    rows = [r for r in read_log(a.playbook) if len(r) >= 5]
    if not rows:
        print("no log lines found", file=sys.stderr)
        return 1
    human = re.escape(a.human_label.lower())

    outcomes = Counter(outcome(r[4], human) for r in rows)
    reasons = Counter(handback_reason(r[4]) for r in rows
                      if outcome(r[4], human) == "handed back to the human")
    per_day = Counter(r[0] for r in rows)

    print(f"log entries: {len(rows)}\n\noutcomes:")
    for k, v in outcomes.most_common():
        print(f"  {v:4d}  {k}")
    print("\nhand-back reasons:")
    for k, v in reasons.most_common():
        print(f"  {v:4d}  {k}")
    print("\nentries per day:")
    for k in sorted(per_day):
        print(f"  {k}  {per_day[k]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
