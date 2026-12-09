#!/usr/bin/env python3
"""
Extract the slide headings (not the body text) from every lecture PDF and write
them to a single markdown file you can paste into an AI to get a study roadmap.

Usage (run from the folder with the PDFs):
    pip install pymupdf
    python extract_topics.py                 # -> topics.md
    python extract_topics.py -o out.md       # custom output file
    python extract_topics.py --keep-exercises  # keep Exercise/Quiz/Kahoot slides
    python extract_topics.py --keep-boilerplate # keep "The memo", "Where we are", ...

How it finds headings (two strategies, chosen per file):
  1. PDF bookmarks. Decks exported from PowerPoint (W8L16 onward) carry one
     bookmark per slide, "Slide N: <title>" - the cleanest source, so use it.
  2. Font-size geometry. Decks without bookmarks (W1-W8) put the title at the
     top of the slide in the largest font. Take the largest text in the top
     quarter of the page and join wrapped lines of the same size.
"""
import argparse
import re
import sys
from pathlib import Path

import pymupdf

# File name pattern: W<week>L<lecture><optional letter>.pdf  e.g. W2L4c.pdf
NAME_RE = re.compile(r"^W(\d+)L(\d+)([a-z]?)\.pdf$", re.IGNORECASE)

# Slides that carry no topic information.
BOILERPLATE = re.compile(
    r"^(the memo|the plan|plan|where we are|highlights?|learning outcomes?|"
    r"agenda|outline|summary|recap|references?|thank you|questions\??|"
    r"today.s (plan|toolkit)|module essentials)$",
    re.IGNORECASE,
)
# Practice slides (usually not new topics).
PRACTICE = re.compile(r"^(exercise|quiz|pop-quiz|kahoot|droplet|problem based learning)\b", re.IGNORECASE)

TOP_ZONE = 0.25      # title must sit in the top 25% of the slide
SAME_SIZE_TOL = 0.6  # pt tolerance for "same font size"


def clean(text: str) -> str:
    text = text.replace("’", "'").replace("‘", "'")
    text = re.sub(r"[•●�]", " ", text)  # bullets / replacement chars
    text = re.sub(r"\s+", " ", text).strip(" -:–—")
    return text


def page_title(doc, i):
    """Geometry title for page i. Title slides (page 0) get a taller zone because
    their big title can wrap over 3 lines."""
    text, size = geometry_title(doc[i], 0.55 if i == 0 else TOP_ZONE)
    text = re.sub(r"^P\(.*?\)\s*=\s*[\d.]+%\s*", "", text)  # stray formula from a diagram
    return text, size


def bookmark_titles(doc):
    """Titles from 'Slide N: Title' bookmarks. Untitled 'Slide N' bookmarks fall back
    to the slide's own large top text (only if it is title-sized, to avoid body text)."""
    titles = []
    for _lvl, title, _page in doc.get_toc():
        m = re.match(r"^Slide\s+(\d+)\s*(?::\s*(.*))?$", title.strip(), re.IGNORECASE)
        if not m:
            continue
        if m.group(2) and m.group(2).strip():
            titles.append(clean(m.group(2)))
        else:
            i = int(m.group(1)) - 1
            if 0 <= i < doc.page_count:
                text, size = page_title(doc, i)
                if size >= 24:
                    titles.append(text)
    return titles


def geometry_title(page, zone=TOP_ZONE):
    """Largest text in the top zone of the slide, wrapped lines joined -> (text, font size)."""
    limit = page.rect.height * zone
    lines = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            text = "".join(s["text"] for s in line["spans"]).strip()
            if not text or line["bbox"][1] > limit:
                continue
            size = max(s["size"] for s in line["spans"])
            lines.append((size, line["bbox"][1], line["bbox"][0], text))
    if not lines:
        return "", 0
    top = max(l[0] for l in lines)
    cand = sorted((l for l in lines if abs(l[0] - top) <= SAME_SIZE_TOL), key=lambda l: (l[1], l[2]))
    # Merge fragments on the same row, then keep the first block of consecutive rows.
    rows = []
    for size, y, x, text in cand:
        if rows and abs(y - rows[-1]["y"]) < 3:
            rows[-1]["text"] += " " + text
        else:
            rows.append({"y": y, "size": size, "text": text})
    group = [rows[0]]
    for r in rows[1:]:
        if r["y"] - group[-1]["y"] <= group[-1]["size"] * 2.0:
            group.append(r)
        else:
            break
    return clean(" ".join(r["text"] for r in group)), top


def headings_for(path, keep_boiler, keep_practice):
    doc = pymupdf.open(path)
    raw = bookmark_titles(doc)
    method = "bookmarks"
    if not raw:
        method = "font-size"
        raw = [page_title(doc, i)[0] for i in range(doc.page_count)]
    out, seen = [], set()
    for t in raw:
        if not t or len(t) < 3:
            continue
        if not keep_boiler and BOILERPLATE.match(t):
            continue
        if not keep_practice and PRACTICE.match(t):
            continue
        if not re.search(r"[A-Za-z]{4}", t) or t.endswith(">"):  # chart labels, formulas, "x y"
            continue
        if t.lower() in seen:  # repeated divider / continuation slide
            continue
        seen.add(t.lower())
        out.append(t)
    return doc.page_count, method, out


def sort_key(path):
    m = NAME_RE.match(path.name)
    return (int(m.group(1)), int(m.group(2)), m.group(3).lower())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", nargs="?", default=".", help="folder containing the PDFs (default: .)")
    ap.add_argument("-o", "--output", default="topics.md")
    ap.add_argument("--keep-exercises", action="store_true", help="keep Exercise/Quiz/Kahoot slides")
    ap.add_argument("--keep-boilerplate", action="store_true", help="keep 'The memo', 'Where we are', ...")
    args = ap.parse_args()

    folder = Path(args.folder)
    files = sorted((p for p in folder.glob("*.pdf") if NAME_RE.match(p.name)), key=sort_key)
    if not files:
        sys.exit(f"No W#L#.pdf files found in {folder.resolve()}")

    lines = [
        "# Course topics extracted from lecture slides",
        "",
        "Each section is one lecture deck (W = week, L = lecture, letter = part). "
        "Bullets are the slide headings in order, so they show how each lecture builds. "
        "Use them to produce a study roadmap for a hackathon + a 20-minute MCQ/descriptive quiz.",
        "",
    ]
    current_week = None
    for f in files:
        week, lec, part = sort_key(f)
        if week != current_week:
            lines += [f"## Week {week}", ""]
            current_week = week
        try:
            pages, method, heads = headings_for(f, args.keep_boilerplate, args.keep_exercises)
        except Exception as e:  # corrupt / encrypted PDF - keep going
            print(f"!! {f.name}: {e}", file=sys.stderr)
            lines += [f"### {f.stem} (could not read: {e})", ""]
            continue
        print(f"{f.name:12} {pages:3} pages -> {len(heads):3} headings ({method})")
        lines.append(f"### {f.stem} - {heads[0] if heads else '?'}  ({pages} slides)")
        lines += [f"- {h}" for h in heads[1:]] if heads else ["- (no headings found)"]
        lines.append("")

    Path(args.output).write_text("\n".join(lines), encoding="utf-8")
    print(f"\nWrote {args.output}")


if __name__ == "__main__":
    main()
