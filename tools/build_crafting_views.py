#!/usr/bin/env python3
"""Collapsible entries, collapsible (open) Part 1 index table, and by-status / by-rarity views
for Phill_Crafting_Projects.md. Idempotent. Usage: build_crafting_views.py [path]"""
import re
import sys
from collections import OrderedDict
from pathlib import Path

DEFAULT = "canons/ASCENDANT/reference/phill/Phill_Crafting_Projects.md"
path = Path(sys.argv[1] if len(sys.argv) > 1 else DEFAULT)
text = path.read_text(encoding="utf-8")

FOLD, TB = "<!--craft-fold-->", "<!--craft-tbl-->"
VB, VE = "<!--craft-views:begin-->", "<!--craft-views:end-->"
MIN_LINES = 3  # only fold entries with at least this many non-blank lines

text = re.sub(r"\n\n" + re.escape(VB) + r".*?" + re.escape(VE), "", text, flags=re.S)
text = re.sub(re.escape(FOLD) + r"<details><summary>.*?</summary>\n\n", "", text)
text = re.sub(r"\n</details><!--/craft-fold-->\n", "\n", text)
text = re.sub(re.escape(TB) + r"<details open><summary>.*?</summary>\n\n", "", text)
text = text.replace("\n</details><!--/craft-tbl-->", "")
lines = text.split("\n")

H = re.compile(r"^(#{1,6})\s+(.*?)\s*$")


def slug(h):
    s = re.sub(r"[^\w\- ]", "", h.lower().replace("[", "").replace("]", ""), flags=re.U)
    return s.strip().replace(" ", "-")


def plain(s):
    s = re.sub(r"\\([\[\]])", r"\1", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    return re.sub(r"[*`]", "", s).strip()


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# Locate the Part 1 index table.
hdr = next(k for k, l in enumerate(lines) if l.startswith("| Creation |"))
end = hdr
while end + 1 < len(lines) and lines[end + 1].startswith("|"):
    end += 1
rows = []
for l in lines[hdr + 2:end + 1]:
    cells = [c.strip() for c in re.split(r"(?<!\\)\|", l.strip().strip("|"))]
    if len(cells) >= 4:
        rows.append(cells)

# Heading anchors for linking rows to entries.
heads = {slug(m.group(2)): m.group(2) for l in lines if (m := H.match(l))}


def link_for(name):
    base = re.sub(r"\s*\(.*", "", plain(name)).strip()
    s = slug(base)
    if s in heads:
        return s
    cands = [a for a in heads if s and (a.startswith(s + "-") or a.startswith(s))]
    return cands[0] if len(cands) == 1 else None


STATUS = ["Done off-screen", "Done", "Active", "Promised", "Proposed", "Stalled"]
RARITY = ["Transcendent", "Divine", "Sacred", "Mythical", "Legendary", "Unique", "Epic", "Rare", "Uncommon", "Common"]


def status_of(c):
    c = plain(c)
    for s in STATUS:
        if c.lower().startswith(s.lower()):
            return s
    return "Other (prototype, built, existing, ...)"


def rarity_of(c):
    c = plain(c)
    for r in RARITY:
        if r.lower() in c.lower():
            return r
    return "Not established"


by_status, by_rarity = OrderedDict(), OrderedDict()
for s in STATUS + ["Other (prototype, built, existing, ...)"]:
    by_status[s] = []
for r in RARITY + ["Not established"]:
    by_rarity[r] = []
for cells in rows:
    item = (plain(cells[0]), link_for(cells[0]))
    by_status[status_of(cells[3])].append(item)
    by_rarity[rarity_of(cells[2])].append(item)


def group_view(title, groups):
    out = [f"<details><summary><b>{title}</b></summary>", ""]
    for key, items in groups.items():
        if not items:
            continue
        out += [f"<details><summary>{esc(key)} ({len(items)})</summary>", ""]
        for name, a in items:
            name = re.sub(r"([\[\]])", r"\\\1", name)
            out.append(f"- [{name}](#{a})" if a else f"- {name}")
        out += ["", "</details>", ""]
    out.append("</details>")
    return out


# Fold entry text (headings of level 4+), bottom-up.
folded = 0
idxs = [k for k, l in enumerate(lines) if (m := H.match(l)) and len(m.group(1)) >= 4]
for i in reversed(idxs):
    j = i + 1
    while j < len(lines) and not H.match(lines[j]):
        j += 1
    body = lines[i + 1:j]
    while body and not body[0].strip():
        body.pop(0)
    while body and not body[-1].strip():
        body.pop()
    if sum(1 for b in body if b.strip()) < MIN_LINES:
        continue
    first = plain(next(b for b in body if b.strip()))
    first = first if len(first) <= 90 else first[:87].rstrip() + "..."
    lines[i + 1:j] = ["", f"{FOLD}<details><summary>{esc(first)} (click to expand)</summary>", "", *body,
                      "</details><!--/craft-fold-->", ""]
    folded += 1

# Table wrapper + filtered views. Table is above every folded entry, so indexes hdr/end are still valid.
view = [VB, "", "**Filtered views** (click to open; markdown has no live filters, so the table above is also grouped here):", ""]
view += group_view("Filter by status", by_status) + [""] + group_view("Filter by rarity", by_rarity) + [VE]
lines[end + 1:end + 1] = ["</details><!--/craft-tbl-->", "", *view]
lines[hdr:hdr] = [f"{TB}<details open><summary><b>Quick index table</b> (click to collapse)</summary>", ""]
path.write_text("\n".join(lines), encoding="utf-8")
print(f"folded {folded} entries; {len(rows)} index rows; status: " +
      ", ".join(f"{k.split()[0]}={len(v)}" for k, v in by_status.items() if v))
