#!/usr/bin/env python3
"""Search the bundled classical acupuncture corpus.

Examples:
  python3 search_acupuncture.py 合谷
  python3 search_acupuncture.py 足三里 --book zhenjiu-dacheng --context 90
  python3 search_acupuncture.py 头痛 --json --limit 20
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
CORPUS = BASE / "assets" / "corpus"
INDEX = BASE / "assets" / "index"


def load_books() -> list[dict]:
    return json.loads((INDEX / "books.json").read_text(encoding="utf-8"))


def load_chapters() -> list[dict]:
    return json.loads((INDEX / "chapters.json").read_text(encoding="utf-8"))


def chapter_for(chapters: list[dict], book_id: str, offset: int) -> dict | None:
    for chapter in chapters:
        if chapter["book_id"] == book_id and chapter["start_char"] <= offset < chapter["end_char"]:
            return chapter
    return None


def search_text(text: str, query: str, context: int, regex: bool) -> list[dict]:
    flags = 0
    if regex:
        pattern = re.compile(query, flags)
        matches = pattern.finditer(text)
    else:
        pattern = re.compile(re.escape(query), flags)
        matches = pattern.finditer(text)
    results = []
    for m in matches:
        start = max(0, m.start() - context)
        end = min(len(text), m.end() + context)
        snippet = text[start:end].replace("\n", " ")
        results.append({
            "start": m.start(),
            "end": m.end(),
            "match": m.group(0),
            "snippet": snippet,
        })
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Search 针灸大成 and 针灸甲乙经 bundled with this skill.")
    parser.add_argument("query", help="Keyword or regular expression to search for")
    parser.add_argument("--book", choices=["zhenjiu-dacheng", "zhenjiu-jiayijing"], help="Limit search to one book")
    parser.add_argument("--context", type=int, default=70, help="Characters of context on each side")
    parser.add_argument("--limit", type=int, default=30, help="Maximum results to print")
    parser.add_argument("--regex", action="store_true", help="Treat query as a Python regular expression")
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of readable text")
    args = parser.parse_args()

    output = []
    chapters = load_chapters()
    for book in load_books():
        if args.book and book["book_id"] != args.book:
            continue
        text = (BASE / book["asset_path"]).read_text(encoding="utf-8")
        for hit in search_text(text, args.query, args.context, args.regex):
            chapter = chapter_for(chapters, book["book_id"], hit["start"])
            hit.update({
                "book_id": book["book_id"],
                "book_title": book["title"],
                "chapter_no": chapter["chapter_no"] if chapter else None,
                "toc": chapter["toc"] if chapter else "",
                "chapter_title": chapter["title"] if chapter else "",
            })
            output.append(hit)
            if len(output) >= args.limit:
                break
        if len(output) >= args.limit:
            break

    if args.json:
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        for i, hit in enumerate(output, 1):
            chapter = f" / {hit['toc']} / {hit['chapter_title']}" if hit.get("chapter_title") else ""
            print(f"[{i}] {hit['book_title']}{chapter} {hit['start']}-{hit['end']}")
            print(hit["snippet"])
            print()
        if not output:
            print("No matches.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
