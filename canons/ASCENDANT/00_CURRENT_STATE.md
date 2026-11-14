# ASCENDANT — 00_CURRENT_STATE

**BRANCH GUARD:** ASCENDANT persistent canon only. Never use this state to update ROOT.

**Current checkpoint:** ALT-CP-20261114-053 — the chess siege is about to begin; Valhal is mustering
**Latest sync attempt:** `ALT-SYNC-20261114-127` — PARTIAL (CAP 000121 and owner export "Automaton Targets Valdemar" `TX-ASC-20261114-001`–`-025` indexed; older coverage/provenance remain PENDING).
**Last complete safe-canon sync:** `ALT-SYNC-20261022-033`  
**Saved endpoint:** `TX-ASC-20261114-025` msg 0014, **the chess lounge** in Phill's private facility (300:1). The lounge is a causally isolated room built around the chess table in the training hall. Phill (white) and Umbra (black) are at the board, the game not yet begun. Phill has sent Valdemar the siege rules and "we plan to finish our game, whether you're there or not". At the Valhal mustering grounds Runa is organising the army. In the lounge Caleb reviews his defence: "I suspect the opportunity has passed." The next turn is Phill's.
**Scene status:** paused at the latest indexed evidence. New checkpoint `ALT-CP-20261114-053` at the endpoint. **The siege has not started.** Owner decisions are pending: `reference/Chess_Siege_Continuity_Report.md`.
**Transcript source:** CAP 000121 `TX-ASC-20261113-012` and owner export "Automaton Targets Valdemar" (2026-11-14T19:37Z, 522 msgs) `TX-ASC-20261114-001`–`-025` (callbacks 226–236; CAP 121 = export 0001–0017). Earlier: `TX-ASC-20261113-001`–`-011` (callbacks 217–225). **Aven is a girl (she/her, 10), Villy and Saelira's daughter.**
**Rotation note:** the exact state before this rotation (including the superseded CP034 endpoint section, removed here so it can't be mistaken for a resume point) is in `state_archive/00_CURRENT_STATE_THROUGH_ALT-CP-20261113-051.md` (Git blob `afdf45c02ebb7c612de0c75049bccab9f989df51`); the CP033 state is in `state_archive/00_CURRENT_STATE_THROUGH_ALT-CP-20261102-033.md`. **The only resume point is the Resume instruction below.**

## Names and background (on demand)

- **Owner naming ruling (`TX-ASC-20261109-015` 0078–0081, supersedes the old rule):** when the characters know the real identities and no cover is needed (private places, Phill's facility, visits off the Academy), use **real names** in narration and dialogue: **Jake** = Jake Thayne, **Phill** = Phill. **Dialogue labels and Vex-chat sender names always use real names** (`Phill:`, `Jake:`, `Umbra:`, `Caleb:`), whatever the alias. Characters **say** the cover names only where the undercover context needs it (in public at the Academy). Never let "Jake" be ambiguous; outside private settings, Phill is "Jake" only as a spoken cover. Outside the Academy Phill now styles himself **Phill Thayne**.
- **"Umby"** is Phill's established private nickname for Umbra.
- **Academy covers** (Jake = Phill, Vi = Umbra, Charlie = Jake Thayne, Eli = Caleb, Nessa = Art), rooms, Nessa's status, Sable, the older commitments, open threads and maintenance boundaries: `reference/Current_State_Background.md` (moved verbatim, `ALT-SYNC-20261114-132`). **Load it before writing any Academy scene.**

## Mechanical synchronization boundary

All 1 Nov B-grade facts (Human (B) 350, Adaptive/Curious Spirit of Man, [Evolution (B)], evolved [Sovereign of the Hunt], the rarity audit, [Crafter of Unbound Worth] 351, Sacred [Inheritance Without Possession], Troublebug) are in `02_Phill_Stat_Sheet.md` (§1.2: native 594,917, effective 655,134), `07b_Mechanics_Reference.md` and `reference/Phill_Crafting_Projects.md`. B-grade Class per-level bonuses are not established. Mira is still 349/349/349, waiting for [The Living Hunt] to feel finished.

## Memory state

- Phill, Umbra and Caleb: factual/autobiographical memory restored; combat experiential memories remain sealed. Phill lifted his restriction in Villy's chamber (`TX-ASC-20261106-003` msg 0062; owner `ALT-SYNC-20261106-097`: not re-applied then). **On the morning of 8 Nov he reinstated his Academy block on his combat experience and instinct** (`TX-ASC-20261108-002` msg 0020, `ALT-SYNC-20261108-099`); his life memories, relationships and skills remain available. His sealed state is not public.
- Jake Thayne's Academy seal was removed by Phill with Jake's approval when he put on the Aegis. Jake means to re-seal his combat experience before they go back, then take it off again for his fight with Phill.
- The Aegis AI is **Horizon** (named by Jake, 2 November). The Aegis is the suit; Horizon is the AI.

## Resume instruction — ALT-SYNC-20261114-127

**Location:** the chess lounge in Phill's private facility (300:1), built around the chess table in the training hall. It is causally isolated from the outside world, and only Covenant-network members and named exceptions (Records plus a continuity check) can cross. Inside are a fireplace, books, a tea table, Aven's filtered reading corner (the family area), a "home please" room, and a shadow portal to Caleb's street in Skyggen. An outer facility (a ring of corridors, hunter nests, decoys) surrounds it. Private: real names.

**Present:** Phill, Umbra, Jake Thayne, Caleb, Artemis, Mira, Villy, Saelira, Aven, Aeon, Maja and Adam.

**State:**
- **Elsewhere (not in the scene):** Valdemar, Runa, Siv and Kjell are at the Valhal mustering grounds with several hundred volunteers; the rest of the Valhal delegation went with Runa (owner ruling). They are reachable only by Vex.
- **Earlier today:**
  - Bertram (the automaton) is Valdemar's (`EXP-ASC-0183`).
  - Phill beat the veteran instructor (`FIGHT-ASC-0207`–`0208`) and **Valdemar** (`0209`).
  - He assassinated through Runa's defence (`0210`), and with Umbra and Jake won the civilian defence 6/6 (`0211`; "Goodbye, Kjell").
  - A shadow-clone Umbra beat Runa (`0212`), and Phill beat Jake in a filtered spar (`0213`).
- **The siege (agreed):**
  - **Objective:** Phill and Umbra complete one genuine game of chess. Attackers win by stopping play for longer than a reasonable turn length, making a player stand, breaking their focus, or knocking over the board.
  - **Pieces:** colours randomised each move; Mira's bell for illegal moves.
  - **Phill:** full skills except Truesoul damage and making themselves impossible to interact with; he kills intruders.
  - **Attackers:** unlimited (Phill offered ten, then as many as they wanted once he had all his skills), with respawns after **10 s at the training-hall entrance**. Runa's crystals land there too. **Anyone can call an emergency stop**, and the room recognises it.
  - **Turn length:** fair play; Phill and Umbra won't abuse it. **Kills:** the fewest-kills challenge supersedes first-notice. **Start trigger:** agreed when Valhal's army arrives.
  - **Defence (owner):**
    - Caleb commands through the Covenant network. Jake and Artemis are exterior defenders.
    - **Mira is the interior defender:** she can't go out, and she defends the lounge if attackers get in.
    - Defenders hold positions while viable and move between them by secret passages. Caleb may request a redeployment teleport when viable.
    - Defenders can request emergency evacuation, or recall for healing and replenishment. **Caleb can only advise, never force an evacuation.**
    - **This healing and redeployment is the defenders' secret.** The attackers don't know it (the Vex line saying so was a leak).
  - **Rules of engagement (`EXP-ASC-0194`):**
    - Fatal injury relocates a defender behind the family ward (general training-floor safety, not an extraction).
    - Staying in the lounge removes a defender from the exterior roster.
    - When every exterior defender is out, the causal isolation drops but the ordinary wards remain.
    - The family area is always safe.
  - **Attacker knowledge boundary (owner):** the attackers know nothing discussed inside and nothing of the layout, only what was agreed in front of them and Phill's Vex rules (minus the healing line). Bypassing the wards is possible but not easy; they can make their own entrances once the causal ward drops. See the report.
- **Phill's private preparations:**
  - The 2,048-thread chess analysis is running in the background (`EXP-ASC-0195`).
  - Causal copies of his friends for restoration. Umbra knows how the healing works; the others don't, and no consent is needed.
  - Six simulated civilians kept in his buffer.
- **Portrayal (owner, this export):**
  - Phill is a fresh B-grade, not Valdemar's physical equal, and Valhal's warriors are not meek.
  - Valdemar is human and needn't always shout.
  - Villy is cunning, not a trickster (🐍); Umbra is 🌙. "Sweetums" was a joke.
  - Jake never says "Umby".
  - Consent is proportionate (`07a` §25): perceiving people, reading causal connections and holding causal copies need no permission.
  - Adam is about 15–16. The `07a` §17–24 anti-drift rules apply.
- Unchanged: the Court wager (deadline the wedding), Aven's apprenticeship, and Mira knowing Saelira and Aven only as Villy's family.

**Exact endpoint** `TX-ASC-20261114-025` msg 0014 (in the chess lounge): Valdemar's reply arrives ("TELL UMBRA I'M LOOKING FORWARD TO SEEING HOW STUBBORN SHE IS!"). Umbra hopes he brings enough warriors to keep himself entertained, and Caleb says "I suspect the opportunity has passed." The siege has not begun. The next turn is Phill's. No recap or advancement until RP resumes.
