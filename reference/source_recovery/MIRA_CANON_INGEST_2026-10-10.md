# Mira — Canon source recovery ingest — 2026-10-10

**Status:** historical source-evidence recovery; not a new canon authority tier and not a retcon by itself.

## Supplied source

Source filename: `Mira_Transcript_Repository_Ingest.md`

SHA-256: `5e3c5ac7f2566913b5a846c46b7da59bc936559c2a0acb3a505d3e84893f19a5`

Byte size: 4,811,133 bytes.

The supplied document describes itself as a **lossless-content normalization** of a recovered conversation transcript. Message order is preserved; dialogue is normalized into `Name: text`; actions/narration/interface material are separated; speaker attribution for old unlabeled quoted dialogue is normalized conservatively. It is therefore stronger evidence than the narrative chapters for historical message content, but it is **not byte-for-byte UI-literal formatting**.

A companion analysis is stored at `canons/ROOT/transcript_archive/source_exports/MIRA_CANON_INGEST_2026-10-10_SOURCE_MAP.md`.

## Verified source-message accounting

The normalized Markdown body contains **1,789 consecutive `## Message NNNN` container headings**, `Message 0001` through `Message 1789`, with no missing heading number inside that range:

- Phill container headings: 896
- Narrator / Cast container headings: 893
- six assistant turns are explicitly retained as `[image reply — no text]`

The source header states `1794 (900 you / 894 ChatGPT)`. This is **not a five-message loss**. Four normalized containers preserve the 11 position-inferred recovered source messages inline with `**You:** ⟡` / `**ChatGPT:** ⟡` markers:

- Message 0950: 2 embedded source messages
- Message 0957: 3 embedded source messages
- Message 0974: 3 embedded source messages
- Message 0981: 3 embedded source messages

Those 11 source messages occupy four normalized containers, producing a net difference of five headings. Therefore the accounting closes:

`1,789 normalized containers + 5 net embedded source-message units = 1,794 source messages`

Likewise, the user side closes exactly as `896 Phill headings + 4 embedded You messages = 900 user messages`. The embedded ChatGPT markers are part of the recovered/inferred source presentation and must not be turned into new numbered containers without a separate reconstruction pass.

Do **not** fabricate five missing messages or treat the heading count as an unresolved defect.

## Chronological boundaries

**Opening boundary — Message 0001:** Phill instructs the assistant to read the two original continuity bibles, gives the Persistent Roleplay Bible priority for Mira's personal knowledge/behavior, establishes Mira's autonomy and hidden-knowledge boundary, and asks to begin in character.

**First in-character response — Message 0002:** Mira is already an established companion/partner, perched on a chair with a weathered ruin coin; the narration explicitly describes one pointed ear. She tells Phill she ignored three warning signs, something tried to eat her, and she brought him something.

**Late-story boundary — Message 1785:** House of the Architect / Project Nibble Bones material, including controlled comparison of the Villy/Billy fangs and the private Jake compatibility work.

**Final four messages — 1786–1789:** Phill requests an unabridged entire-history export; the assistant first claims an export, Phill rejects it as incomplete, and the assistant explicitly acknowledges that older raw turns had already been compacted and that a genuinely complete word-for-word history would require missing source transcripts.

This recovered source therefore covers the story from its opening through the House of the Architect / Project Nibble Bones period. It does **not** contain the later `Flirt eve` → `FE2` boundary and does not recover the Aeon/Morenaga/Derek-A/Derek-1/Derek-I gap.

## High-confidence canon cross-checks

The recovered transcript was compared against the current repo's chapter/reference layer. The following important facts are directly supported and **do not require current-canon changes**:

