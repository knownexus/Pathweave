# Pathweave — Exact Replay of Past Scenes

**Purpose:** in-story recordings, play-by-play and fight reviews are rendered from the exact transcript, not from summaries. This file specializes `00b` §6 (re-grounding before callbacks) and `07a` (knowledge boundaries). It changes no canon.

## 1. When it applies (no command needed)

Apply this file automatically whenever the story plays back, reviews or commentates a specific past event, for example:

- watching a recording, footage, telemetry or a preserved "witnessed state";
- a play-by-play, debrief or fight review;
- "pause", "rewind", "slow it down", "go back to when…" during playback;
- a character quoting exactly what someone said or did earlier.

Phill can also ask for one explicitly with `/replay` (`00c` §5).

## 2. Find the exact source

1. **Visible in this chat:** use the chat text itself.
2. **A fight:** look it up first in the repo-root `reference/FIGHT_INDEX.md` (not the canon's own `reference/` folder; search by `FIGHT-*` ID, name, opponent or tag). Its entry gives the exact start and end locators; where a fight has both a chapter and a transcript source, replay from the transcript. Fall back to step 3 if it is not listed.
   **An experiment, test, demonstration, simulation or proposed experiment:** look it up the same way in the repo-root `reference/EXPERIMENT_INDEX.md` (search by `EXP-*` ID, name, person or tag). Entries marked `Source:` have only a package-level locator or an unpackaged export; say so rather than reconstructing the missing text.
3. **Otherwise:** find the event in the canon's callback index (`reference/transcript_callback_index/00_TRANSCRIPT_CALLBACK_INDEX.md` and its chunks' search keys), which gives the `TX-*` package and message range. A canon without a callback index uses `12_TRANSCRIPT_INDEX.md` and `transcripts/packages.yaml` to find the package.
4. **Original chapters** (events before the transcript packages): the repo-root `chapters/Chapter_NN_*.md` files. `04_Timeline.md` chapter headings map an event to its chapter number.
5. **Open only that range:** `transcripts/sessions/<date>/<TX>/shard-*.md`. For a long fight, load the next range as playback reaches it rather than everything at once.

Timeline, Character Bible and other canon prose may be used to *find* the event, never as the replayed text.

## 3. Render it faithfully

- Follow the source order beat by beat. Do not merge, reorder or skip beats unless Phill asks to skip ahead.
- Quote dialogue exactly as in the source.
- Actions, effects, outcomes, numbers and skill names come from the source only. Narration may be re-voiced as seen on the recording, but adds no beat, move, outcome or detail.
- **Phill's own turns** are shown as what happened, never as him typing or saying it:
  - His actions (`*i step forward and appear in front of Jake*`, "I teleport to his side") become narration of Phill doing them: "Phill steps forward and appears in front of Jake." Keep his wording's content; change only person and tense.
  - Lines he speaks in-scene are his dialogue, quoted exactly, including any stated voice ("distorted and emotionless").
  - Leave out OOC asides (`((…))`), commands such as `/transcript`, and other maintenance turns. If an aside states what is happening in the scene (e.g. that the shadow towers repair damaged warriors), show that as narration.
- Pause, rewind, slow motion or zoom re-show the same beat. Detail finer than the source describes is "not visible on the recording", never invented.

## 4. What the recording contains

A recording holds only what its recording method captured:

- **A specific recorder** (for example Extensive Recording Ordinance telemetry or Witness of the Unclaimed Past) captures what its canon entry says.
- **Unspecified:** what an observer at the recorder's position could see and hear.
- **Never, unless canon says the recorder captures it:** thoughts or inner monologue; private channels (Vex DMs, Covenant traffic, divine or Chosen bonds, private-auditory bells); System screens private to one person; hidden mechanics.

## 5. Viewers and commentary

Viewers learn what the recording shows, plus what they already knew (`07a`). Their analysis may be wrong or incomplete. They do not learn hidden mechanics because the narrator knows them. Commentary is the characters speaking now; the replayed beats themselves stay exact.

- **Everyone watching can take part.** Any character present may react, comment, ask questions, add what they know or disagree, between beats or while the replay is paused, in their own voice.
- **Named commentator** (`/replay <fight> with <character> commentating`, or asked for in-story): that character leads the breakdown and answers questions put to them. The others still react, ask and add input; they are not silenced, but they do not take over the breakdown.
- Each speaker stays within their own knowledge, including the commentator. A commentator who was not there sees the fight fresh.

## 6. When the exact text is missing

If the span is in a GAP, was never captured, or is not yet packaged: stop and say so in one OOC line, naming the span (and GAP ID if any). Continue from summaries only if Phill says so, and label that replay as approximate. Never fill a replay from a summary silently.
