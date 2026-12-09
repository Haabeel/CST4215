#!/usr/bin/env python3
"""
Build a lookup map: which topic is on which slide of which lecture PDF.

Reuses the heading detection from extract_topics.py (bookmarks when the deck has
them, otherwise the largest text at the top of each slide) but keeps the slide
number for every heading, and keeps Exercise/Quiz slides so they can be found too.

Usage (from the repo root):
    python roadmap/slide_map.py                      # materials/*.pdf -> roadmap/slide_map.md
    python roadmap/slide_map.py materials -o roadmap/slide_map.md

Slide numbers are PDF page numbers, i.e. what your PDF viewer shows.
"""
import argparse
import re
import sys
from pathlib import Path

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_topics import BOILERPLATE, NAME_RE, clean, page_title, sort_key  # noqa: E402


def slide_titles(doc):
    """[(page_number, title)] for every slide that has a usable title."""
    out = []
    toc = doc.get_toc()
    marks = [re.match(r"^Slide\s+(\d+)\s*(?::\s*(.*))?$", t.strip(), re.I) for _l, t, _p in toc]
    marks = [m for m in marks if m]
    if marks:
        for m in marks:
            n = int(m.group(1))
            title = clean(m.group(2)) if m.group(2) and m.group(2).strip() else ""
            if not title and 1 <= n <= doc.page_count:
                text, size = page_title(doc, n - 1)
                title = text if size >= 24 else ""
            out.append((n, title))
    else:
        out = [(i + 1, page_title(doc, i)[0]) for i in range(doc.page_count)]
    return out


def usable(t):
    return (
        len(t) >= 3
        and re.search(r"[A-Za-z]{4}", t)          # drops chart labels, "x y", "f(x)"
        and not t.endswith(">")
        and not BOILERPLATE.match(t)
    )


def headings_with_pages(path):
    doc = pymupdf.open(path)
    merged = {}  # lowercase title -> [display title, [pages]]
    for page, title in slide_titles(doc):
        if not usable(title):
            continue
        entry = merged.setdefault(title.lower(), [title, []])
        entry[1].append(page)
    return doc.page_count, list(merged.values())


def fmt_pages(pages):
    return "p." + ", ".join(str(p) for p in pages)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", nargs="?", default="materials")
    ap.add_argument("-o", "--output", default="roadmap/slide_map.md")
    args = ap.parse_args()

    files = sorted((p for p in Path(args.folder).glob("*.pdf") if NAME_RE.match(p.name)), key=sort_key)
    if not files:
        sys.exit(f"No W#L#.pdf files found in {Path(args.folder).resolve()}")

    decks = []
    for f in files:
        try:
            pages, heads = headings_with_pages(f)
        except Exception as e:
            print(f"!! {f.name}: {e}", file=sys.stderr)
            continue
        decks.append((f, pages, heads))
        print(f"{f.name:12} {pages:3} slides -> {len(heads):3} headings")

    L = [
        "# Slide map: which topic is in which lecture, on which slide",
        "",
        "Open-book lookup sheet. Press **Ctrl+F**, type a keyword (e.g. `gini`, `dropout`, `bellman`), "
        "then open the named PDF at the slide number given. `W6L12 p.34` = file `W6L12.pdf`, page 34.",
        "",
        "Headings come from slide titles, so a term used only in the body text of a slide may not appear. "
        "If a search finds nothing, try a broader word or the lecture overview below.",
        "",
        "## Lecture overview",
        "",
        "| File | Lecture | Slides |",
        "|---|---|---|",
    ]
    for f, pages, heads in decks:
        first = heads[0][0] if heads else "?"
        L.append(f"| {f.stem} | {first} | {pages} |")
    L.append("")
    L.append("## Every heading, by lecture")
    L.append("")
    week = None
    for f, pages, heads in decks:
        w = sort_key(f)[0]
        if w != week:
            L += [f"### Week {w}", ""]
            week = w
        L.append(f"#### {f.stem} - {heads[0][0] if heads else '?'}  ({pages} slides)")
        L.append("")
        L += [f"- {fmt_pages(p)} - {t}" for t, p in heads]
        L.append("")

    Path(args.output).write_text("\n".join(L), encoding="utf-8")
    print(f"\nWrote {args.output}")


if __name__ == "__main__":
    main()
