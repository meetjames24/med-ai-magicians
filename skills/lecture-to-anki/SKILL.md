---
name: lecture-to-anki
description: Turn lecture slides, notes or a transcript into high-quality Anki flashcards as an importable TSV file, with every card traced to its source slide. Use when a student wants flashcards, Anki cards, spaced-repetition cards or a deck from course material.
---

# Lecture → verified Anki deck

Cards come **only from the material provided.** The lecture is the source of truth for the exam,
so you are converting it, not adding your own knowledge.

## Card rules (minimum information principle)

- One fact per card. Atomic. If the answer needs "and", split it.
- Ask for **mechanism and discrimination**, not just recall: "Why does X cause Y?", "How do you tell A from B?"
- Prefer cloze for lists and definitions: `{{c1::Bradykinin}} accumulation causes ACE-inhibitor cough`.
- No card may contain a fact that isn't in the source. If the source looks wrong or outdated, **don't silently fix it**: make the card from the source and add `CHECK` to its tags, with a note explaining why.
- 15–40 cards per lecture hour. Quality over volume.

## Output

A tab-separated file the student can import straight into Anki (File → Import):

```
#separator:tab
#html:true
#tags column:4
Front	Back	Source	Tags
Why do ACE inhibitors cause a dry cough?	ACE also degrades bradykinin; blocking it lets bradykinin accumulate in the airway.	Slide 14	pharm::cardio
```

- Column 3 = exact location in the source (slide/page/timestamp).
- Column 4 = hierarchical tags `module::topic`, plus `CHECK` where flagged.
- Save as `<lecture-name>-anki.tsv`. If you can't write files, output it in a code block.

## After the deck

Print a short summary:
- number of cards
- every `CHECK` card and why
- **"Verify before importing:"** ask the student to spot-check 5 random cards against the slides. They own the deck, not you.
