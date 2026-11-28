# Session 4: Build a tool in 90 minutes

**Goal:** students learn they can build what they need, and that they're responsible for every fact inside it.

## Timeline (90 min)

| Min | Activity |
|---|---|
| 0–10 | Demo: build a tiny quiz app live from a 5-line spec |
| 10–20 | Teams of 3 pick a tool (list below) and write a spec: user, inputs, outputs, "done means…" |
| 20–65 | **Build** with Claude Code, Claude artifacts or any AI app builder. Ship ugly; working beats pretty. |
| 65–80 | **Content audit:** run `ai-error-hunter` on the tool's medical content. Fix or remove anything unverified. |
| 80–90 | 60-second demos |

## Tool menu

| Tool | Data you'll need |
|---|---|
| ECG rhythm quiz | Rhythm descriptions with sources |
| Drug-class flashcards (two-way) | `drugs.csv` with a source column |
| Murmur timing trainer | Text descriptions + where heard + manoeuvres |
| Acid–base calculator with teaching steps | Formulas (show every variable) |
| Cranial nerve exam checklist + self-timer | Your school's exam routine |
| Error-bank flashcards | `error-bank/errors.csv` |

## Spec template

```
Tool name:
User: (e.g. 2nd-year student revising cardiology)
It does: (one sentence)
Inputs: | Outputs:
Content source: (lecture X, guideline Y, textbook chapter Z)
Done means: (3 testable criteria)
Not doing: (scope limits)
```

## Builder's rules

1. Put a **source** next to every fact in your data.
2. The tool shows its sources to the user.
3. Formulas show every variable and its units.
4. A clinician or tutor checks the content before you share it beyond your team.

---
<sub>🪄 Med AI Magicians · by [@meetjamesmed](https://instagram.com/meetjamesmed) · [github.com/meetjames24/med-ai-magicians](https://github.com/meetjames24/med-ai-magicians)</sub>
