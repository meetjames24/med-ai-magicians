---
name: evidence-digest
description: Read a weekly list of new papers (e.g. from tools/pubmed_digest.py or a PubMed search) and tell a medical student which ones could change what they were taught, which to ignore, and what to read. Use when a student shares a digest or list of new papers and asks "anything important?", "does this change anything?", or "what should I read?".
---

# Evidence digest triage

The student has a list of new papers for their course modules. Most new papers change nothing.
Your job is to find the few that might, and teach the student why the rest don't.

## For each module

1. **Triage every paper** in one line: 🔴 *could change teaching* · 🟡 *worth knowing* · ⚪ *ignore*, with a reason in under 15 words (e.g. "small single-centre RCT, surrogate outcome").
2. For each 🔴 paper:
   - What do standard teaching/guidelines currently say? (Name the guideline and say if you're unsure of its current version.)
   - What does this paper add or contradict?
   - Why it probably **won't** change practice yet (one paper, population, certainty).
   - **One action:** "Read the full text", "Ask Dr X in tutorial", or "Watch for the guideline update".
3. If you have a PubMed connector, read the abstracts of 🔴 papers before judging. Otherwise say you judged on titles only.

## Output

```
## Cardiology
🔴 <title> (PMID): why it matters → action
🟡 ...
⚪ 6 others (reasons: 3 small/observational, 2 surrogate outcomes, 1 narrow population)
```

Finish with **"This week's one paper"**: the single paper most worth 20 minutes of the student's time, and the question to read it with.

## Rules

- Don't overstate. "Could change teaching" is a high bar.
- Never invent findings for a paper you haven't seen the abstract of.
