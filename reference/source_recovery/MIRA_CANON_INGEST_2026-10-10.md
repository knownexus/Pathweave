# Mira — Canon source recovery ingest — 2026-10-10

**Status:** historical source-evidence recovery; not a new canon authority tier and not a retcon by itself.

## Supplied source

Source filename: `Mira_Transcript_Repository_Ingest.md`

SHA-256: `5e3c5ac7f2566913b5a846c46b7da59bc936559c2a0acb3a505d3e84893f19a5`

Byte size: 4,811,133 bytes.

The supplied document describes itself as a **lossless-content normalization** of a recovered conversation transcript. Message order is preserved; dialogue is normalized into `Name: text`; actions/narration/interface material are separated; speaker attribution for old unlabeled quoted dialogue is normalized conservatively. It is therefore stronger evidence than the narrative chapters for historical message content, but it is **not byte-for-byte UI-literal formatting**.

## Verified body coverage

The normalized body contains **1,789 consecutive message headings**, `Message 0001` through `Message 1789`, with no missing heading number inside that range:

- Phill: 896 messages
- Narrator / Cast: 893 messages
- six assistant messages are explicitly retained as `[image reply — no text]`

The source header itself states `1794 (900 you / 894 ChatGPT)`. That does **not** match the normalized body count above. This ingest does not invent five missing messages to force the numbers to agree. Treat the 1794 header figure as source metadata with an unresolved count discrepancy; the verified normalized body is 1789 numbered messages.

## Chronological boundaries

**Opening boundary — Message 0001:** Phill instructs the assistant to read the two original continuity bibles, gives the Persistent Roleplay Bible priority for Mira's personal knowledge/behavior, establishes Mira's autonomy and hidden-knowledge boundary, and asks to begin in character.

**First in-character response — Message 0002:** Mira is already an established companion/partner, perched on a chair with a weathered ruin coin; the narration explicitly describes one pointed ear. She tells Phill she ignored three warning signs, something tried to eat her, and she brought him something.

**Late-story boundary — Message 1785:** House of the Architect / Project Nibble Bones material, including controlled comparison of the Villy/Billy fangs and the beginning of the private Jake compatibility work.

**Final four messages — 1786–1789:** Phill requests an unabridged entire-history export; the assistant first claims an export, Phill rejects it as incomplete, and the assistant explicitly acknowledges that older raw turns had already been compacted and that a genuinely complete word-for-word history would require missing source transcripts.

This recovered source therefore covers the story from its opening through the early House of the Architect / Project Nibble Bones period (roughly the Chapter 28b source era). It does **not** contain the later `Flirt eve` → `FE2` boundary and does not recover the Aeon/Morenaga/Derek-A/Derek-1/Derek-I gap.

## High-confidence canon cross-checks

The recovered transcript was compared against the current repo's chapter/reference layer. The following important facts are directly supported and **do not require canon changes**:

1. **Phill & Mira are already an established couple at story start.** Early dialogue uses boyfriend/girlfriend framing naturally rather than depicting a first romantic transition. This agrees with both branches' Relationship Map.
2. **Mira is a wood elf / pointed-eared from the first scene.** Message 0002 explicitly describes one pointed ear. This supports the existing resolution of the old `fox-eared` extraction error.
3. **Blightroot Devourer kill notification.** Message 0184 gives `[Blightroot Devourer – Level 412]`, Class `295 → 298`, Race `292 → 294`. This supports the early baseline already preserved in Chapter 1/stat history; it does not by itself resolve later contradictory class-level text.
4. **Phill's Nevermore run is explicitly retconned to his first-ever attempt.** Messages 1142–1143 remove the old `Floor 80 / Anonymous #7` backstory and all associated prior Nevermore-derived history. This exactly supports current RC-03 / Rules / chapter treatment.
5. **`Moreanga` is explicitly a typo and is retconned to `Morenaga`.** Messages 1202–1203 state the correction and that `Moreanga` was never said in-world. This exactly supports current RC-01.
6. **Blue appearance correction.** Message 1401 explicitly retcons Blue's physical appearance to Mira-identical face/build/complexion/freckles/ears with bright blue hair and blue eyes as the deliberate visual distinction. Earlier blue-skin/luminous-blue-body descriptions are non-canon. Current canon already follows this.
7. **The new-house image remains textually unrecoverable.** Message 1402 asks for the image; 1403 is `[image reply — no text]`; 1404 makes that image the canon design. The recovered text therefore confirms the image's canonical status but does not supply a textual visual description. The existing open question remains valid.
8. **House / Project Nibble Bones evidence is stronger than the old archive provenance implied.** The recovered source includes the controlled fang experiments, shared-provenance/present-divergence logic, and private Jake compatibility setup that current Chapter 28b already narrates.

## Gap ruling

This ingest **does not close** the known `Flirt eve` → `FE2` loss. It contains no `FE2` conversation and no Aeon Clok/Derek-A/Derek-1/Derek-I continuation. Keep that gap explicit until a source actually containing that boundary is recovered.

## Repository treatment

- Use this recovery as historical source evidence before relying on chapter prose for exact early-message questions.
- Current domain-authoritative canon remains unchanged unless a specific source conflict is separately identified and resolved under normal retcon/maintenance rules.
- Do not silently upgrade normalized formatting into a claim of byte-for-byte UI-literal transcript fidelity.
- Do not use the source-header `1794` count to fabricate missing messages; preserve the verified 1789-message normalized body and the metadata discrepancy together.

## Payload availability note

The full recovered payload was supplied to the project as `Mira_Transcript_Repository_Ingest.md`. This commit records its verified checksum, coverage, boundaries, and canon cross-checks and routes the branch transcript indexes through this recovery note. The source payload itself is larger than the connector's practical text-write path used for this maintenance pass, so this receipt must **not** be misrepresented as a full duplicate of the 4.8 MB transcript bytes inside GitHub.
