<p align="center">
  <img src="assets/screenshots/00-hero.png" alt="Med AI Magicians by @meetjamesmed" width="100%">
</p>

<p align="center">
  <b>Open-source AI toolkit + course for medical students · by <a href="https://instagram.com/meetjamesmed">@meetjamesmed</a></b><br>
  <a href="https://github.com/meetjames24/med-ai-magicians/actions/workflows/ci.yml"><img src="https://github.com/meetjames24/med-ai-magicians/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <img src="https://img.shields.io/badge/code-MIT-blue"> <img src="https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey"> <img src="https://img.shields.io/badge/python-3.9%2B-3776AB"> <img src="https://img.shields.io/badge/dependencies-none-brightgreen"> <img src="https://img.shields.io/badge/follow-%40meetjamesmed-8a5cf6">
</p>

---

## Why this exists

Every medical student already uses AI. Almost none were taught **how**.

The official training is usually one sentence: *"AI can be wrong."* That's a warning, not a skill. It doesn't tell you **which** answers are wrong, **how** to check them fast, or how to make AI do real work for you.

| What schools teach | What you actually need |
|---|---|
| "AI can be wrong" | A 60-second method to **find out where it's wrong** |
| "Check your sources" | A tool that **checks every reference for you**, live |
| "Don't over-rely on it" | A habit that **stops it from anchoring your thinking** |
| Nothing | Make AI **connect to PubMed**, **build your study tools**, and **run while you sleep** |

