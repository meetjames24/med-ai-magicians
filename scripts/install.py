#!/usr/bin/env python3
"""One-command setup. Works on macOS, Windows and Linux with plain Python 3.9+.

  python3 scripts/install.py              # install skills for Claude Code + build upload zips
  python3 scripts/install.py --zips-only  # just build dist/*.zip for uploading in the Claude app
  python3 scripts/install.py --check      # check your setup and the APIs the tools use
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import urllib.request
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
DIST = os.path.join(ROOT, "dist")


def skill_dirs() -> list[str]:
    return sorted(d for d in os.listdir(SKILLS) if os.path.isfile(os.path.join(SKILLS, d, "SKILL.md")))


def build_zips() -> None:
    os.makedirs(DIST, exist_ok=True)
    for name in skill_dirs():
        path = os.path.join(DIST, f"{name}.zip")
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            for base, _, files in os.walk(os.path.join(SKILLS, name)):
                for f in files:
                    full = os.path.join(base, f)
                    z.write(full, os.path.relpath(full, SKILLS))  # zip contains <name>/SKILL.md
        print(f"  zip  {os.path.relpath(path, ROOT)}")


def install_claude_code() -> None:
    target = os.path.join(os.path.expanduser("~"), ".claude", "skills")
    os.makedirs(target, exist_ok=True)
    for name in skill_dirs():
        dst = os.path.join(target, name)
        if os.path.exists(dst):
            shutil.rmtree(dst)
        shutil.copytree(os.path.join(SKILLS, name), dst)
        print(f"  skill {name} -> {dst}")


def check() -> int:
    ok = True
    print(f"Python {sys.version.split()[0]}  {'OK' if sys.version_info >= (3, 9) else 'NEED 3.9+'}")
    for tool in ("uvx", "claude"):
        found = shutil.which(tool)
        print(f"{tool:7} {'found' if found else 'not found'}"
              + ("" if found else ("  (needed for the PubMed MCP server: https://docs.astral.sh/uv/)" if tool == "uvx"
                                   else "  (optional: Claude Code)")))
    for name, url in (("PubMed", "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/einfo.fcgi?retmode=json"),
                      ("ClinicalTrials.gov", "https://clinicaltrials.gov/api/v2/version"),
                      ("Crossref", "https://api.crossref.org/works/10.2196/97822")):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "med-ai-magicians"}), timeout=15) as r:
                print(f"{name:19} reachable ({r.status})")
        except Exception as e:
            ok = False
            print(f"{name:19} NOT reachable: {e}")
    if not os.environ.get("NCBI_EMAIL"):
        print("Tip: set NCBI_EMAIL to your email (NCBI asks for it), and NCBI_API_KEY for faster limits.")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zips-only", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.check:
        return check()
    print("Building skill zips (upload these in the Claude app):")
    build_zips()
    if not a.zips_only:
        print("Installing skills for Claude Code:")
        install_claude_code()
    print("\nDone. Next: docs/01-quickstart.md\nMed AI Magicians by @meetjamesmed: follow for new skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