1. **Phill & Mira are already an established couple at story start.** Early dialogue uses boyfriend/girlfriend framing naturally rather than depicting a first romantic transition. This agrees with both branches' Relationship Map.
2. **Mira is a wood elf / pointed-eared from the first scene.** Message 0002 explicitly describes one pointed ear. This supports the existing resolution of the old `fox-eared` extraction error.
3. **Blightroot Devourer kill notification.** Message 0184 gives `[Blightroot Devourer – Level 412]`, Class `295 → 298`, Race `292 → 294`. This supports the early baseline already preserved in Chapter 1/stat history; it does not by itself resolve later contradictory class-level text.
4. **The later class-level contradiction is source-level, not an extraction typo.** Message 0999 explicitly gives `[Relentless Hunter of Desolation] Level 295 → 296`, after the earlier 295→298 notification. The Open Questions discrepancy therefore remains genuine unless Phill resolves it.
5. **Phill's Nevermore run is explicitly retconned to his first-ever attempt.** Messages 1142–1143 remove the old `Floor 80 / Anonymous #7` backstory and all associated prior Nevermore-derived history. This exactly supports current RC-03 / Rules / chapter treatment.
6. **`Moreanga` is explicitly a typo and is retconned to `Morenaga`.** Messages 1202–1203 state the correction and that `Moreanga` was never said in-world. This exactly supports current RC-01.
7. **Blue appearance correction.** Message 1401 explicitly retcons Blue's physical appearance to Mira-identical face/build/complexion/freckles/ears with bright blue hair and blue eyes as the deliberate visual distinction. Earlier blue-skin/luminous-blue-body descriptions are non-canon. Current canon already follows this.
8. **The new-house image remains textually unrecoverable.** Message 1402 asks for the image; 1403 is `[image reply — no text]`; 1404 makes that image the canon design. The recovered text therefore confirms the image's canonical status but does not supply a textual visual description. The existing open question remains valid.
9. **Citation artifacts are source-level.** The recovered normalization contains the inline citation-style fragments already flagged by the archive, so those artifacts were not introduced by chapter rewriting.
10. **House / Project Nibble Bones evidence is stronger than the old archive provenance implied.** The recovered source includes the controlled fang experiments, shared-provenance/present-divergence logic, and private Jake compatibility setup already represented in current canon.

## Gap ruling

This ingest **does not close** the known `Flirt eve` → `FE2` loss. It contains no `FE2` conversation and no Aeon Clok/Derek-A/Derek-1/Derek-I continuation. Keep that gap explicit until a source actually containing that boundary is recovered.

## Repository treatment

- Use this recovery as historical source evidence before relying on chapter prose for exact early-message questions.
- Current domain-authoritative canon remains unchanged unless a specific source conflict is separately identified and resolved under normal retcon/maintenance rules.
- Do not silently upgrade normalized formatting into a claim of byte-for-byte UI-literal transcript fidelity.
- Preserve the 1,794 source-message metadata together with the 1,789 normalized-container structure and the embedded `⟡` recovery markers.

## Payload availability note

The complete recovered payload is now mirrored in GitHub as five verified message-boundary parts. The receipt supplies provenance; the parts supply the complete normalized source content.

## Verified repository payload — 2026-10-10

The complete supplied normalization is stored in five chronological, message-boundary parts under `canons/ROOT/transcript_archive/source_exports/Mira_canon_recovered/`. Read `canons/ROOT/transcript_archive/source_exports/Mira_canon_recovered/README_UPLOAD_ORDER.md` first, then Parts 01–05. Coverage is 0001–0862, 0863–1241, 1242–1473, 1474–1671, and 1672–1789. Part 01 retains the original preamble; no transcript content was added, removed, or rewritten.

All five GitHub blob IDs and byte sizes were verified against the local split files. Together the parts contain 4,811,133 bytes and reproduce the supplied source byte-for-byte with SHA-256 `5e3c5ac7f2566913b5a846c46b7da59bc936559c2a0acb3a505d3e84893f19a5`. This verifies fidelity to the supplied normalization, not original browser/UI formatting. ROOT and ASCENDANT (legacy `MAIN`/`ALT`) both use this single common-ancestry source.
