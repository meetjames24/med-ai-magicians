# Quickstart: Level 1 in 15 minutes (no coding)

## 1. Pick your tools

| Job | Use | Why |
|---|---|---|
| Explaining, tutoring, quizzing | Claude / ChatGPT / Gemini | Good teachers, unreliable librarians |
| Facts from *your* course | NotebookLM or a Claude Project loaded with your slides | Answers only from your material |
| Clinical evidence questions | OpenEvidence, or Claude with the PubMed connector | Answers come with real citations |
| Literature searches | PubMed (with AI help), Elicit, Consensus | Search engines, not chatbots |

**Rule:** chatbots explain; grounded tools supply facts.

## 2. Learn the loop

```
COMMIT    → write your answer first (30 seconds is enough)
ASK       → ask a grounded tool
CHALLENGE → "What would make this wrong? What's the dangerous miss?"
VERIFY    → check the 3 claims that matter most against a primary source
LOG       → record any error you caught
```

## 3. Copy these prompts

See [`prompts/library.md`](../prompts/library.md). The four to start with:

- **Tutor:** "Don't give me the answer. Ask me questions until I can explain ___ myself."
- **Attending:** "Ward round me on ___. One question at a time. Score me at the end."
- **Red team:** "Find the 3 most dangerous errors or omissions in this answer, ranked by patient harm."
- **Source check:** "For every factual claim you just made, give the guideline or PMID. Say 'unsure' where you are."

## 4. Do the first exercise

Open `course/session-1-failure-modes.md` and try the five planted-error cases.

## 5. Next level

→ [Connect Claude to PubMed and install the skills](03-claude-app-setup.md)

---
<sub>🪄 Med AI Magicians · by [@meetjamesmed](https://instagram.com/meetjamesmed) · [github.com/meetjames24/med-ai-magicians](https://github.com/meetjames24/med-ai-magicians)</sub>
