#!/usr/bin/env python3
"""Add "Previous / Next" navigation to every wiki page.

The reading order is taken from wiki/_Sidebar.md: sections are the bold
lines, pages are the list items below them. The last page of a section
links to the first page of the next one, so the whole wiki reads as a flow.

Run from the repository root after adding, removing or reordering pages
in _Sidebar.md:

    python3 scripts/update_nav.py

The script is idempotent: it replaces the block between the
<!-- nav:start --> and <!-- nav:end --> markers.
"""
import re
from pathlib import Path

WIKI = Path(__file__).resolve().parent.parent / "wiki"
START, END = "<!-- nav:start -->", "<!-- nav:end -->"


def read_order():
    """Return [(section, title, page), ...] in sidebar order."""
    order, section = [], None
    for line in (WIKI / "_Sidebar.md").read_text().splitlines():
        heading = re.fullmatch(r"\*\*([^\[\]*]+)\*\*", line.strip())
        if heading:
            section = heading.group(1)
            continue
        item = re.match(r"\s*-\s*\[([^\]]+)\]\(([^)#]+)\)", line)
        if item and section:
            order.append((section, item.group(1), item.group(2)))
    return order


def nav_block(i, order):
    section, _, _ = order[i]
    in_section = [p for p in order if p[0] == section]
    pos = in_section.index(order[i]) + 1
    parts = []
    if i > 0:
        s, title, page = order[i - 1]
        label = "Previous" if s == section else f"Previous section ({s})"
        parts.append(f"⬅️ **{label}:** [{title}]({page})")
    if i < len(order) - 1:
        s, title, page = order[i + 1]
        label = "Next" if s == section else f"Next section ({s})"
        parts.append(f"**{label}:** [{title}]({page}) ➡️")
    return "\n".join([
        START,
        "",
        f"<sub>📍 {section} · page {pos} of {len(in_section)}</sub>",
        "",
        " &nbsp;·&nbsp; ".join(parts),
        "",
        END,
    ])


def insert(text, block):
    if START in text:
        return re.sub(re.escape(START) + r".*?" + re.escape(END), block, text, flags=re.S)
    # Put the navigation just above the trailing "---\n**Sources:**" block, if any.
    m = re.search(r"\n---\n\*\*Sources:\*\*.*\Z", text, flags=re.S)
    if m:
        return text[: m.start()].rstrip() + "\n\n" + block + "\n" + text[m.start():]
    return text.rstrip() + "\n\n" + block + "\n"


def main():
    order = read_order()
    for i, (_, _, page) in enumerate(order):
        path = WIKI / f"{page}.md"
        if not path.exists():
            print(f"skip: {path.name} not found")
            continue
        new = insert(path.read_text(), nav_block(i, order))
        path.write_text(new)
    print(f"navigation updated on {len(order)} pages")


if __name__ == "__main__":
    main()
