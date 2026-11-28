# Study protocol: evaluating the course (pre/post)

Turn the pilot into a publishable study. Adapt this and get **ethics approval before you collect any data**.

## Design
Single-group pre/post (minimum), or a **waitlist-controlled** design if two cohorts are available, which is stronger.

## Primary outcome
**Error-detection score** on matched parallel forms of the [AI error-hunt practical](../assessment/ai-error-hunt-practical.md):
form A before session 1, form B after session 6 (counterbalance A and B across students).

## Secondary outcomes

| Outcome | Measure |
|---|---|
| Anchoring | Students write a differential for a vignette, then see an AI differential containing one wrong diagnosis, then revise. Anchoring = adopting the wrong diagnosis. Compare pre vs post. |
| Citation verification behaviour | % of AI citations students check in a timed task |
| Confidence calibration | Confidence (0–100) per claim vs correctness (Brier score) |
| Self-efficacy | Short Likert survey (validated AI-literacy scale if available in your language) |
| Behaviour at 3 months | Self-reported weekly use of the loop; error-bank entries per student |

**Brier score:** `BS = (1/N) Σ (fᵢ − oᵢ)²`
- `N` = number of claims rated
- `fᵢ` = the student's stated confidence that claim *i* is correct, as a probability (0–1)
- `oᵢ` = 1 if the claim really is correct, 0 if not
- 0 = perfect calibration; 0.25 = no better than always saying 50%

## Analysis
- Paired t-test or Wilcoxon signed-rank on the primary outcome
- McNemar's test for anchoring (adopted the wrong diagnosis: yes/no, pre vs post)
- Report effect sizes with 95% CIs

## Sample size
To detect a medium effect (d = 0.5) with 80% power at α = 0.05 (paired, two-sided), you need **~34 students**. Recruit ~45 to allow for dropout.

## Ethics checklist
- [ ] Ethics committee approval
- [ ] Informed consent; participation doesn't affect grades
- [ ] Data pseudonymised; GDPR-compliant storage
- [ ] No patient data anywhere in the materials

## Where to publish
JMIR Medical Education, BMC Medical Education, Medical Teacher, MedEdPublish, or AMEE conference abstracts.
Report using the **GREET** checklist for educational interventions.

---
<sub>🪄 Med AI Magicians · by [@meetjamesmed](https://instagram.com/meetjamesmed) · [github.com/meetjames24/med-ai-magicians](https://github.com/meetjames24/med-ai-magicians)</sub>
