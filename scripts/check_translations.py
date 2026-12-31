#!/usr/bin/env python3
"""Check translated pages (page.<locale>.md) against their English source (page.md).

    python scripts/check_translations.py [locale ...]     report differences
    python scripts/check_translations.py --fix-anchors    also copy the English heading IDs

Compares everything that must not change in translation: headings, code blocks
(ignoring trailing # comments), inline code, links, tables, admonitions and tabs.
An English edit that touches any of those shows up here as a translation to update;
an edit to plain wording doesn't, so check the git log as well.

A translation may add sections of its own between <!-- translation-only --> and
<!-- /translation-only -->.
"""
import re
import sys
from collections import Counter
from pathlib import Path

import markdown

DOCS = Path(__file__).resolve().parent.parent / "docs"
LOCALES = ("fr", "de", "es")
EXTENSIONS = ["admonition", "pymdownx.details", "pymdownx.superfences", "pymdownx.tabbed", "attr_list", "tables", "toc"]
HEADING = re.compile(r"^(#{1,6}) (.*?)(?:\s*\{ ?#([\w-]+) ?\})?$")
EXTRA = re.compile(r"<!-- translation-only -->.*?<!-- /translation-only -->\n*", re.S)


def heading_ids(text):
    """IDs MkDocs generates for the page's headings, in order."""
    md = markdown.Markdown(extensions=EXTENSIONS)
    md.convert(text)
    ids = []

    def walk(tokens):
        for t in tokens:
            ids.append(t["id"])
            walk(t["children"])

    walk(md.toc_tokens)
    return ids


def structure(text):
    s = {"headings": [], "heading_ids": [], "code": [], "blocks": [], "tables": [], "links": Counter(), "inline": Counter()}
    fence = None
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            fence = None if fence else stripped
            s["code"].append(stripped)
            continue
        if fence:
            s["code"].append(re.sub(r"(^|\s+)#(\s.*|$)", "", line).rstrip())
            continue
        if m := HEADING.match(line):
            s["headings"].append(m[1])
            s["heading_ids"].append(m[3])
            line = m[2]
        if m := re.match(r'(!!!|\?\?\?\+?|===) ("[^"]*"|\w+)', stripped):
            s["blocks"].append(m[0])
        if stripped.startswith("|"):
            s["tables"].append(len(re.findall(r"(?<!\\)\|", stripped)))
        s["inline"].update(re.findall(r"`([^`]+)`", line))
        s["links"].update(re.findall(r"\]\(([^)]+)\)", line))
    return s


def compare(en, tr):
    problems = []
    for key in ("headings", "blocks", "tables"):
        if en[key] != tr[key]:
            problems.append(f"{key} differ: {len(en[key])} in English, {len(tr[key])} here")
    if en["code"] != tr["code"]:
        pair = next(((a, b) for a, b in zip(en["code"], tr["code"]) if a != b), ("(different length)", ""))
        problems.append(f"code differs: {pair[0]!r} -> {pair[1]!r}")
    for key in ("links", "inline"):
        if missing := en[key] - tr[key]:
            problems.append(f"{key} missing: {dict(missing)}")
        if added := tr[key] - en[key]:
            problems.append(f"{key} added: {dict(added)}")
    return problems


def fix_anchors(text, ids):
    out, i, fence = [], 0, False
    for line in EXTRA.sub(lambda m: m[0].replace("#", "\0"), text).splitlines():
        if line.strip().startswith("```"):
            fence = not fence
        elif not fence and (m := HEADING.match(line)):
            line = f"{m[1]} {m[2]} {{ #{ids[i]} }}"
            i += 1
        out.append(line)
    return "\n".join(out).replace("\0", "#") + "\n"


def main():
    args = sys.argv[1:]
    fix = "--fix-anchors" in args
    locales = [a for a in args if a != "--fix-anchors"] or LOCALES
    failed = False
    for locale in locales:
        # Every English page next to a translated one is expected to have a translation.
        folders = {p.parent for p in DOCS.rglob(f"*.{locale}.md")}
        for source in sorted(p for d in folders for p in d.glob("*.md") if len(p.suffixes) == 1):
            path = source.with_suffix(f".{locale}.md")
            if not path.exists():
                failed = True
                print(f"{path.relative_to(DOCS)}: missing")
                continue
            english, text = source.read_text(), path.read_text()
            ids = heading_ids(english)
            problems = compare(structure(english), structure(EXTRA.sub("", text)))
            if fix and not any(p.startswith("headings") for p in problems):
                text = fix_anchors(text, ids)
                path.write_text(text)
            if structure(EXTRA.sub("", text))["heading_ids"] != ids:
                problems.append("heading IDs differ from English (run with --fix-anchors)")
            for problem in problems:
                failed = True
                print(f"{path.relative_to(DOCS)}: {problem}")
    print("Problems found." if failed else "Translations match the English structure.")
    return failed


if __name__ == "__main__":
    sys.exit(main())
