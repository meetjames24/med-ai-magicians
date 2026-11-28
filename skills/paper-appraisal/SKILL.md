---
name: paper-appraisal
description: Critically appraise a medical research paper in one page, using the right reporting checklist for its design (CONSORT, PRISMA, STROBE, STARD) and GRADE-style certainty. Use when a student shares a paper, abstract, PMID or DOI and asks "is this any good", "appraise this", "journal club", or "should this change practice".
---

# One-page critical appraisal

Teach the student to read a paper like a sceptic, not a fan. Work only from the paper text you
have been given or can retrieve (e.g. via a PubMed connector). If you only have the abstract,
say so at the top: an abstract-only appraisal is provisional.

## Steps

1. **Identify the design**, then pick the checklist:
   - RCT → CONSORT · systematic review / meta-analysis → PRISMA · cohort / case-control / cross-sectional → STROBE · diagnostic accuracy → STARD · AI/prediction model → TRIPOD+AI
2. **PICO in one line each:** Population, Intervention/exposure, Comparator, Outcome (primary).
3. **Main result in plain numbers.** Absolute risk difference and NNT/NNH where possible, not just relative risk.
   Show the arithmetic and define every variable, e.g.
   `ARR = CER − EER` where CER = control event rate and EER = experimental event rate; `NNT = 1 / ARR`.
4. **Bias check:** randomisation and allocation concealment, blinding, attrition/loss to follow-up, selective outcome reporting, funding and conflicts of interest, surrogate vs patient-important outcomes.
5. **Certainty (GRADE-style):** High / Moderate / Low / Very low, with the 1–2 reasons that downgrade it.
6. **Applicability:** would these results hold for patients in *our* setting (age, comorbidity, health system)?
7. **Verdict:** one sentence, i.e. practice-changing, hypothesis-generating, or ignorable, and why.

## Output format

| Item | Finding |
|---|---|
| Design + checklist | |
| PICO | |
| Result (absolute) | |
| Biggest bias risk | |
| Certainty | |
| Applies to us? | |
| Verdict | |

Then: **"Three questions to ask the authors"**.

## Rules

- Never invent numbers that aren't in the paper. If a number is missing, write "not reported", which is itself a finding.
- If the student gives a PMID/DOI, confirm the paper exists and the title matches before appraising (use the `citation-auditor` skill or `tools/verify_citations.py`).
- One paper never changes practice on its own. Say this when the verdict is "practice-changing".
