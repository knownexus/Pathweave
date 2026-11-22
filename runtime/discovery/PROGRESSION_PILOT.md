# Reviewed temporal dataset — Phill progression pilot

Source review pinned to 43891efbd878c587e43acc92c405956541cf3ae4. Private discovery annotations, not new canon.
Build the development branch revision containing these files; annotations are
read from the indexed revision. These world-state values do not grant knowledge.

Seven milestones, six strict story-order edges and eight intervals. Class,
Profession and Race predicates carry identity and grade, not continuous level
values. Level 499 alignment is eligibility only. No A-grade title granted early.

- B-class CP024: authoritative timeline; exact evolution screen missing
  (GAP-ASC-20261019-002; historical stat sheet). No invented notification.
- B-profession and B-race: TX-ASC-20261102-011, supported by 1–2 Nov stat
  reconciliation. The early Race Evolution Complete was explicitly corrected;
  use the actual completed void evolution. The subsequent Bloodline correction
  is not represented in this pilot.
- B-class precedes B-profession: CP024 timeline and TX-ASC-20261102-011
  establish prior Class 350 with B-profession pending.
- Profession precedes racial transition: same source reconciles Race after
  profession threshold. B-race precedes aligned peak: TX-ASC-20261121-018
  explicitly distinguishes the earlier B evolution and aligned ceiling.
- A-class follows eligibility. TX-ASC-20261121-021 says Class complete,
  Profession pending. TX-ASC-20261121-022 says Profession complete, Race
  selection pending. TX-ASC-20261121-023 confirms completed Eidolon evolution.
  Stat sheet confirms identities/grades. Elf is manifestation, not true race.

Source/session dates are not universal in-world clocks. Open intervals are
reviewed through the pinned source revision only; recheck them after new
canon. Unmodelled C-grade history, ROOT progression and disclosures remain
unresolved. Preserve stable IDs or explicitly revise them.

Example: fact-at --db .git/pathweave-discovery.sqlite --subject PHILL
--predicate race --event EVT-PHILL-A-PROFESSION returns Human (B).
At EVT-PHILL-A-RACE it returns Eidolon (A). Use the discovery CLI with
PYTHONPATH=runtime.
