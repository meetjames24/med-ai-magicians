# Session 5: Automations and agents

**Goal:** routine work runs on a schedule, and every pipeline ends in a human check.

## Timeline (90 min)

| Min | Activity |
|---|---|
| 0–10 | Show a digest issue arriving by email from the GitHub Action |
| 10–35 | **Everyone forks the repo** and sets up the weekly digest (`docs/05-automations.md`, Option A) |
| 35–55 | **Two-agent review:** agent 1 writes a case summary; agent 2 runs `ai-error-hunter` on it; the student judges between them |
| 55–80 | Teams design one pipeline of their own on the pipeline canvas (below) |
| 80–90 | Each team names its pipeline's verification step and its blind spot |

## Pipeline canvas

```
Trigger:        (schedule / new file / manual)
Inputs:
Steps:          1. …  2. …  3. …
AI does:
Tools/connectors:
Human checks:   (what, when, who)
Output:         (where it lands: email, folder, Anki)
Blind spot:     (what this pipeline cannot catch)
Kill switch:    (how you stop it)
```

## Discussion: the Level 4 trap

- Automation scales errors as well as work. Where does an error enter your pipeline, and where would you notice it?
- What should a pipeline **never** be allowed to do without a human? (Send messages to patients, change records, …)

## Homework

Let your pipeline run for a week. Bring one thing it got wrong.

---
<sub>🪄 Med AI Magicians · by [@meetjamesmed](https://instagram.com/meetjamesmed) · [github.com/meetjames24/med-ai-magicians](https://github.com/meetjames24/med-ai-magicians)</sub>
