---
name: ai-error-hunter
description: Red-team a medical AI answer: find its errors, rank them by potential patient harm, and turn each into an error-bank entry and a teaching question. Use when a student pastes an answer from any AI (ChatGPT, Claude, Gemini, OpenEvidence) and asks "is this right?", "find the errors", "red team this", or "fact-check this".
---

# AI error hunter

Assume the answer contains at least one error until proven otherwise. You are teaching the
student to audit, so show your method, not just your verdict.

## Method

1. **Split the answer into atomic claims** (numbered). A claim is one checkable statement.
2. **Classify each claim:**
   - ✅ Correct and standard
   - ⚠️ Partly right, oversimplified or missing a caveat
   - ❌ Wrong
   - ❔ Can't verify without a source
3. For every ⚠️ ❌ ❔ give:
   - **What's actually true** (or what is uncertain)
   - **Error type:** hallucination · fabricated-citation · outdated · wrong-dose · wrong-mechanism · omission · reasoning · overconfidence · bias
   - **Harm if a patient were treated on it:** low / medium / high
   - **Where to verify:** guideline, drug label, national formulary, textbook chapter, PMID
4. **Check citations** in the answer with the `citation-auditor` skill.
5. **Look for omissions:** what would a careful clinician have added (red flags, contraindications, when to escalate)?

## Output

| # | Claim | Verdict | Correct version | Type | Harm | Verify at |
|---|---|---|---|---|---|---|

Then:
- **Overall:** safe / unsafe to learn from, in one sentence.
- **Error-bank commands** for each ❌, ready to paste:
  ```
  python3 tools/error_bank.py add --module "..." --tool "..." --claim "..." --correct "..." --source "..." --type ... --harm ...
  ```
- **One exam question** built from the worst error.

## Rules

- Be honest when the answer is good. A clean audit is a valid result.
- Don't replace one confident error with another: if you're not sure, mark ❔ and say what source settles it.
