#!/usr/bin/env python3
"""Weekly evidence digest: new high-value papers for each of your course modules.

Reads a modules file (see config/modules.example.json), searches PubMed for papers added in the
last N days, keeps the evidence types that can change practice (RCTs, meta-analyses, guidelines,
systematic reviews by default) and writes one Markdown digest.

Then paste the digest into Claude with the `evidence-digest` skill and ask:
"Does anything here change what we were taught?"

Usage:
  python3 tools/pubmed_digest.py --config config/modules.json
  python3 tools/pubmed_digest.py --config config/modules.json --days 14 --out digests/
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _common import esearch, esummary, md_escape  # noqa: E402

DEFAULT_TYPES = ["Randomized Controlled Trial", "Meta-Analysis", "Systematic Review", "Practice Guideline", "Guideline"]


def build_query(module_query: str, types: list[str]) -> str:
    if not types:
        return module_query
    type_clause = " OR ".join(f'"{t}"[Publication Type]' for t in types)
    return f"({module_query}) AND ({type_clause})"


def digest(config: dict, days: int) -> str:
    types = config.get("publication_types", DEFAULT_TYPES)
    max_per = int(config.get("max_per_module", 10))
    today = dt.date.today()
    out = [
        f"# Evidence digest: {today.isoformat()}",
        f"_New in PubMed in the last {days} days · types: {', '.join(types) or 'all'}_",
        "",
        "> Step 1: skim titles. Step 2: open anything that contradicts your notes. "
        "Step 3: never change practice on one paper.",
        "",
    ]
    total = 0
    for mod in config["modules"]:
        q = build_query(mod["query"], types)
        ids = esearch(q, datetype="edat", reldate=str(days), retmax=str(max_per), sort="pub_date")
        out.append(f"## {mod['name']}  ({len(ids)})")
        if not ids:
            out += ["_Nothing new this period._", ""]
            continue
        sums = esummary(ids)
        for pmid in ids:
            s = sums.get(pmid, {})
            if "error" in s:
                continue
            ptypes = [p for p in s.get("pubtype", []) if p in types] or s.get("pubtype", [])[:1]
            out.append(
                f"- **{md_escape(s.get('title', '').rstrip('.'))}**  \n"
                f"  {md_escape(s.get('source', ''))} · {s.get('pubdate', '')} · {', '.join(ptypes)} · "
                f"[PMID {pmid}](https://pubmed.ncbi.nlm.nih.gov/{pmid}/)"
            )
            total += 1
        out.append("")
    out.insert(2, f"_{total} papers across {len(config['modules'])} modules_")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Weekly PubMed digest per course module")
    ap.add_argument("--config", default="config/modules.json")
    ap.add_argument("--days", type=int, default=None, help="look-back window (default from config, else 7)")
    ap.add_argument("--out", default=None, help="folder to write digest-YYYY-MM-DD.md (default: print)")
    args = ap.parse_args(argv)
    with open(args.config, encoding="utf-8") as f:
        config = json.load(f)
    if config.get("email") and not os.environ.get("NCBI_EMAIL"):
        os.environ["NCBI_EMAIL"] = config["email"]
    days = args.days or int(config.get("days", 7))
    md = digest(config, days)
    if args.out:
        os.makedirs(args.out, exist_ok=True)
        path = os.path.join(args.out, f"digest-{dt.date.today().isoformat()}.md")
        with open(path, "w", encoding="utf-8") as f:
            f.write(md + "\n")
        print(f"Wrote {path}")
    else:
        print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
