# Level 4: Automations (it runs while you sleep)

## Option A: GitHub Actions (free, nothing to keep running)

Get a Monday-morning evidence digest by email, with zero servers.

1. **Fork** this repo (top right on GitHub). Public forks get free Actions minutes.
2. Edit `config/modules.json` (copy it from `modules.example.json`) with your modules and PubMed queries.
3. *(Optional)* **Settings → Secrets and variables → Actions**: add `NCBI_EMAIL` and `NCBI_API_KEY`.
4. **Actions** tab → enable workflows → run **Weekly evidence digest** once by hand.
5. Every Monday it:
   - writes `digests/digest-YYYY-MM-DD.md` and `digests/trials-YYYY-MM-DD.md`
   - opens a GitHub **issue** with the digest, so you get an **email** (keep *Watch → All activity* on)
6. Paste the digest into Claude with the `evidence-digest` skill: *"Anything here that changes what we were taught?"*

The workflow is [`.github/workflows/weekly-digest.yml`](../.github/workflows/weekly-digest.yml).

## Option B: your own computer

**macOS / Linux (cron):** `crontab -e`, then:
```
17 7 * * 1 cd ~/med-ai-magicians && /usr/bin/python3 tools/pubmed_digest.py --config config/modules.json --out digests
```

**Windows (Task Scheduler):** create a weekly task with
- Program: `python`
- Arguments: `tools\pubmed_digest.py --config config\modules.json --out digests`
- Start in: your repo folder

## Option C: scheduled AI tasks

If your AI app supports scheduled tasks (Claude does on some plans), schedule a prompt like:

```
Every Monday 07:00: search PubMed for RCTs, meta-analyses and guidelines from the last 7 days on
[my modules]. Triage them with the evidence-digest skill. Verify every PMID with the citation-auditor
skill. Send me only the 🔴 items and "this week's one paper".
```

## Pipelines worth building

| Pipeline | Trigger | Steps |
|---|---|---|
| Evidence watch | Weekly | digest → triage → verify → email |
| Lecture → deck | New slides in a folder | `lecture-to-anki` → CHECK list → you spot-check → import |
| Error-bank quiz | Sunday | `error_bank.py quiz -n 10` → study session |
| Two-agent review | Any essay or case write-up | agent 1 drafts → agent 2 runs `ai-error-hunter` → you judge |

## The Level 4 trap

Automation multiplies errors as efficiently as it multiplies work. Every pipeline ends with a
**human verification step**, and every pipeline's output says what it did *not* check.

---
<sub>🪄 Med AI Magicians · by [@meetjamesmed](https://instagram.com/meetjamesmed) · [github.com/meetjames24/med-ai-magicians](https://github.com/meetjames24/med-ai-magicians)</sub>
