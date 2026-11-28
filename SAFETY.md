# Safety rules

These apply to every skill, tool and session in this repo.

## 1. Commit before you ask
Write your own answer (differential, mechanism, dose, plan) **before** you see the AI's.
Students shown an AI differential first anchor on it heavily. Committing first is the cheapest protection there is.

## 2. Verify what touches a patient
Anything that could change what happens to a patient (doses, contraindications, interactions,
diagnostic thresholds, emergency steps) gets checked against a **primary source**:

| Claim type | Check against |
|---|---|
| Drug dose / interaction | National formulary (e.g. BNF), the product label (SmPC / FDA label) |
| Management | Current guideline (ESC, NICE, national society). Check the version date |
| Evidence claim | The paper itself, not the abstract, not the AI summary |
| Citation | `tools/verify_citations.py` or PubMed directly |

## 3. No patient-identifiable data in consumer AI
No names, dates of birth, record numbers, photos with faces, rare-disease + location combinations,
or free text copied from a chart. Under GDPR, health data is special-category data. Anonymise, or use
tools your institution has approved for clinical data. When in doubt, leave it out.

## 4. Log errors
Every caught error goes in the error bank (`tools/error_bank.py add`). It's how the class gets smarter than the tool.

## 5. Disclose
Say when AI helped with an assignment, the same way you'd cite a source. Follow your school's academic-integrity policy.

## 6. Know the limits
- AI output is a **draft**, never a decision.
- These tools are for **education**. They are not medical devices.
- Third-party MCP servers and skills run with your permissions. Read what you install.

---
<sub>🪄 Med AI Magicians · by [@meetjamesmed](https://instagram.com/meetjamesmed) · [github.com/meetjames24/med-ai-magicians](https://github.com/meetjames24/med-ai-magicians)</sub>
