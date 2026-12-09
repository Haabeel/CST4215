#!/usr/bin/env python3
"""
Search the full text of every slide in materials/*.pdf.

Type a word, a phrase, or a few loose keywords and get the slides that mention
them: file, slide number, slide title and a snippet with the match highlighted.

    python roadmap/slide_search.py                    # interactive prompt
    python roadmap/slide_search.py "vanishing gradient"   # one-shot
    python roadmap/slide_search.py gini entropy -n 5      # top 5 results

Results are grouped:
  1. the whole phrase appears on the slide
  2. every word appears (anywhere on the slide)
  3. some of the words appear (the "in bits" matches)
Matching ignores case and simple endings, so "regularisation" finds
"regularization" and "trees" finds "tree".

The first run reads all PDFs (a few seconds) and caches the text in
roadmap/.slide_index.json; later runs start instantly and refresh by themselves
if a PDF changes.
"""
import argparse
import json
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pathlib import Path

import pymupdf

from extract_topics import NAME_RE, sort_key
from slide_map import slide_titles

ROOT = Path(__file__).resolve().parent.parent
CACHE = Path(__file__).resolve().parent / ".slide_index.json"
STOP = {"the", "a", "an", "of", "and", "or", "in", "on", "to", "is", "are", "for", "with", "by", "vs", "what", "how", "why"}

if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
USE_COLOR = sys.stdout.isatty()
if USE_COLOR:
    os.system("")  # enables ANSI colours in the Windows console
HI, OFF, DIM = ("\033[1;33m", "\033[0m", "\033[2m") if USE_COLOR else ("", "", "")


# --------------------------------------------------------------------------- index
def norm(text):
    """Lowercase, unify spellings that differ only in s/z, and flatten odd characters."""
    t = text.lower().replace("’", "'")
    t = re.sub(r"is(at|ation|ed|e|ing)", lambda m: "iz" + m.group(1), t)  # regularisation -> regularization
    return t


def stem(word):
    for suf in ("ing", "ed", "es", "s"):
        if word.endswith(suf) and len(word) - len(suf) >= 3:
            return word[: -len(suf)]
    return word


def build_index(pdfs):
    deck_list = []
    for f in pdfs:
        doc = pymupdf.open(f)
        titles = dict(slide_titles(doc))
        slides = []
        for i, page in enumerate(doc, start=1):
            text = re.sub(r"\s+", " ", page.get_text()).strip()
            slides.append({"page": i, "title": titles.get(i, ""), "text": text})
        deck_list.append({"file": f.name, "mtime": f.stat().st_mtime, "slides": slides})
    return deck_list


def load_index(pdfs):
    old = {}
    if CACHE.exists():
        try:
            old = {d["file"]: d for d in json.loads(CACHE.read_text(encoding="utf-8"))}
        except (ValueError, OSError):
            old = {}
    fresh, rebuilt = [], False
    for f in pdfs:
        d = old.get(f.name)
        if d and d["mtime"] == f.stat().st_mtime:
            fresh.append(d)
        else:
            if not rebuilt:
                print("Indexing slides (first run only)...", file=sys.stderr)
            rebuilt = True
            fresh.extend(build_index([f]))
    if rebuilt or len(old) != len(fresh):
        CACHE.write_text(json.dumps(fresh), encoding="utf-8")
    return fresh


# ------------------------------------------------------------------------- search
def term_regex(word):
    return re.compile(r"\b" + re.escape(stem(word)) + r"\w*", re.IGNORECASE)


def search(decks, query, limit):
    q = norm(query).strip()
    words = [w for w in re.findall(r"[\w'+-]+", q) if w not in STOP] or re.findall(r"[\w'+-]+", q)
    if not words:
        return []
    phrase = re.compile(r"\b" + r"\W+".join(re.escape(stem(w)) if i == len(words) - 1 else re.escape(w) for i, w in enumerate(words)) + r"\w*", re.IGNORECASE) if len(words) > 1 else None
    term_res = [term_regex(w) for w in words]

    hits = []
    for deck in decks:
        for s in deck["slides"]:
            body, title = norm(s["text"]), norm(s["title"])
            found = [bool(r.search(body) or r.search(title)) for r in term_res]
            if not any(found):
                continue
            n = sum(found)
            in_phrase = bool(phrase and (phrase.search(body) or phrase.search(title)))
            if len(words) == 1:
                in_phrase = True
            tier = 1 if in_phrase else (2 if n == len(words) else 3)
            score = sum(3 for r in term_res if r.search(title)) + sum(min(len(r.findall(body)), 5) for r in term_res)
            hits.append({"tier": tier, "n": n, "score": score, "file": deck["file"], "slide": s})
    hits.sort(key=lambda h: (h["tier"], -h["n"], -h["score"], sort_key(Path(h["file"]))[:3], h["slide"]["page"]))
    return hits, term_res, phrase


def snippet(text, term_res, phrase, width=110):
    m = (phrase.search(norm(text)) if phrase else None) or next((m for m in (r.search(norm(text)) for r in term_res) if m), None)
    if not m:
        return text[: width * 2]
    # norm() can change length only via is->iz (same length), so indexes line up
    a, b = max(0, m.start() - width), min(len(text), m.end() + width)
    out = text[a:b]
    shifted = [re.compile(r.pattern, re.IGNORECASE) for r in term_res]
    for r in shifted:
        out = r.sub(lambda mm: f"{HI}{mm.group(0)}{OFF}", out)
    return ("..." if a else "") + out + ("..." if b < len(text) else "")


def show(decks, query, limit):
    res = search(decks, query, limit)
    if not res:
        print("  (no query words)")
        return
    hits, term_res, phrase = res
    if not hits:
        print("  No slides found. Try fewer or simpler words.")
        return
    labels = {1: "WHOLE PHRASE ON THE SLIDE", 2: "ALL WORDS ON THE SLIDE", 3: "SOME OF THE WORDS"}
    shown, last = 0, None
    for h in hits:
        if shown >= limit:
            break
        if h["tier"] != last:
            print(f"\n{HI}== {labels[h['tier']]} =={OFF}")
            last = h["tier"]
        s = h["slide"]
        title = s["title"] or "(no title)"
        print(f"  {HI}{Path(h['file']).stem} p.{s['page']}{OFF}  {title}")
        print(f"      {DIM}{OFF}{snippet(s['text'], term_res, phrase)}")
        shown += 1
    if len(hits) > shown:
        print(f"\n  ... {len(hits) - shown} more slides; use -n {len(hits)} to see all.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="*", help="words to look for (omit for an interactive prompt)")
    ap.add_argument("-n", "--limit", type=int, default=10, help="max slides to show (default 10)")
    ap.add_argument("--folder", default=str(ROOT / "materials"))
    args = ap.parse_args()

    pdfs = sorted((p for p in Path(args.folder).glob("*.pdf") if NAME_RE.match(p.name)), key=sort_key)
    if not pdfs:
        sys.exit(f"No W#L#.pdf files found in {args.folder}")
    decks = load_index(pdfs)

    if args.query:
        show(decks, " ".join(args.query), args.limit)
        return
    print(f"Loaded {sum(len(d['slides']) for d in decks)} slides from {len(decks)} lectures. "
          "Type a word or phrase, empty line or 'q' to quit.")
    while True:
        try:
            q = input("\nsearch> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if q.lower() in ("", "q", "quit", "exit"):
            break
        show(decks, q, args.limit)


if __name__ == "__main__":
    main()
