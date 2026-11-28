"""Shared helpers: HTTP with polite rate limiting, NCBI E-utilities, small text utils.

Standard library only, so every tool runs with plain `python3` on Mac, Windows and Linux.
"""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import sys

# Windows consoles default to cp1252; our output has emoji and Greek. Force UTF-8.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
USER_AGENT = "med-ai-magicians/1.0 by @meetjamesmed (+https://github.com/meetjames24/med-ai-magicians)"

# NCBI allows 3 requests/second without an API key, 10 with one.
_last_call = 0.0


def _throttle() -> None:
    global _last_call
    min_gap = 0.11 if os.environ.get("NCBI_API_KEY") else 0.35
    wait = min_gap - (time.monotonic() - _last_call)
    if wait > 0:
        time.sleep(wait)
    _last_call = time.monotonic()


def http_get_json(url: str, params: dict | None = None, retries: int = 3, timeout: int = 30) -> dict:
    if params:
        url = f"{url}?{urllib.parse.urlencode(params, doseq=True)}"
    last_err: Exception | None = None
    for attempt in range(retries):
        _throttle()
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                raise
            last_err = e
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
            last_err = e
        time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Request failed after {retries} attempts: {url}\n{last_err}")


def ncbi_params(extra: dict) -> dict:
    p = {"tool": "med-ai-magicians", "retmode": "json"}
    if os.environ.get("NCBI_EMAIL"):
        p["email"] = os.environ["NCBI_EMAIL"]
    if os.environ.get("NCBI_API_KEY"):
        p["api_key"] = os.environ["NCBI_API_KEY"]
    p.update(extra)
    return p


def esearch(term: str, **kw) -> list[str]:
    data = http_get_json(f"{EUTILS}/esearch.fcgi", ncbi_params({"db": "pubmed", "term": term, **kw}))
    return data.get("esearchresult", {}).get("idlist", [])


def esummary(pmids: list[str]) -> dict[str, dict]:
    """Return {pmid: summary}. Missing/invalid PMIDs come back with an 'error' key."""
    out: dict[str, dict] = {}
    for i in range(0, len(pmids), 200):
        chunk = pmids[i : i + 200]
        data = http_get_json(f"{EUTILS}/esummary.fcgi", ncbi_params({"db": "pubmed", "id": ",".join(chunk)}))
        result = data.get("result", {})
        for pmid in chunk:
            out[pmid] = result.get(pmid, {"error": "not returned"})
    return out


_WORD = re.compile(r"[a-z0-9]+")
_STOP = set(
    "a an and are as at be by for from in into is it of on or than that the their this to was were with "
    "vs versus study trial review patients effect effects using use based among".split()
)


def words(text: str) -> set[str]:
    return {w for w in _WORD.findall(text.lower()) if w not in _STOP and len(w) > 2}


def overlap(claimed: str, actual: str) -> float:
    """Share of the claimed text's meaningful words that appear in the actual title (0..1)."""
    c, a = words(claimed), words(actual)
    if not c:
        return 1.0
    return len(c & a) / len(c)


def md_escape(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ").strip()
