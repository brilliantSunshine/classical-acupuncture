# Corpus Guide

This skill bundles UTF-8 text converted from two local source files:

- 针灸大成: 294 篇，273219 字符，资产 `assets/corpus/zhenjiu-dacheng.txt`
- 针灸甲乙经: 143 篇，147817 字符，资产 `assets/corpus/zhenjiu-jiayijing.txt`

## Index Files

- `assets/index/books.json`: book-level metadata, source paths, asset paths, counts.
- `assets/index/chapters.json`: chapter-level records with `book_id`, `toc`, `title`, character offsets, and short previews.

## Search Workflow

Use `scripts/search_acupuncture.py` for deterministic keyword lookup before summarizing, comparing, or citing passages. Prefer exact Chinese terms first, then broader variants.

Useful commands:

```bash
python3 scripts/search_acupuncture.py 合谷 --context 90
python3 scripts/search_acupuncture.py 足三里 --book zhenjiu-dacheng --context 120
python3 scripts/search_acupuncture.py "头痛|头疼" --regex --json
```

## Citation Style

When answering, cite the book title and chapter title when available. Search results include `toc` and `chapter_title`; use those for citation. Character offsets remain available for precise lookup. Keep quoted passages short and mark longer explanations as paraphrase.

## Scope And Safety

Use the corpus for classical text study, passage location, terminology comparison, acupoint/course study notes, and historical interpretation. Do not present outputs as individualized diagnosis, prescription, dosage, or medical treatment. For health-related questions, explain that the material is educational and encourage qualified clinical care.
