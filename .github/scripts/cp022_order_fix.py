from pathlib import Path

CS = Path('canons/ASCENDANT/00_CURRENT_STATE.md')
LEDGER = Path('canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md')
MANIFEST = Path('canons/ASCENDANT/transcripts/sessions/20261018-001/manifest.yaml')


def replace_once(text, old, new, label):
    if old not in text:
        raise SystemExit(f'missing anchor: {label}')
    if text.count(old) != 1:
        raise SystemExit(f'non-unique anchor: {label} ({text.count(old)})')
    return text.replace(old, new, 1)

# Current-state checkpoint/current endpoint correction.
text = CS.read_text(encoding='utf-8')
text = replace_once(text, '- Last checkpoint ID: `ALT-CP-20261018-021`.', '- Last checkpoint ID: `ALT-CP-20261018-022`.', 'current last checkpoint')
text = replace_once(text, '- Pending ASCENDANT checkpoints: **0**.', '- Pending ASCENDANT checkpoints: **1** (`ALT-CP-20261018-022`).', 'current pending cp')
text = replace_once(text, '- Pending coverage-repair items: **3** (`ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`).', '- Pending coverage-repair items: **4** (`ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`).', 'current repair count')

start = text.index('## Exact Current Scene\n')
end = text.index('\n## Phill ↔ Umbra — Current Relationship', start)
scene = '''## Exact Current Scene
- **Current scene is paused OOC; do not advance it from this maintenance turn.**
- Chronology correction: exact-normalized source `TX-ASC-20261018-002` comes **before** import candidate `TX-ASC-20261018-001`, despite the numeric suffixes.
- The 150:1 mindscape facility exercise is **complete**. Umbra and Novi recovered the final intact document and reached the treeline with Novi alive; Phill explicitly declared the mission successful. Simulation injuries were cleared on exit.
- After subsequent training and a consent-bounded independence procedure, Novi chose independence and was confirmed as an independently stable existence rather than a mindscape-dependent novice perspective. Umbra verified the selected reference point as age **17**. Novi chose Phill as **Dad** and Umbra as **Mum**; the adoption/family relationship is explicit and mutual.
- Phill, Umbra and Novi exited the mindscape. Novi exists independently in the physical world.
- Phill then brought Umbra and Novi to the usual Nevermore inn for the partner update meeting. Umbra was introduced to Phill's partners as his girlfriend; Novi was introduced as Phill and Umbra's daughter. Jake and Villy were subsequently introduced as family/friends.
- The last in-story scene remains the Nevermore inn social gathering after Villy's corrected introduction. The visible transcript then moved OOC into continuity/portrayal critique; that OOC discussion is not an in-world event or character knowledge.
'''
text = text[:start] + scene + text[end:]

old_source = '- Exact-normalized package **`TX-ASC-20261018-002`** supplies the previously unavailable 2026-10-17 second-date/mindscape-training span and resolves `ALT-COVERAGE-REPAIR-20261017-009` as a source-availability problem. This does not itself merge every transcript-derived semantic delta into its long-term authority file.\n'
new_source = old_source + '- **Chronology correction:** `TX-ASC-20261018-002` precedes `TX-ASC-20261018-001`. The latter is a later continuation and supersedes `-002` for the story endpoint. `TX-ASC-20261018-001` remains an unregistered import candidate on GitHub because its sixth shard/package promotion is incomplete; exact later facts are checkpointed under `ALT-CP-20261018-022` pending source-package repair `ALT-COVERAGE-REPAIR-20261018-010`.\n'
text = replace_once(text, old_source, new_source, 'source chronology')

resume_start = text.index('## Exact Resume Point\n')
resume_end = text.index('\n\n---', resume_start)
resume = '''## Exact Resume Point
The facility exercise is over and must **not** be resumed as active. Resume, if/when RP continues, from the Nevermore inn social gathering after Umbra and independently existing/adopted Novi have been introduced to Phill's partners, Jake and Villy. The most recent visible messages after that scene were OOC discussion about portrayal/continuity quality and did not advance the story. Re-ground CP022 and the corrected Villy-arrival retcon before writing in-character.
'''
text = text[:resume_start] + resume + text[resume_end:]
CS.write_text(text, encoding='utf-8')

