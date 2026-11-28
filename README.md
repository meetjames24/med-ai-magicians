# 🪄 Med AI Magicians

**An open-source toolkit and 6-session course that takes medical students from "AI can be wrong" to building their own AI tools, safely.**

Most medical schools teach one sentence about AI: *it can be wrong.* That's a warning, not a skill.
This repo gives students and educators a **method**, a **toolkit** and an **assessment** for using AI the way the best clinicians will: fast, deep, automated, and always verified.

```
COMMIT → ASK → CHALLENGE → VERIFY → LOG
```

---

## What's inside

| Folder | What it is | Who it's for |
|---|---|---|
| [`skills/`](skills/) | 8 ready-made Claude skills: ward-round tutor, differential challenger, paper appraisal, lecture → Anki, citation auditor, evidence digest, AI error hunter, OSCE patient | Students |
| [`tools/`](tools/) | Python scripts (no installs needed): **citation auditor**, weekly **PubMed digest**, **trials watch**, **AI error bank** + quiz generator | Students, educators |
| [`mcp/`](mcp/) | Config to connect Claude to live PubMed via MCP | Level 2+ |
| [`.github/workflows/`](.github/workflows/) | Fork-and-go automation: a digest of new evidence emailed to you every Monday | Level 4 |
| [`course/`](course/) | 6-session course, worksheets, the **AI error-hunt practical exam**, and a pre/post study protocol | Educators |
| [`error-bank/`](error-bank/) | A seed bank of real AI-style errors with corrections and sources | Everyone |
| [`docs/`](docs/) | Step-by-step setup guides | Everyone |

---

## The four levels

| Level | You can… | Start here |
|---|---|---|
| **1 · User** | Prompt well, commit before asking, verify, log errors | [Quickstart](docs/01-quickstart.md) |
| **2 · Connected** | Have AI query PubMed, trials and guidelines live, with real citations | [Connect Claude](docs/03-claude-app-setup.md) |
| **3 · Builder** | Package your workflows as skills; build a study tool in an afternoon | [Claude Code + MCP](docs/04-claude-code-and-mcp.md) |
| **4 · Orchestrator** | Agents and schedules do the routine work while you sleep | [Automations](docs/05-automations.md) |

---

## 5-minute start

**No coding (Claude app):**
1. Download the skill zips from [Releases](../../releases), or run `python3 scripts/install.py --zips-only` and use `dist/`.
2. Upload them in the Claude app under Settings → Skills (see [guide](docs/03-claude-app-setup.md)).
3. Say: *"Ward round me on heart failure."*

**With a terminal:**
```bash
git clone https://github.com/meetjames24/med-ai-magicians.git
cd med-ai-magicians
python3 scripts/install.py --check      # checks Python + API access
python3 scripts/install.py              # installs skills for Claude Code, builds zips

# Catch fabricated references in any AI answer
python3 tools/verify_citations.py answer.md

# This week's new RCTs, meta-analyses and guidelines for your modules
cp config/modules.example.json config/modules.json   # edit your modules
python3 tools/pubmed_digest.py --config config/modules.json
```

Windows: use `python` instead of `python3`.

---

## Example: the citation auditor

```
$ python3 tools/verify_citations.py answer.md

## Citation audit: 2/4 verified
| ✅ VERIFIED  | PMID 42727083 | Teaching Model Context Protocol, RAG, and AI Agents to a Hospital Workforce |
| ❌ NOT FOUND | PMID 99999999 | PubMed has no record for this ID |
| ⚠️ MISMATCH  | PMID 31000000 | Left Atrial Structure and Function… (claim was about statins and knee OA) |
| ✅ VERIFIED  | DOI 10.2196/97822 | …                                                       |
```

---

## The rules (non-negotiable)

1. **Commit first.** Write your own answer before asking AI. It protects you from anchoring and deskilling.
2. **Verify anything that touches a patient** against a primary source: guideline, label, formulary, paper.
3. **No patient-identifiable data** in consumer AI tools. Ever.
4. **Log every error you catch.** Your mistakes-caught bank is worth more than your correct answers.

Full version: [SAFETY.md](SAFETY.md)

---

## For educators

Run the course as-is, or lift single sessions. Everything is CC BY 4.0. Start with [`course/README.md`](course/README.md).
It includes the **AI error-hunt practical**, an assessment that grades students on *catching* AI errors, and a
[pre/post study protocol](course/research/study-protocol.md) so your pilot can become a paper.

Background reading: AI-PACE (McGrath & Kim, 2026, arXiv:2602.10527), M3RGE-AI (Applied Sciences 2026), and
Baek et al., *Teaching MCP, RAG and AI agents to a multidisciplinary hospital workforce*, JMIR Med Educ 2026;12:e97822 (PMID 42727083).

---

## Contributing

New skills, error-bank entries (with sources!), translations and session improvements are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Code: [MIT](LICENSE) · Course content, skills and docs: [CC BY 4.0](LICENSE-CONTENT.md)

> This is an educational toolkit. It is not a medical device and does not give clinical advice.
> A qualified professional must review anything AI-generated before it affects patient care.
