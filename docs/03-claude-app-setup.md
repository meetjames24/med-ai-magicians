# Level 2: Claude app setup (connectors + skills)

Works in the Claude desktop, web and mobile apps. Menu names change between versions; if a step
doesn't match, search the app's Settings for the word in **bold**.

## A. Connect live medical sources

1. Open **Settings → Connectors** and browse the directory.
2. Search for and enable **PubMed**. Also worth adding: **ClinicalTrials.gov**, **bioRxiv/medRxiv**.
   (Availability varies by plan and region.)
3. Test it: *"Using PubMed, find RCTs from the last two years on SGLT2 inhibitors in HFpEF. List PMIDs."*
4. Then verify: *"Use the citation-auditor skill on your last answer."*

## B. Install the skills

1. Get the zips: download them from this repo's **Releases**, or run `python3 scripts/install.py --zips-only` and open `dist/`.
2. In the app, open **Settings → Capabilities → Skills** (it may be under *Customize*) and upload each zip.
3. Make sure **code execution / file creation** is on if your plan offers it. `lecture-to-anki` uses it to write the TSV file.
4. Test: *"OSCE practice: chest pain history, finals level."*

## C. Make a grounded tutor for one module

1. Create a **Project** named after the module.
2. Upload the module's slides, handouts and past questions (your own course material, no patient data).
3. Project instructions:
   ```
   Answer only from the uploaded files. Cite the file and slide/page for every fact.
   If the files don't cover it, say "not in course material" before answering from general knowledge.
   Default to Socratic questioning unless I ask for an explanation.
   ```

## D. Daily habit

| When | Do |
|---|---|
| Before a lecture | "Ward round me on last week's module, 5 questions." |
| After a lecture | Upload the slides → `lecture-to-anki` → spot-check 5 cards → import |
| Journal club | `paper-appraisal` on the PMID, then read the paper yourself |
| Any AI answer you'll rely on | `ai-error-hunter` + `citation-auditor` |

→ Next: [Claude Code + MCP](04-claude-code-and-mcp.md)

---
<sub>🪄 Med AI Magicians · by [@meetjamesmed](https://instagram.com/meetjamesmed) · [github.com/meetjames24/med-ai-magicians](https://github.com/meetjames24/med-ai-magicians)</sub>
