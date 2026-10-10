# Mira — Canon source ingest map (2026-10-10)

**Source supplied by Phill:** `Mira_Transcript_Repository_Ingest.md`

**Role:** archival/source evidence for the common pre-fork history of MAIN and ALT. This file does **not** outrank current state, PENDING ledger changes, domain-authoritative canon, or explicit retcons/corrections.

## What the supplied source is

The supplied document describes itself as a **lossless-content normalization** of the `Mira — Canon` conversation rather than a byte-for-byte browser export. Message order is preserved; dialogue is normalized to speaker-tag form; character actions are separated; narration/system/interface/source-export material is separated from dialogue. Where old assistant prose contained quoted dialogue without an explicit speaker label, attribution was normalized conservatively from surrounding attribution rather than invented.

Its own metadata states:

- 1,794 source messages: 900 user / 894 ChatGPT.
- ~897 exchanges.
- Strictly ascending conversation order.
- 31 messages recovered from an earlier export because they were missing from the latest capture.
- 11 of those recovered messages have inferred positions and are marked `⟡`.
- Six assistant turns were image-only, so the normalized text correctly records `[image reply — no text]` rather than inventing image contents.

## Container-heading count is not a five-message loss

The normalized Markdown body has 1,789 `## Message NNNN` container headings (896 Phill + 893 Narrator/Cast). Four containers — Messages 0950, 0957, 0974 and 0981 — preserve the 11 position-inferred source messages inline using `**You:** ⟡` / `**ChatGPT:** ⟡` markers. Those 11 source messages occupy four normalized containers, a net difference of five headings. Therefore:

`1,789 normalized containers + 5 net embedded source-message units = 1,794 source messages`

Do not “repair” this as a missing-five-message defect.

## Coverage

The supplied transcript starts at the beginning of the roleplay:

- Message 0001: Phill supplies the two original continuity bibles and instructs the assistant to begin as Mira.
- Message 0002: Mira's first in-character scene begins.

The last ordinary roleplay material reaches the House of the Architect / Project Nibble Bones work, ending with the material-resonance test for Jake's future bow and the line `Phill: “It's great.”` immediately before Phill asks for a complete history export.

Messages 1786–1789 are OOC/export discussion. Message 1789 explicitly acknowledges that the generated `story so far` export was not a complete word-for-word transcript and should not have been described as one.

The supplied source contains **no `Aeon Clok` / `Derek-I` material** and does not reach the later `Flirt eve` → `FE2` boundary. It therefore **does not close the known Part 2→Part 3 gap**. That gap must remain explicit until actual later-source evidence is supplied.

## Canon / audit consequences

1. **Earlier source availability is restored.** The previous historical-source index statement that the accessible repository had no original early conversation source is obsolete for `Mira — Canon`. We now have normalized source evidence beginning at Message 0001.
2. **The source-level Class Level contradiction is confirmed, not resolved.** Message 0184 shows the Blightroot kill notification `Class Level Increased: 295 → 298`, while Message 0999 later shows `[Relentless Hunter of Desolation] Level 295 → 296`. A later source notification also continues 296→297. This proves the discrepancy exists in the conversation itself; it is not merely a segment-extraction typo. Existing current mechanical authority still governs the present value.
3. **The “new house” visual question remains unresolved textually.** Messages 1402–1404 are `Draw the new house with Blue` → image-only assistant reply → Phill declaring that image the canon design. No textual description is recovered here, so the text archive still cannot reconstruct the visual design without the original image.
4. **Citation artifacts are source-level.** The normalized source contains the same inline citation-style artifacts noted by the archive (for example `Royal Road+1` and later rarity-source fragments). They are not introduced by the chapter rewrite.
5. **Mira's species/appearance evidence is strengthened.** The opening scene already describes a pointed ear, consistent with the existing ruling that Mira is a wood elf and later fox morphology is transformation, not species.
6. **Existing later retcons remain authoritative.** This source contains historical versions of facts that may later have been corrected. Do not overwrite current canon merely because an earlier line appears here.

## Transcript routing

Because ALT forked from MAIN after this material, this recovered source belongs to the shared pre-fork ancestry. Store/index it once under MAIN's historical source chain; ALT's transcript index should point to that common-ancestry source rather than duplicating it.

## Full supplied source

The complete normalized source is now stored in five verified chronological parts in `Mira_canon_recovered/` beside this map. Read `Mira_canon_recovered/README_UPLOAD_ORDER.md` and Parts 01–05 for source content; this map remains provenance and analysis.

## Verified repository payload — 2026-10-10

The complete supplied normalization is stored in five chronological, message-boundary parts under `canons/MAIN/transcript_archive/source_exports/Mira_canon_recovered/`. Read `canons/MAIN/transcript_archive/source_exports/Mira_canon_recovered/README_UPLOAD_ORDER.md` first, then Parts 01–05. Coverage is 0001–0862, 0863–1241, 1242–1473, 1474–1671, and 1672–1789. Part 01 retains the original preamble; no transcript content was added, removed, or rewritten.

All five GitHub blob IDs and byte sizes were verified against the local split files. Together the parts contain 4,811,133 bytes and reproduce the supplied source byte-for-byte with SHA-256 `5e3c5ac7f2566913b5a846c46b7da59bc936559c2a0acb3a505d3e84893f19a5`. This verifies fidelity to the supplied normalization, not original browser/UI formatting. MAIN and ALT both use this single common-ancestry source.