**Why it matters:**
- 🧠 **Anchoring is real.** In one study, 73% of medical students showed significant anchoring bias when shown an AI-generated differential first ([M3RGE-AI, 2026](https://mdpi.com/2076-3417/16/12/5946)).
- 📚 **Fabricated references look exactly like real ones.** A fake PMID turns a false claim into one that *looks* checked.
- 🏥 **Hospitals are already training staff in AI agents.** One curriculum gave 37% of its time to MCP (Baek et al., *JMIR Med Educ* 2026, PMID 42727083). Students should arrive ahead of that, not behind it.
- ⏱️ **The students who learn this now get years of leverage.** Faster study, better research, and tools nobody else in the year has.

> **The goal:** students who use AI like magicians. Fast, deep, automated, and never fooled by it.

---

## The method

<p align="center"><img src="assets/screenshots/06-levels.png" alt="COMMIT ASK CHALLENGE VERIFY LOG and the 4 levels" width="100%"></p>

**One loop for every AI answer:**

| Step | Do this | Why |
|---|---|---|
| **1. COMMIT** | Write your own answer first (30 seconds) | Stops AI from anchoring you |
| **2. ASK** | Use a grounded tool (your slides, PubMed) | Facts come from sources, not memory |
| **3. CHALLENGE** | "What would make this wrong?" | AI agrees with you unless you push |
| **4. VERIFY** | Check the 3 claims that matter | That's where harm hides |
| **5. LOG** | Record any error you caught | Your class builds its own exam bank |

---

## What's inside

### 1 · Citation auditor: catch fake references in seconds

<img src="assets/screenshots/01-citation-auditor.png" alt="Citation auditor catching a fake PMID and a mismatched paper" width="100%">

```bash
python3 tools/verify_citations.py ai-answer.md
```
Checks every PMID and DOI live against PubMed and Crossref, and flags:
- ❌ **NOT FOUND**: the reference was made up
- ⚠️ **MISMATCH**: a real paper that doesn't say what the AI claims
- 🛑 **RETRACTED**: the paper was withdrawn

---

### 2 · Weekly evidence digest: never miss a practice-changing paper

<img src="assets/screenshots/02-evidence-digest.png" alt="Weekly PubMed digest per module" width="100%">

```bash
python3 tools/pubmed_digest.py --config config/modules.json
```
New RCTs, meta-analyses and guidelines for **your** modules. Fork the repo and a free GitHub Action **emails it to you every Monday**.

---

### 3 · Trials watch: see where your field is heading

<img src="assets/screenshots/03-trials-watch.png" alt="New ClinicalTrials.gov registrations" width="100%">

```bash
python3 tools/trials_watch.py --condition "breast cancer" --country Greece --days 60
```
Newly registered trials, by condition and country. Today's trials are tomorrow's guidelines, and the sponsors are the people to email about research.

---

### 4 · AI error bank: every caught error becomes an exam question

<img src="assets/screenshots/04-error-bank.png" alt="AI error bank and quiz generator" width="100%">

```bash
python3 tools/error_bank.py add             # log an error in one line
python3 tools/error_bank.py quiz -n 10      # "spot the AI mistake" quiz
python3 tools/error_bank.py stats           # which errors does AI make on our course?
```

---

### 5 · Eight Claude skills: say one line, get a senior's method

<img src="assets/screenshots/05-skills.png" alt="8 Claude skills" width="100%">

| Skill | Say this | You get |
|---|---|---|
| `socratic-ward-round` | "Ward round me on heart failure" | Attending-style questioning, scorecard |
| `differential-challenger` | "Here's my DDx for this case…" | Can't-miss diagnoses, anchoring check |
| `osce-patient` | "OSCE practice: chest pain history" | Simulated patient, then marks /24 |
| `ai-error-hunter` | "Red team this AI answer" | Claim-by-claim audit ranked by harm |
| `citation-auditor` | "Are these references real?" | Exists · right paper · retracted · supports claim |
| `paper-appraisal` | "Appraise PMID 42727083" | One-page appraisal, NNT, GRADE |
| `evidence-digest` | "Anything important this week?" | 🔴 🟡 ⚪ triage of new papers |
| `lecture-to-anki` | "Make Anki cards from these slides" | Importable deck, every card sourced |

---

## How to use it

Pick your path. Each one builds on the one before.

### 🟢 Path A: no coding (2 minutes)
1. Download the skill zips from **[Releases](../../releases)**.
2. In the Claude app: **Settings → Skills**, then upload them ([full guide](docs/03-claude-app-setup.md)).
3. In **Settings → Connectors**, turn on **PubMed**.
4. Type: *"Ward round me on heart failure."*

### 🔵 Path B: terminal (10 minutes)
```bash
git clone https://github.com/meetjames24/med-ai-magicians.git
cd med-ai-magicians
python3 scripts/install.py --check     # checks Python and API access
python3 scripts/install.py             # installs skills for Claude Code + builds zips
python3 tools/verify_citations.py my-ai-answer.md
```
Windows: type `python` instead of `python3`. Nothing else to install.

### 🟣 Path C: on autopilot (15 minutes)
1. **Fork** this repo.
2. Copy `config/modules.example.json` to `config/modules.json` and add your modules.
3. Go to **Actions** and run **Weekly evidence digest** once.
4. Every Monday you get an email with new evidence and trials. ([guide](docs/05-automations.md))

### 🟡 Path D: build your own tools
Connect PubMed via MCP, write your own skills, and build a study app in 90 minutes → [Level 3 guide](docs/04-claude-code-and-mcp.md)

---

## For educators: a ready-to-run course

| # | Session | Students walk out with |
|---|---|---|
| 1 | [How AI fails](course/session-1-failure-modes.md) | Caught 4/5 planted errors |
| 2 | [Live evidence](course/session-2-connected.md) | An evidence brief, every PMID verified |
| 3 | [Skills](course/session-3-skills.md) | 3 personal skills |
| 4 | [Build a tool](course/session-4-build.md) | A working, verified study tool |
| 5 | [Automate](course/session-5-automate.md) | A weekly pipeline running |
| 6 | [Capstone](course/session-6-capstone.md) | A tool demoed to a real department |

Plus the **[AI error-hunt practical](course/assessment/ai-error-hunt-practical.md)**, an exam that grades students on *catching* AI errors, and a **[pre/post study protocol](course/research/study-protocol.md)** so your pilot can become a paper.

---

## The rules

1. **Commit first.** Your answer before the AI's.
2. **Verify anything that touches a patient** against a guideline, label, formulary or paper.
3. **No patient-identifiable data** in consumer AI. Ever.
4. **Log every error you catch.**

Full version: [SAFETY.md](SAFETY.md)

---

## Contribute

Wanted: new skills, error-bank entries (with sources), translations (Greek first), and module configs. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Built by **James Miller · [@meetjamesmed](https://instagram.com/meetjamesmed)**: filmmaker and builder working where medicine meets AI.
Follow **@meetjamesmed** for new skills, demos and the course in action.

Code: [MIT](LICENSE) · Content: [CC BY 4.0](LICENSE-CONTENT.md). Share it and adapt it, but credit **@meetjamesmed**.

> Educational toolkit. Not a medical device. A qualified professional must review anything AI-generated before it affects patient care.
