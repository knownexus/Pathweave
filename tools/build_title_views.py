#!/usr/bin/env python3
"""Collapsible title bodies, collapsible (open) 'All titles at a glance' table, and by-tier views.

Same idea as build_skill_views.py, for Phill_Titles_Reference.md. Idempotent.
Usage: build_title_views.py [path]
"""
import re
import sys
from collections import OrderedDict
from pathlib import Path

DEFAULT = "canons/ASCENDANT/skill_sheets/Phill_Titles_Reference.md"
path = Path(sys.argv[1] if len(sys.argv) > 1 else DEFAULT)
text = path.read_text(encoding="utf-8")

FOLD = "<!--title-fold-->"
VB, VE = "<!--title-views:begin-->", "<!--title-views:end-->"
TB = "<!--tbl-fold-->"

# Strip previous output.
text = re.sub(r"\n\n" + re.escape(VB) + r".*?" + re.escape(VE), "", text, flags=re.S)
text = re.sub(re.escape(FOLD) + r"<details><summary>.*?</summary>\n\n", "", text)
text = re.sub(r"\n</details><!--/title-fold-->\n", "\n", text)
text = re.sub(re.escape(TB) + r"<details open><summary>.*?</summary>\n\n", "", text)
text = text.replace("\n</details><!--/tbl-fold-->", "")
lines = text.split("\n")

H = re.compile(r"^(#{2,3})\s+(.*?)\s*$")


def slug(h):
    s = re.sub(r"[^\w\- ]", "", h.lower().replace("[", "").replace("]", ""), flags=re.U)
    return s.strip().replace(" ", "-")


# Find title headings (### under ## sections) and their containing section.
titles = []  # (line index, name, anchor, section)
section = None
for i, ln in enumerate(lines):
    m = H.match(ln)
    if not m:
        continue
    if len(m.group(1)) == 2:
        section = re.sub(r"\s*\(.*", "", m.group(2))
    else:
        titles.append((i, m.group(2), slug(m.group(2)), section))

# Fold bodies (process bottom-up so indexes stay valid).
folded = 0
for i, name, anchor, sec in reversed(titles):
    j = i + 1
    while j < len(lines) and not H.match(lines[j]) and lines[j].strip() != "---":
        j += 1
    body = lines[i + 1:j]
    while body and not body[0].strip():
        body.pop(0)
    while body and not body[-1].strip():
        body.pop()
    if not body:
        continue
    sub = re.fullmatch(r"\*([^*].*?)\*", body[0].strip())
    label = (sub.group(1) if sub else "details") + " (click to expand)"
    lines[i + 1:j] = ["", f"{FOLD}<details><summary>{label}</summary>", "", *body, "</details><!--/title-fold-->", ""]
    folded += 1

# Wrap the 'All titles at a glance' table (open) and add by-tier views after it.
hdr = next(k for k, l in enumerate(lines) if l.startswith("| Title | Effect | Earned"))
end = hdr
while end + 1 < len(lines) and lines[end + 1].startswith("|"):
    end += 1

groups = OrderedDict()
for _, name, anchor, sec in titles:
    groups.setdefault(sec, []).append((anchor, name))
view = [VB, "", "**Filtered view** (click to open; markdown has no live filters, so titles are also grouped here):", "",
        "<details><summary><b>Filter by tier</b></summary>", ""]
for sec, items in groups.items():
    view += [f"<details><summary>{sec} ({len(items)})</summary>", ""]
    view += [f"- [\\[{name.strip(chr(91)+chr(93))}\\]](#{a})" for a, name in items]
    view += ["", "</details>", ""]
view += ["</details>", VE]

lines[end + 1:end + 1] = ["</details><!--/tbl-fold-->", "", *view]
lines[hdr:hdr] = [f"{TB}<details open><summary><b>All titles table</b> (click to collapse)</summary>", ""]
path.write_text("\n".join(lines), encoding="utf-8")
print(f"folded {folded} titles; tiers: " + ", ".join(f"{k}={len(v)}" for k, v in groups.items()))
