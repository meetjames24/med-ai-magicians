# Session 2: Connected (live evidence)

**Goal:** the AI stops answering from memory and starts querying sources, and students learn that a real citation can still be misused.

## Timeline (90 min)

| Min | Activity |
|---|---|
| 0–10 | Same question two ways: AI with no tools vs AI with the PubMed connector. Compare the citations. |
| 10–25 | Set-up: PubMed connector (app) or PubMed MCP (`docs/04`). Pairs help each other. |
| 25–35 | **PICO → search string:** students build a MeSH query with AI, then run it in PubMed directly to compare |
| 35–65 | **Evidence brief sprint:** each pair answers one clinical question (list below) |
| 65–80 | **Audit swap:** pairs swap briefs and run `citation-auditor` + "does it support the claim?" |
| 80–90 | Debrief: which errors survived the connector? |

## Brief questions (pick one)

- Do SGLT2 inhibitors reduce hospitalisation in heart failure with preserved ejection fraction?
- Is procalcitonin-guided antibiotic stopping safe in sepsis?
- Does early mobilisation after stroke improve 3-month outcomes?
- Is there evidence for GLP-1 receptor agonists in alcohol use disorder?
- Does intermittent fasting outperform continuous calorie restriction for weight loss?

## Evidence brief template

```
Question (PICO):
Search string used:
Best evidence (max 3, PMIDs):
What it shows (absolute numbers):
Certainty (GRADE-style) and why:
What current guidance says (name + year):
What I'm unsure about:
Citation audit: N/M verified, supports claim: Y/Partly/N
```

## Key lesson

The connector fixes **fabricated** references. It does not fix **misused** ones: a real paper cited
for a claim it doesn't make. That's why the audit asks "does it support the claim?"

## Homework

- Set up `tools/pubmed_digest.py` with your modules (`config/modules.example.json`).
- Run `paper-appraisal` on one paper from your digest, then read the full paper and grade the AI's appraisal.

---
<sub>🪄 Med AI Magicians · by [@meetjamesmed](https://instagram.com/meetjamesmed) · [github.com/meetjames24/med-ai-magicians](https://github.com/meetjames24/med-ai-magicians)</sub>
