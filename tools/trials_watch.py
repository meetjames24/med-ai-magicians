#!/usr/bin/env python3
"""Trials watch: newly registered clinical trials per module, from ClinicalTrials.gov (API v2).

Today's registrations are the guidelines of five years from now. Watching them teaches you
where a field is heading, and who is running the work (useful for research and electives).

Usage:
  python3 tools/trials_watch.py --config config/modules.json
  python3 tools/trials_watch.py --condition "breast cancer" --days 30
  python3 tools/trials_watch.py --condition "type 2 diabetes" --country Greece --days 90
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _common import http_get_json, md_escape  # noqa: E402

API = "https://clinicaltrials.gov/api/v2/studies"
FIELDS = "NCTId,BriefTitle,OverallStatus,StudyFirstPostDate,Phase,LeadSponsorName,LocationCountry"


def fetch(condition: str, days: int, country: str | None = None, limit: int = 15) -> list[dict]:
    since = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    adv = f"AREA[StudyFirstPostDate]RANGE[{since},MAX]"
    params = {
        "query.cond": condition,
        "filter.advanced": adv,
        "pageSize": str(limit),
        "fields": FIELDS,
        "sort": "StudyFirstPostDate:desc",
    }
    if country:
        params["query.locn"] = country
    data = http_get_json(API, params)
    rows = []
    for s in data.get("studies", []):
        p = s.get("protocolSection", {})
        ident, status = p.get("identificationModule", {}), p.get("statusModule", {})
        rows.append(
            {
                "nct": ident.get("nctId", ""),
                "title": ident.get("briefTitle", ""),
                "status": status.get("overallStatus", "").replace("_", " ").lower(),
                "posted": status.get("studyFirstPostDateStruct", {}).get("date", ""),
                "phase": ", ".join(p.get("designModule", {}).get("phases", []) or ["n/a"]),
                "sponsor": p.get("sponsorCollaboratorsModule", {}).get("leadSponsor", {}).get("name", ""),
            }
        )
    return rows


def render(name: str, rows: list[dict]) -> list[str]:
    out = [f"## {name}  ({len(rows)})"]
    if not rows:
        return out + ["_No new registrations._", ""]
    out += ["| Posted | Trial | Phase | Status | Sponsor |", "|---|---|---|---|---|"]
    for r in rows:
        out.append(
            f"| {r['posted']} | [{md_escape(r['title'])[:90]}](https://clinicaltrials.gov/study/{r['nct']}) "
            f"| {r['phase']} | {r['status']} | {md_escape(r['sponsor'])[:40]} |"
        )
    return out + [""]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="New ClinicalTrials.gov registrations per module")
    ap.add_argument("--config", help="modules file; uses each module's `condition` (falls back to name)")
    ap.add_argument("--condition", help="single condition instead of a config")
    ap.add_argument("--country", help="only trials with a site in this country")
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--out", help="folder to write trials-YYYY-MM-DD.md")
    args = ap.parse_args(argv)
    if not args.config and not args.condition:
        ap.error("give --config or --condition")
    md = [f"# Trials watch: {dt.date.today().isoformat()}", f"_Registered in the last {args.days} days_", ""]
    if args.condition:
        md += render(args.condition, fetch(args.condition, args.days, args.country))
    else:
        with open(args.config, encoding="utf-8") as f:
            cfg = json.load(f)
        for m in cfg["modules"]:
            cond = m.get("condition") or m["name"]
            md += render(m["name"], fetch(cond, args.days, args.country or cfg.get("country")))
    text = "\n".join(md)
    if args.out:
        os.makedirs(args.out, exist_ok=True)
        path = os.path.join(args.out, f"trials-{dt.date.today().isoformat()}.md")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"Wrote {path}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
