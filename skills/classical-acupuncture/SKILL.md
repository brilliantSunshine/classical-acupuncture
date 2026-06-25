---
name: classical-acupuncture
description: Study and search a local classical acupuncture corpus based on 《针灸大成》 and 《针灸甲乙经》. Use when Codex needs to answer questions about acupuncture classics, acupoints, channels, needling/moxibustion passages, disease-pattern references, chapter lookup, text comparison, study notes, or source-backed summaries from these two books. Educational use only; not for individualized medical diagnosis or treatment.
---

# Classical Acupuncture

## Core Workflow

Use this skill for source-backed study of 《针灸大成》 and 《针灸甲乙经》.

1. Start with deterministic search before summarizing from memory:
   `python3 scripts/search_acupuncture.py <关键词> --context 90`
2. For ambiguous terms, search variants such as simplified/traditional forms, point names, channel names, symptoms, and classical synonyms.
3. Read `references/corpus-guide.md` when you need file layout, index fields, citation style, or safety scope.
4. Use `assets/index/chapters.json` to map a hit to book, chapter, and nearby chapter offsets.
5. Answer in Chinese by default when the user asks in Chinese. Cite book and chapter when possible.

## Resources

- `scripts/search_acupuncture.py`: keyword or regex search across the bundled corpus; supports `--book`, `--context`, `--limit`, and `--json`.
- `assets/corpus/zhenjiu-dacheng.txt`: UTF-8 source text for 《针灸大成》.
- `assets/corpus/zhenjiu-jiayijing.txt`: UTF-8 source text for 《针灸甲乙经》.
- `assets/index/books.json`: metadata and corpus file map.
- `assets/index/chapters.json`: chapter titles, catalog labels, offsets, and previews.
- `references/corpus-guide.md`: usage notes and citation guidance.

## Safety

Treat the corpus as classical literature and study material. Do not provide individualized diagnosis, prescriptions, dosage, needle depth, or treatment plans. For clinical or health concerns, keep the answer educational and suggest consulting a qualified clinician.
