# Tools

Plain Python 3.9+, standard library only: nothing to install.

| Script | Does | Example |
|---|---|---|
| `verify_citations.py` | Checks every PMID/DOI exists, matches the claim and isn't retracted | `python3 tools/verify_citations.py answer.md` |
| `pubmed_digest.py` | New RCTs / meta-analyses / guidelines per module | `python3 tools/pubmed_digest.py --config config/modules.json` |
| `trials_watch.py` | New ClinicalTrials.gov registrations | `python3 tools/trials_watch.py --condition "sepsis" --country Greece` |
| `error_bank.py` | Log AI errors → quizzes and stats | `python3 tools/error_bank.py add` · `quiz -n 10` · `stats` |

Set `NCBI_EMAIL` (NCBI asks for it) and optionally `NCBI_API_KEY` (free, raises the rate limit from 3 to 10 requests/s):
https://www.ncbi.nlm.nih.gov/account/settings/

---
<sub>🪄 Med AI Magicians · by [@meetjamesmed](https://instagram.com/meetjamesmed) · [github.com/meetjames24/med-ai-magicians](https://github.com/meetjames24/med-ai-magicians)</sub>
