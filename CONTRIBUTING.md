# Contributing

## Most wanted
- **Error-bank entries.** Real AI errors you caught on course material. Every entry needs a verifiable `source` (guideline name + year, drug label, or PMID). No patient data.
- **New skills.** One folder in `skills/<name>/SKILL.md` with `name` and `description` frontmatter. Keep it under ~120 lines. It must follow [SAFETY.md](SAFETY.md).
- **Translations** of the course and skills (Greek, Spanish, German, French, …): `course/i18n/<lang>/`.
- **Module configs** for `config/` (PubMed queries for a full curriculum year).

## Rules
- Run tests: `python3 -m unittest discover tests` (add `LIVE=1` to hit the real APIs).
- Tools stay **standard-library only**, so students can run them with nothing installed.
- Don't add references you haven't checked. Run `python3 tools/verify_citations.py` on your PR text.

## Adding to the error bank
```bash
python3 tools/error_bank.py add
```
Then open a PR with the new rows in `error-bank/errors.csv`.

---
<sub>🪄 Med AI Magicians · by [@meetjamesmed](https://instagram.com/meetjamesmed) · [github.com/meetjames24/med-ai-magicians](https://github.com/meetjames24/med-ai-magicians)</sub>
