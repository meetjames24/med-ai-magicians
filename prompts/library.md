# Prompt library

Copy-paste versions for any AI tool. The `skills/` folder holds the full versions for Claude.

## Learning
| Name | Prompt |
|---|---|
| Socratic tutor | Don't give me the answer. Ask me one question at a time until I can explain ___ in my own words. Correct me only after I commit to an answer. |
| Attending | Ward round me on ___ at [pre-clinical/clinical/finals] level. Start with a vignette. One question at a time. Scorecard at the end. |
| Explain 3 ways | Explain ___ three ways: (1) to a 12-year-old, (2) to a 2nd-year med student with the mechanism, (3) as a one-line exam answer. |
| Compare | Make a table comparing ___ and ___: mechanism, key features, how to tell them apart at the bedside, the one test that separates them. |
| Teach-back | I'll explain ___. Grade my explanation for accuracy and completeness, and list what a consultant would add. |

## Reasoning
| Name | Prompt |
|---|---|
| Differential challenger | Here's my differential for this teaching case: ___. Which can't-miss diagnoses are missing? What finding doesn't fit my top diagnosis? |
| Pre-mortem | Assume my plan for this case failed and the patient deteriorated. What's the most likely reason? |
| Base rates | Reorder these diagnoses by how common they are for [age/sex/setting] and explain. |

## Verifying
| Name | Prompt |
|---|---|
| Source every claim | For each factual claim you just made, give the source (guideline + year, or PMID). Write "unsure" where you are. |
| Red team | Find the 3 most dangerous errors or omissions in this answer, ranked by potential patient harm. |
| Confidence | Rate your confidence (high/medium/low) in each statement above and say what would change it. |
| What changed | What has changed in the guidelines on ___ in the last 5 years? Name the guideline versions. |

## Research
| Name | Prompt |
|---|---|
| PICO | Turn my question into PICO and a PubMed search string with MeSH terms: ___ |
| Appraise | Appraise this paper with the right checklist for its design. Absolute numbers, biggest bias, GRADE certainty, one-line verdict. |
| Gap finder | From these abstracts, what question is nobody answering yet? |

**Always:** no patient-identifiable data. Commit before you ask. Verify what touches a patient.

---
<sub>🪄 Med AI Magicians · by [@meetjamesmed](https://instagram.com/meetjamesmed) · [github.com/meetjames24/med-ai-magicians](https://github.com/meetjames24/med-ai-magicians)</sub>
