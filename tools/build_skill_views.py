#!/usr/bin/env python3
"""Add collapsible skill bodies and pre-filtered index views to a skills reference sheet.

Works in any Markdown viewer that renders <details> (GitHub, VS Code, Obsidian, ...).
Idempotent: strips what it previously generated, then regenerates from the Quick index table.

Usage: build_skill_views.py [path]   (default: canons/ASCENDANT/skill_sheets/Phill_Skills_Reference.md)
"""
import re
import sys
from collections import OrderedDict
from pathlib import Path

DEFAULT = "canons/ASCENDANT/skill_sheets/Phill_Skills_Reference.md"
path = Path(sys.argv[1] if len(sys.argv) > 1 else DEFAULT)
text = path.read_text(encoding="utf-8")

FOLD = "<!--skill-fold-->"
VIEWS_BEGIN, VIEWS_END = "<!--skill-views:begin-->", "<!--skill-views:end-->"

# 1. Strip previously generated content.
text = re.sub(r"\n\n" + re.escape(VIEWS_BEGIN) + r".*?" + re.escape(VIEWS_END), "", text, flags=re.S)
text = re.sub(re.escape(FOLD) + r"<details><summary>.*?</summary>\n\n", "", text)
text = re.sub(r"\n</details><!--/skill-fold-->\n", "\n", text)

text = re.sub(r"<!--idx-fold--><details open><summary>.*?</summary>\n\n", "", text)
text = text.replace("\n</details><!--/idx-fold-->", "")
lines = text.split("\n")


def slug(h):
    s = re.sub(r"[^\w\- ]", "", h.lower().replace("[", "").replace("]", ""), flags=re.U)
    return s.strip().replace(" ", "-")


# 2. Read the Quick index table: | [\[Name\]](#anchor) | Rarity | Track |
rows = OrderedDict()
idx_start = idx_end = None
for i, ln in enumerate(lines):
    m = re.match(r"\|\s*\[\\\[(.+?)\\\]\]\(#([^)]+)\)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$", ln)
    if m:
        idx_start = i if idx_start is None else idx_start
        idx_end = i
        rows[m.group(2)] = (m.group(1), m.group(3), m.group(4))
if not rows:
    sys.exit("no Quick index rows found")


def top_rarity(r):
    return re.sub(r"\s*\(.*", "", r).strip()


def top_track(t):
    t = re.sub(r"\s*\(.*", "", t).strip()
    return t


RARITY_ORDER = ["Transcendent", "Divine", "Sacred", "Mythical", "Legendary", "Unique", "Authority"]


def sort_key(v, order):
    return order.index(v) if v in order else len(order)


# 3. Wrap each indexed section body in <details>.
heading_re = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
out = []
i = 0
folded = 0
while i < len(lines):
    ln = lines[i]
    out.append(ln)
    m = heading_re.match(ln)
    if m and len(m.group(1)) in (2, 3) and slug(m.group(2)) in rows:
        name, rarity, track = rows[slug(m.group(2))]
        level = len(m.group(1))
        j = i + 1
        while j < len(lines):
            h = heading_re.match(lines[j])
            if (h and len(h.group(1)) <= level) or lines[j].startswith("[↑ Back to index]") or lines[j].strip() == "---":
                break
            j += 1
        body = lines[i + 1:j]
        while body and not body[0].strip():
            body.pop(0)
        trailing = []
        while body and not body[-1].strip():
            trailing.append(body.pop())
        if body:
            out.append("")
            out.append(f"{FOLD}<details><summary>{rarity} · {track} (click to expand)</summary>")
            out.append("")
            out.extend(body)
            out.append("</details><!--/skill-fold-->")
            out.append("")
            folded += 1
        else:
            out.extend(trailing)
        i = j
        continue
    i += 1
text = "\n".join(out)
lines = text.split("\n")

# 4. Pre-filtered views, inserted right after the index table.
def view(title, groups):
    parts = [f"<details><summary><b>{title}</b></summary>", ""]
    for key, items in groups.items():
        parts.append(f"<details><summary>{key} ({len(items)})</summary>")
        parts.append("")
        for anchor, name in items:
            parts.append(f"- [\\[{name}\\]](#{anchor})")
        parts.append("")
        parts.append("</details>")
        parts.append("")
    parts.append("</details>")
    return parts


by_rarity, by_track = {}, {}
for anchor, (name, rarity, track) in rows.items():
    by_rarity.setdefault(top_rarity(rarity), []).append((anchor, name))
    by_track.setdefault(top_track(track), []).append((anchor, name))
by_rarity = OrderedDict(sorted(by_rarity.items(), key=lambda kv: sort_key(kv[0], RARITY_ORDER)))
by_track = OrderedDict(sorted(by_track.items(), key=lambda kv: (-len(kv[1]), kv[0])))

block = [VIEWS_BEGIN, "", "**Filtered views** (click to open; markdown has no live filters, so the table above is also grouped here):", ""]
block += view("Filter by rarity", by_rarity)
block += view("Filter by track", by_track)
block += [VIEWS_END]

def anchor_of(l):
    m = re.match(r"\|\s*\[\\\[.+?\\\]\]\(#([^)]+)\)", l)
    return m.group(1) if m else None


last = max(k for k, l in enumerate(lines) if anchor_of(l) in rows)
first = min(k for k, l in enumerate(lines) if anchor_of(l) in rows)
header = first - 2  # table header + separator rows precede the first entry
assert lines[header].startswith("|") and lines[header + 1].startswith("|---")
lines[last + 1:last + 1] = ["</details><!--/idx-fold-->", ""] + block
lines[header:header] = ["<!--idx-fold--><details open><summary><b>Quick index table</b> (click to collapse)</summary>", ""]
path.write_text("\n".join(lines), encoding="utf-8")
print(f"folded {folded} sections; {len(rows)} index rows; {len(by_rarity)} rarities, {len(by_track)} tracks")
