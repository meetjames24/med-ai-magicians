---
name: citation-auditor
description: Check that every reference in an AI-generated or student answer exists, is the paper it claims to be, and isn't retracted. Use when asked to "check these citations", "verify sources", "are these references real", or before trusting or submitting any text that contains PMIDs, DOIs or author-year references.
---

# Citation auditor

Fabricated and mismatched references are the most common way an AI answer looks right while
being wrong. Treat every citation as unverified until checked.

## How to check (best option first)

1. **Script (most reliable):** if you can run commands and the `med-ai-magicians` repo is available:
   ```
   python3 tools/verify_citations.py answer.md
   ```
   It checks every PMID/DOI against PubMed and Crossref and flags NOT FOUND, MISMATCH (wrong paper), RETRACTED.
2. **PubMed connector / MCP:** if connected, look up each PMID or DOI and compare the real title, authors, journal and year with what the text claims.
3. **Neither available:** say clearly that you **cannot verify** and give the student the PubMed links (`https://pubmed.ncbi.nlm.nih.gov/<PMID>/`) to check by hand. Never assert from memory that a reference exists.

## For author-year references with no ID ("Smith et al., 2021")

Search PubMed for author + year + key title words. If you can't find exactly one match, mark it **UNVERIFIABLE**.

## Output

| Citation | Status | Real paper | Does it support the claim? |
|---|---|---|---|

Statuses: ✅ VERIFIED · ⚠️ MISMATCH · ❌ NOT FOUND · 🛑 RETRACTED · ❔ UNVERIFIABLE

"Does it support the claim?": the paper existing isn't enough. Check whether the abstract actually
says what the text uses it for. Answer **Yes / Partly / No / Can't tell from abstract**.

End with: **"Safe to rely on: N of M."** Suggest logging any fabricated reference in the error bank:
`python3 tools/error_bank.py add`.
