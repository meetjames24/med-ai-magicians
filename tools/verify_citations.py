#!/usr/bin/env python3
"""Citation auditor: does every PMID / DOI in an AI answer actually exist, and is it the paper the AI says it is?

Fabricated or mismatched references are the most common way an AI answer looks right and isn't.
This tool catches three failure types:

  NOT FOUND   the PMID or DOI does not exist (hallucinated reference)
  MISMATCH    the ID exists, but the text around it doesn't resemble the real title (wrong paper)
  RETRACTED   PubMed flags the paper as retracted

Usage:
  python3 tools/verify_citations.py answer.md
  pbpaste | python3 tools/verify_citations.py            # macOS clipboard
  Get-Clipboard | python tools/verify_citations.py       # Windows PowerShell
  python3 tools/verify_citations.py answer.md --json     # machine-readable

Exit code: 0 = all verified, 1 = at least one problem, 2 = no citations found.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
from dataclasses import asdict, dataclass

sys.path.insert(0, __import__("os").path.dirname(__file__))
from _common import esearch, esummary, http_get_json, md_escape, overlap  # noqa: E402

PMID_RE = re.compile(
    r"(?:PMID\s*[:#]?\s*|pubmed\.ncbi\.nlm\.nih\.gov/|ncbi\.nlm\.nih\.gov/pubmed/)(\d{4,9})", re.I
)
DOI_RE = re.compile(r"\b(10\.\d{4,9}/[^\s\"'<>\]\)]+)", re.I)
MISMATCH_THRESHOLD = 0.2
MIN_CONTEXT_WORDS = 4


@dataclass
class Check:
    kind: str  # PMID | DOI
    ident: str
    status: str  # VERIFIED | NOT FOUND | MISMATCH | RETRACTED | UNCHECKED
    title: str = ""
    journal: str = ""
    year: str = ""
    note: str = ""
    context: str = ""
    fingerprint: str = ""  # title + journal + first authors + year, used for the mismatch check


def extract(text: str) -> list[tuple[str, str, str]]:
    """Return [(kind, id, context_line)], de-duplicated, in order of appearance."""
    seen, found = set(), []
    for line in text.splitlines():
        for m in PMID_RE.finditer(line):
            key = ("PMID", m.group(1))
            if key not in seen:
                seen.add(key)
                found.append(("PMID", m.group(1), line))
        for m in DOI_RE.finditer(line):
            doi = m.group(1).rstrip(".,;:")
            key = ("DOI", doi.lower())
            if key not in seen:
                seen.add(key)
                found.append(("DOI", doi, line))
    return found


def _context_without_ids(line: str) -> str:
    line = PMID_RE.sub(" ", line)
    line = DOI_RE.sub(" ", line)
    line = re.sub(r"https?://\S+", " ", line)
    line = re.sub(r"\b(PMID|DOI|doi|et al|J|Med|Lancet|NEJM|JAMA|BMJ)\b", " ", line)
    return line


def _judge(chk: Check, context: str) -> None:
    ctx = _context_without_ids(context)
    n_words = len(re.findall(r"[A-Za-z]{3,}", ctx))
    if n_words >= MIN_CONTEXT_WORDS and chk.title:
        score = overlap(ctx, chk.fingerprint or chk.title)
        if score < MISMATCH_THRESHOLD:
            chk.status = "MISMATCH"
            chk.note = (f"possible wrong paper: the claim shares only {score:.0%} of its key words with the real "
                        "title/authors/journal. Open it and check")


def check_pmids(items: list[tuple[str, str, str]]) -> list[Check]:
    pmids = [i for k, i, _ in items if k == "PMID"]
    if not pmids:
        return []
    summaries = esummary(pmids)
    results = []
    for kind, pmid, ctx in items:
        if kind != "PMID":
            continue
        s = summaries.get(pmid, {})
        if "error" in s or not s.get("title"):
            results.append(Check("PMID", pmid, "NOT FOUND", note="PubMed has no record for this ID", context=ctx))
            continue
        chk = Check(
            "PMID",
            pmid,
            "VERIFIED",
            title=s.get("title", "").rstrip("."),
            journal=s.get("fulljournalname") or s.get("source", ""),
            year=(s.get("pubdate") or "")[:4],
            context=ctx,
        )
        authors = " ".join(a.get("name", "").split(" ")[0] for a in s.get("authors", [])[:6])
        chk.fingerprint = " ".join([chk.title, chk.journal, s.get("source", ""), authors, chk.year])
        pubtypes = [p.lower() for p in s.get("pubtype", [])]
        if any("retract" in p for p in pubtypes) or "retracted" in chk.title.lower():
            chk.status = "RETRACTED"
            chk.note = "PubMed flags this as retracted or a retraction notice"
        else:
            _judge(chk, ctx)
        results.append(chk)
    return results


def check_doi(doi: str, ctx: str) -> Check:
    # 1) PubMed first (fast, biomedical).
    try:
        ids = esearch(f"{doi}[doi]")
    except Exception:
        ids = []
    if len(ids) == 1:
        s = esummary(ids)[ids[0]]
        chk = Check("DOI", doi, "VERIFIED", s.get("title", "").rstrip("."),
                    s.get("fulljournalname", ""), (s.get("pubdate") or "")[:4], f"PMID {ids[0]}", ctx)
        authors = " ".join(a.get("name", "").split(" ")[0] for a in s.get("authors", [])[:6])
        chk.fingerprint = " ".join([chk.title, chk.journal, s.get("source", ""), authors, chk.year])
        _judge(chk, ctx)
        return chk
    # 2) Crossref for everything else (books, non-PubMed journals).
    try:
        data = http_get_json(f"https://api.crossref.org/works/{doi}", retries=2)
        msg = data.get("message", {})
        title = (msg.get("title") or [""])[0]
        year = str((msg.get("issued", {}).get("date-parts") or [[""]])[0][0])
        chk = Check("DOI", doi, "VERIFIED", title, (msg.get("container-title") or [""])[0], year,
                    "found via Crossref", ctx)
        authors = " ".join(a.get("family", "") for a in msg.get("author", [])[:6])
        chk.fingerprint = " ".join([title, chk.journal, authors, year])
        _judge(chk, ctx)
        return chk
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return Check("DOI", doi, "NOT FOUND", note="no record in PubMed or Crossref", context=ctx)
        return Check("DOI", doi, "UNCHECKED", note=f"Crossref error {e.code}", context=ctx)
    except Exception as e:  # network blocked, etc.
        return Check("DOI", doi, "UNCHECKED", note=f"could not reach Crossref ({e.__class__.__name__})", context=ctx)


def audit(text: str) -> list[Check]:
    items = extract(text)
    results = check_pmids(items)
    results += [check_doi(i, ctx) for k, i, ctx in items if k == "DOI"]
    order = {(k, i): n for n, (k, i, _) in enumerate(items)}
    return sorted(results, key=lambda c: order.get((c.kind, c.ident), 0))


ICON = {"VERIFIED": "✅", "NOT FOUND": "❌", "MISMATCH": "⚠️", "RETRACTED": "🛑", "UNCHECKED": "❔"}


def to_markdown(results: list[Check]) -> str:
    bad = [r for r in results if r.status != "VERIFIED"]
    lines = [
        f"## Citation audit: {len(results) - len(bad)}/{len(results)} verified",
        "",
        "| | ID | Real title | Journal | Year | Note |",
        "|---|---|---|---|---|---|",
    ]
    for r in results:
        lines.append(
            f"| {ICON[r.status]} {r.status} | {r.kind} {r.ident} | {md_escape(r.title)[:120]} | "
            f"{md_escape(r.journal)[:40]} | {r.year} | {md_escape(r.note)} |"
        )
    if bad:
        lines += ["", "**Do not trust this answer until every ❌ / ⚠️ / 🛑 row is resolved by reading the source.**"]
    lines += ["", "_Med AI Magicians citation auditor · @meetjamesmed_"]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("file", nargs="?", help="text/markdown file (default: stdin)")
    ap.add_argument("--json", action="store_true", help="output JSON")
    args = ap.parse_args(argv)
    text = open(args.file, encoding="utf-8").read() if args.file else sys.stdin.read()
    results = audit(text)
    if not results:
        print("No PMIDs or DOIs found. An evidence claim with no citation is unverified by definition.")
        return 2
    print(json.dumps([asdict(r) for r in results], indent=2) if args.json else to_markdown(results))
    return 0 if all(r.status == "VERIFIED" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