# Ledger metadata + pending checkpoint and source repair.
text = LEDGER.read_text(encoding='utf-8')
text = replace_once(text, '- Last checkpoint ID: `ALT-CP-20261018-021`', '- Last checkpoint ID: `ALT-CP-20261018-022`', 'ledger last checkpoint')
text = replace_once(text, '- Next checkpoint sequence: `022`', '- Next checkpoint sequence: `023`', 'ledger next cp')
text = replace_once(text, '- Pending ASCENDANT checkpoints: `0`', '- Pending ASCENDANT checkpoints: `1` (`ALT-CP-20261018-022`)', 'ledger pending cp')
text = replace_once(text, '- Pending coverage-repair items: `3`', '- Pending coverage-repair items: `4`', 'ledger repair count')
text = replace_once(text, '- Pending coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`', '- Pending coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261018-010`', 'ledger repair list')

append = r'''

---

## ALT-CP-20261018-022 — Corrected transcript chronology and post-facility continuation
**Date/session label:** 2026-10-18 chronology/source correction over the latest ASCENDANT continuation
**Status:** `PENDING`
**Previous checkpoint:** `ALT-CP-20261018-021` (MERGED via `ALT-SYNC-20261018-019`)
**Source-order correction:** `TX-ASC-20261018-002` is earlier; `TX-ASC-20261018-001` is the later continuation despite the suffix numbering.
**Exact source:** user-supplied `Refresh_complete_2026-10-18T01-14-34-242Z.md` / legacy import candidate `TX-ASC-20261018-001`. GitHub currently lacks the candidate's declared sixth shard in the promoted package surface; see `ALT-COVERAGE-REPAIR-20261018-010`.

### Facility exercise — resolved
- The 150:1 facility exercise continued beyond CP021. Umbra and Novi ultimately recovered the final intact document and reached the treeline with Novi alive.
- During the final escalation Umbra used one of her returning daggers against Phill's wrist/arm; Phill severed his own arm at the shoulder to prevent the embedded dagger reaching his heart. This occurred inside the simulation and the injuries were cleared when the mindscape ended.
- Phill genuinely pursued/defended through the finish rather than granting an artificial win. After Umbra/Novi crossed the objective boundary, Phill explicitly said **“Congratulations. Mission successful.”**
- Therefore CP021's unresolved `one document remains / no winner` state is historical, not current.

### Novi — adoption, identity and independent existence
- Phill and Umbra recognized the novice perspective as increasingly daughter-like; Umbra insisted Novi herself receive a choice. Novi chose adoption/family and asked to call Phill **Dad** and Umbra **Mum**. Phill, Umbra and Novi explicitly accepted the family relationship.
- Before independence work, Phill used methodology from the earlier Blue success. Umbra established a strict consent/privacy/termination boundary around access to the selected source Records.
- Umbra checked the source-memory reference point and established Novi's reference age as **17**, immediately before Umbra began consciously moving toward assassination as a path.
- Novi's accumulated post-creation experiences/identity were to be preserved; the procedure was repeatedly tested for failure/reset, boundary enforcement and privacy before final execution.
- Novi herself chose the final independence step and activated it. The resulting System-style confirmation established **Independent Existence Confirmed**, preserved identity continuity, stable independent existence, no external sustaining authority, and retained chosen familial connections.
- Novi is therefore no longer merely a mindscape-dependent perspective. Phill, Umbra and Novi exited the mindscape and Novi manifested/existed independently in the physical world.
- No Race/Class/Profession, formal System skill list or additional mechanical package for Novi is inferred beyond what the visible source explicitly established.

### Family / partner integration
- Phill requested the planned partner update meeting at the usual Nevermore inn shortly after Novi's independence. Eve provided two guest passes for Umbra and Novi.
- Phill introduced Umbra to Mira, Art, Artemis and Eve as his girlfriend/partner and discussed balancing time between relationships, the Court and Vex responsibilities.
- Phill introduced Novi as his and Umbra's daughter. The group discussed supporting Novi without imposing roles or overriding her autonomy. Art naturally entered an aunt-like dynamic; Phill stated that his trust in Art extends to trusting her with his daughter, while Umbra retained her own parental boundaries.
- Jake was later brought in and introduced to Umbra and Novi; Novi called him **Uncle Jake** and he accepted the family framing.
- Villy was later introduced to Umbra as Phill's girlfriend and to Novi as Phill/Umbra's daughter/niece-family. The corrected version of that arrival is controlling.

### Explicit Villy-arrival retcon / portrayal guard
- An earlier generated Villy arrival in this transcript was explicitly discarded in-chat by Phill: **“Start again from Villy arriving and make sure the other messages aren't saved.”**
- The discarded version must not be used for canon callbacks.
- Phill additionally corrected that **Villy has never called Phill “brat” before**. Do not introduce that as an established Villy→Phill form of address.
- The replayed/corrected Villy arrival and subsequent social conversation are the valid sequence.

### Phill background facts surfaced in this continuation
- Phill described being top of class in subjects he cared about, frequently asking advanced/off-topic questions, and being given harder work by maths teacher **Mr Jackson**.
- Mr Jackson paired Phill with struggling classmates **Andrew** (right) and **Elliot** (left) for peer teaching; Phill once ran a lesson when the teacher was absent and enjoyed teaching/grading work.
- Both of Phill's parents were teachers: his mother taught special-needs children; his father taught the year before high school and separately taught Phill fighting/sports.
- Phill stated that from birth until his parents died he never heard either parent say **“I'm proud of you”** or **“I love you.”** Preserve this as Phill's disclosed autobiographical fact, not an inference about their internal feelings.

### Current endpoint
- The durable story endpoint is now the **Nevermore inn social gathering** after Umbra/Novi were introduced to Phill's partners, Jake and corrected-arrival Villy.
- The transcript then moved into explicit OOC discussion of continuity/portrayal failures. Those OOC messages are not story events and do not advance the scene.

### Authority targets queued
- `01_Character_Bible.md` — Novi independent-person/family status, Phill disclosed childhood/teaching background, and Villy portrayal correction.
- `03_Relationship_Map.md` — Phill/Umbra/Novi family relationship plus completed partner introductions/integration.
- `04_Timeline.md` — facility victory → teaching/floorboard exercise → adoption/independence → Nevermore partner/Jake/Villy introductions.
- `05_Open_Threads_and_Unfinished_Business.md` — close the facility exercise; reassess the formerly-open Umbra partner meeting; preserve genuinely remaining training/family threads.
- `02_Phill_Stat_Sheet.md` / `07_Rules_and_System_Mechanics.md` only where exact independence-method mechanics require bounded clarification; do not invent stats, skills or unrestricted mind-editing authority.
- Create/update appropriate Novi and affected character mirrors only after higher-authority promotion is safely verified.

---

## ALT-COVERAGE-REPAIR-20261018-010 — Later continuation package promotion / missing shard
**Status:** `PENDING`
**Affected source:** legacy import candidate `TX-ASC-20261018-001` / `Refresh_complete_2026-10-18T01-14-34-242Z.md`.
**Chronology:** this source follows `TX-ASC-20261018-002` even though its suffix is `-001`.
**Known repository condition:** candidate manifest declares six shards / 442 retained visible messages, but the GitHub legacy import folder currently exposes only shards 001–005; declared shard `shard-006_messages-0395-0442.md` is absent from the repository package surface.
**Repair required:** restore the exact missing shard from the user-supplied import source, canonicalize to the validator-compliant `transcripts/sessions/2026-10-18/TX-ASC-20261018-001/` layout, mark immutable evidence-only, register it **after** `TX-ASC-20261018-002` in chronological package order, and preserve the explicit Villy-arrival retcon when deriving semantic callbacks.
**Safety:** until repair is verified, CP022 preserves the exact session correction as PENDING and must override CP021 only for the later facts it changes; do not claim the import package is fully promoted/immutable.
'''
if '## ALT-CP-20261018-022' in text:
    raise SystemExit('CP022 already exists')
text = text.rstrip() + append + '\n'
LEDGER.write_text(text, encoding='utf-8')

# Mark the legacy candidate's chronology explicitly without promoting it.
text = MANIFEST.read_text(encoding='utf-8')
anchor = 'notes: User-supplied ChatGPT export. Removed 221 immediately repeated, byte-identical\n'
replacement = 'notes: User-supplied ChatGPT export. Chronology correction from Phill: this transcript follows TX-ASC-20261018-002 despite its -001 suffix. Removed 221 immediately repeated, byte-identical\n'
text = replace_once(text, anchor, replacement, 'manifest chronology note')
MANIFEST.write_text(text, encoding='utf-8')

print('CP022 chronology correction staged')
