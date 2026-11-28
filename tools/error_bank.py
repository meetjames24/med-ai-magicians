#!/usr/bin/env python3
"""AI error bank: log every mistake you catch an AI making, then turn the log into quizzes.

Every caught error is worth more than a correct answer: it is a free, perfectly targeted
teaching case. Pool a class's errors and you get a living exam bank that no textbook has.

Usage:
  python3 tools/error_bank.py add                      # interactive
  python3 tools/error_bank.py add --module Pharmacology --tool "ChatGPT" \
      --claim "Metformin is contraindicated below eGFR 60" \
      --correct "Contraindicated below eGFR 30; review dose 30-45" \
      --source "PMID 12345678 or the drug label" --type outdated --harm high
  python3 tools/error_bank.py quiz -n 10 > quiz.md     # 'spot the AI mistake' quiz
  python3 tools/error_bank.py stats                    # what kinds of errors does AI make on our course?

Default bank file: error-bank/errors.csv (override with --bank).
"""
from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import os
import random
import sys

for _s in (sys.stdout, sys.stderr):  # UTF-8 output on Windows consoles
    try:
        _s.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

FIELDS = ["date", "module", "tool", "prompt", "claim", "correct", "source", "type", "harm", "caught_by"]
TYPES = ["hallucination", "fabricated-citation", "outdated", "wrong-dose", "wrong-mechanism",
         "omission", "reasoning", "overconfidence", "bias", "other"]
HARMS = ["low", "medium", "high"]


def load(bank: str) -> list[dict]:
    if not os.path.exists(bank):
        return []
    with open(bank, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def add(bank: str, row: dict) -> None:
    os.makedirs(os.path.dirname(bank) or ".", exist_ok=True)
    new = not os.path.exists(bank)
    with open(bank, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in FIELDS})


def ask(label: str, choices: list[str] | None = None, required: bool = True) -> str:
    hint = f" [{'/'.join(choices)}]" if choices else ""
    while True:
        v = input(f"{label}{hint}: ").strip()
        if choices and v and v not in choices:
            print(f"  pick one of: {', '.join(choices)}")
            continue
        if v or not required:
            return v


def quiz(rows: list[dict], n: int, module: str | None, seed: int | None) -> str:
    pool = [r for r in rows if not module or r["module"].lower() == module.lower()]
    if not pool:
        return "No errors logged yet. Go catch some."
    rnd = random.Random(seed)
    picks = rnd.sample(pool, min(n, len(pool)))
    out = ["# Spot the AI mistake", "", "_Each statement was produced by an AI. Find what's wrong, how bad it is, "
           "and where you'd check._", ""]
    for i, r in enumerate(picks, 1):
        out += [
            f"### {i}. {r['module']}",
            f"> {r['claim']}",
            "",
            "<details><summary>Answer</summary>",
            "",
            f"- **Correct:** {r['correct']}",
            f"- **Error type:** {r['type']} · **Potential harm:** {r['harm']}",
            f"- **Verify at:** {r['source']}",
            "",
            "</details>",
            "",
        ]
    return "\n".join(out)


def stats(rows: list[dict]) -> str:
    if not rows:
        return "Bank is empty."
    by_type = collections.Counter(r["type"] for r in rows)
    by_mod = collections.Counter(r["module"] for r in rows)
    by_tool = collections.Counter(r["tool"] for r in rows)
    high = sum(1 for r in rows if r["harm"] == "high")
    lines = [f"# Error bank: {len(rows)} errors ({high} high-harm)", ""]
    for title, c in (("By error type", by_type), ("By module", by_mod), ("By tool", by_tool)):
        lines += [f"## {title}", ""] + [f"- {k}: {v}" for k, v in c.most_common()] + [""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Log AI errors and generate quizzes")
    ap.add_argument("--bank", default="error-bank/errors.csv")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    for f in ["module", "tool", "prompt", "claim", "correct", "source", "caught_by"]:
        a.add_argument(f"--{f}")
    a.add_argument("--type", choices=TYPES)
    a.add_argument("--harm", choices=HARMS)
    q = sub.add_parser("quiz")
    q.add_argument("-n", type=int, default=10)
    q.add_argument("--module")
    q.add_argument("--seed", type=int)
    sub.add_parser("stats")
    args = ap.parse_args(argv)

    if args.cmd == "add":
        row = {k: getattr(args, k) for k in FIELDS if hasattr(args, k)}
        if not row.get("claim"):
            print("Log an AI error (Ctrl+C to cancel)")
            row["module"] = ask("Module (e.g. Cardiology)")
            row["tool"] = ask("Which AI tool")
            row["prompt"] = ask("What you asked (no patient data!)", required=False)
            row["claim"] = ask("What the AI claimed")
            row["correct"] = ask("What is actually correct")
            row["source"] = ask("Where you verified it (PMID / guideline / label)")
            row["type"] = ask("Error type", TYPES)
            row["harm"] = ask("Potential harm if a patient were treated on it", HARMS)
            row["caught_by"] = ask("Your name/initials (optional)", required=False)
        missing = [k for k in ("module", "claim", "correct", "source", "type", "harm") if not row.get(k)]
        if missing:
            ap.error(f"missing: {', '.join(missing)}")
        row["date"] = dt.date.today().isoformat()
        add(args.bank, row)
        print(f"Logged to {args.bank}. That's one more case nobody else will get wrong.")
    elif args.cmd == "quiz":
        print(quiz(load(args.bank), args.n, args.module, args.seed))
    else:
        print(stats(load(args.bank)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
