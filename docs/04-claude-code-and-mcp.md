# Level 3: Claude Code, MCP and building your own tools

## 1. Install

- **Python 3.9+**: python.org (Windows: tick "Add to PATH")
- **uv** (runs MCP servers): https://docs.astral.sh/uv/getting-started/installation/
- **Claude Code** (optional, the agent in your terminal): see the official Claude Code docs at docs.claude.com

Then from this repo:

```bash
python3 scripts/install.py --check   # verifies Python, uv, and API access
python3 scripts/install.py           # copies skills to ~/.claude/skills
```

## 2. Add PubMed as an MCP server

This uses the community server [`pubmed-search-mcp`](https://pypi.org/project/pubmed-search-mcp/)
(PubMed, Europe PMC, MeSH and PICO query expansion). It's third-party: read its docs before you rely on it.

**Claude Code:**
```bash
claude mcp add pubmed-search -e NCBI_EMAIL=you@university.edu -- uvx pubmed-search-mcp
```

**Claude Desktop:** merge [`mcp/claude_desktop_config.example.json`](../mcp/claude_desktop_config.example.json) into
- macOS `~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows `%APPDATA%\Claude\claude_desktop_config.json`

then restart the app.

**Cursor / VS Code / any MCP client:** use [`mcp/mcp.example.json`](../mcp/mcp.example.json).

## 3. Build a tool in 90 minutes

Open Claude Code in an empty folder and paste a spec. Start small. Examples that students have found useful:

```
Build a single-file HTML app: an ECG rhythm quiz. 20 rhythms, each with a text description of the
strip features (rate, rhythm, P waves, QRS width), 4 multiple-choice answers, explanation after answering,
score at the end, and a "review my wrong answers" mode. No external libraries. Works offline.
```

```
Build a Python script that reads my Anki export (TSV) and the error bank CSV, finds topics where I
have many cards but also many logged AI errors, and prints the 10 topics I should review with a primary source.
```

```
Build a drug-class flashcard web app from drugs.csv (columns: drug, class, mechanism, key side effect,
key contraindication). Quiz me in both directions. Store progress in localStorage. Single HTML file.
```

**Builder's rule:** you're responsible for every fact inside your tool. Put the source column in the data, and run `ai-error-hunter` on the content before sharing it.

## 4. Write your own skill

A skill is a folder with one `SKILL.md`:

```markdown
---
name: my-skill-name
description: What it does and WHEN to use it (the trigger phrases). This line decides when it activates.
---

# Title
Instructions in plain language. Steps. Output format. Rules. Things it must never do.
```

Copy any skill in [`skills/`](../skills/) as a template. Good first skills:
- your school's OSCE mark scheme, as a variant of `osce-patient`
- "explain like the professor": your lecturer's frameworks and mnemonics
- "pharm card": a fixed format for every drug you learn

→ Next: [Automations](05-automations.md)

---
<sub>🪄 Med AI Magicians · by [@meetjamesmed](https://instagram.com/meetjamesmed) · [github.com/meetjames24/med-ai-magicians](https://github.com/meetjames24/med-ai-magicians)</sub>
