from pathlib import Path
import re

ROOT = Path('.')
ALT = ROOT / 'canons' / 'ALT'
SYNC = 'ALT-SYNC-20261007-007'
CP = 'ALT-CP-20261007-009'


def read(path):
    return Path(path).read_text(encoding='utf-8')


def write(path, text):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding='utf-8')


def append_once(path, marker, block):
    p = Path(path)
    text = p.read_text(encoding='utf-8')
    if marker in text:
        return
    p.write_text(text.rstrip() + '\n\n' + block.strip() + '\n', encoding='utf-8')


def replace_required(text, old, new, label):
    if old not in text:
        raise RuntimeError(f'missing replacement anchor: {label}')
    return text.replace(old, new, 1)


def inject_current_status(path, bullets):
    p = Path(path)
    if not p.exists():
        return
    text = p.read_text(encoding='utf-8')
    marker = f'**Currentized by {SYNC}.**'
    if marker in text:
        return
    m = re.search(r'(?mi)^(#{2,4})\s+Current status[^\n]*\n', text)
    block = marker + '\n' + '\n'.join(f'- {b}' for b in bullets) + '\n\n'
    if m:
        text = text[:m.end()] + '\n' + block + text[m.end():]
    else:
        text = text.rstrip() + f'\n\n## Current status — {SYNC}\n\n' + block
    p.write_text(text, encoding='utf-8')


# Remove the accidental placeholder created immediately before this sync.
noop = ROOT / 'noop'
if noop.exists():
    noop.unlink()

# Rotate ALT transcript without rewriting the large existing spool.
registry = ROOT / 'control' / 'branch_registry.yaml'
r = read(registry)
old_alt = "  ALT:\n    path: canons/ALT\n    transcript:\n      active: canons/ALT/12_LIVE_RAW_TRANSCRIPT.md\n"
new_alt = "  ALT:\n    path: canons/ALT\n    transcript:\n      active: canons/ALT/12_LIVE_RAW_TRANSCRIPT_PART2.md\n      archive:\n        - canons/ALT/12_LIVE_RAW_TRANSCRIPT.md\n"
if 'active: canons/ALT/12_LIVE_RAW_TRANSCRIPT_PART2.md' not in r:
    r = replace_required(r, old_alt, new_alt, 'ALT transcript route')
    write(registry, r)

transcript2 = ALT / '12_LIVE_RAW_TRANSCRIPT_PART2.md'
if not transcript2.exists():
    write(transcript2, '''# ALT — 12_LIVE_RAW_TRANSCRIPT — Part 2

**BRANCH GUARD:** ALT persistent canon only. Never append MAIN or `/noncanon` turns here.

**Purpose:** active ALT literal-visible-chat transcript segment after rotation during `ALT-CP-20261007-009 / ALT-SYNC-20261007-007`. The prior active spool remains preserved unchanged at `canons/ALT/12_LIVE_RAW_TRANSCRIPT.md` and is listed as archive metadata in `control/branch_registry.yaml`.

## GAP — CP008 endpoint through current sync boundary

**Status:** `EXPLICIT GAP / DO NOT RECONSTRUCT`.

The open ChatGPT conversation continued after the exact CP008 transcript endpoint and was later context-compacted before this sync. The persistence backend does not expose the full pre-compaction visible message text or stable message IDs for that span. The story/canon deltas are captured conservatively in `ALT-CP-20261007-009`, but the missing literal user/assistant text is **not reconstructed or paraphrased as transcript**.

Known boundary facts:
- Prior exact durable transcript endpoint: Phill hidden under Art, pretending not to hear Jake after the consensual tickle-fight setup.
- The missing span includes the later Coalition photo prank, completed consensual tickle play, Phill/Jake teamwork discussion, causal-combat experiments, the bell challenges, Phill's departure to Aeon, the Stride evolution, and Aeon/Phill temporal experiments.
- Exact source adjacency within this missing visible span is unavailable after compaction. Treat the CP009 ledger/current-state facts as live-canon maintenance records, not as a replacement verbatim transcript.

## Exact visible control at sync boundary

USER:
[[sync]]

ASSISTANT:
I’m running the full ALT synchronization now: first I’ll checkpoint the entire unsaved causal/time-magic sequence, then merge every safe PENDING delta into the authoritative canon files and verify each write before marking anything MERGED.

ASSISTANT:
I hit an unintended placeholder write while loading the GitHub write action. I caught it immediately; I’m removing that stray `noop` file before continuing the real sync, then I’ll verify the repository is clean apart from that correction.

ASSISTANT:
The durable boundary is clear: CP007 is source-verified, CP008’s safe story deltas can merge while its provenance repair stays PENDING, and the current continuation will become CP009 with an explicit transcript GAP for the pre-compaction turns whose literal text is no longer recoverable. I’m preserving that uncertainty rather than inventing transcript text.

ASSISTANT:
The one-shot patch commit landed, but GitHub did not start the workflow from that commit. I’m checking whether Actions execution is unavailable for this connection/repository; if it is, I’ll keep the canon entries PENDING rather than falsely marking a merge complete.

ASSISTANT:
I found the failure: the one-shot workflow was syntactically invalid because multiline transcript text escaped the YAML block indentation. No canon files were touched by that failed run. I’m moving the patch logic into a standalone Python file and keeping the workflow itself minimal, then I’ll rerun and verify the resulting commit/file contents.
''')

# Merge/refresh Phill mechanics first (highest authority).
stat = ALT / '02_Phill_Stat_Sheet.md'
s = read(stat)
s = s.replace('Phill has **eight confirmed Transcendences**', 'Phill has **nine confirmed Transcendences**', 1)
s = s.replace('### 1.3 Transcendent abilities (confirmed count: 8 — [Precognative Analysis] sixth; [Wounds the Soul Remembers] seventh; [Instincts of the Unwritten Hunt] eighth)',
              '### 1.3 Transcendent abilities (confirmed count: 9 — [Precognative Analysis] sixth; [Wounds the Soul Remembers] seventh; [Instincts of the Unwritten Hunt] eighth; [Stride Through Cause and Connection] ninth)', 1)
s = s.replace('| Path | The Path that a "path is not permission" — see [Stride Along the Paths Between] |',
              '| Path | The Path that a "path is not permission" — see [Stride Through Cause and Connection] |', 1)
old_stride_re = r'^\| \[Stride Along the Paths Between\] \| DIVINE \| .*? \|  $'
new_stride_row = ('| [Stride Through Cause and Connection] | TRANSCENDENT | Evolved live in ALT from [Stride Along the Paths Between] (Divine) after Phill learned to route the resolution of his own events through genuine connections. Valid applications now include relational traversal by the user, relocation/deferment of sufficiently established self-generated event consequences, and continuity reconciliation when a retained source remains required at a relocated endpoint. It does not create an action/force/consequence that was never generated; it grants no unrestricted authority over time, causality, another being or an inaccessible connection; superior Records/authority, contradiction, insufficient understanding and non-separable relationships can block or distort the effect. “A path is still not permission.” |  ')
s2, n = re.subn(old_stride_re, new_stride_row, s, count=1, flags=re.M)
if n != 1:
    raise RuntimeError('failed to replace active Stride row')
s = s2
note_anchor = '**Note:** [The Hunt Takes What Is Returned] and later Transcendences postdate the original `Phill_Current_Skill_Sheet_AI_Reference.md`'
if '[Stride Through Cause and Connection]** — TRANSCENDENT.' not in s:
    bullet = '''- **[Stride Through Cause and Connection]** — TRANSCENDENT. Live ALT evolution of Divine [Stride Along the Paths Between]. A genuine connection may still serve as a movement path, but the skill now also recognizes sufficiently understood causal/event relationships as traversable structure for Phill's own generated actions, movements, forces and consequences. Demonstrated functions include: deferring a consequence after the generating action has occurred; relocating the terminal consequence to a valid spatial/relational endpoint; preserving a sufficiently established consequence after severing its continuing dependency on Phill; and, when the source relationship is retained, allowing continuity to reconcile Phill's location with an already-established required contact/endpoint. The skill does not manufacture an action, force or consequence; it does not make time/causality permissionless; and opposing Records/authority, inaccessible paths, contradiction, non-separable generation, or insufficient understanding remain valid failure limits. Current experiments show that a delayed event has its own temporal progression: freezing Phill alone does not pause it; freezing the operative event structure does. A matured process can remain overdue while execution is temporally unavailable.
'''
    idx = s.find(note_anchor)
    if idx < 0:
        raise RuntimeError('missing Transcendence note anchor')
    s = s[:idx] + bullet + '\n' + s[idx:]
s = re.sub(
    r"During the continuing consensual Eve/Nevermore shared-weave state, Phill's cognitive-thread load acclimated further\. He reached \*\*475 exact simultaneous distinct threads/channels\*\*.*?not capacity granted by this skill\.",
    "During the continuing consensual Eve/Nevermore shared-weave state and subsequent Valdemar training, Phill's cognitive-thread load acclimated further. **512 distinct cognitive threads are now stable** and settle almost effortlessly; above 512 remains usable but increasingly costly. Valdemar then trained depth/compression until one thread could keep up with his live combat information burden where roughly 256 had previously been required merely to track him. Phill also established state/context handoff between threads. These are trained cognitive developments, not raw capacity created by this skill and not a separate System notification.",
    s, count=1, flags=re.S)
write(stat, s)
append_once(stat, f'### {SYNC} — causal / temporal currentization', f'''### {SYNC} — causal / temporal currentization
- **System evolution:** Divine `[Stride Along the Paths Between]` evolved to Transcendent `[Stride Through Cause and Connection]`. Confirmed Transcendence count is now **9**. No level, attribute, title, equipment or profession change accompanied the evolution.
- **Delayed consequence:** Phill can generate an action now, catch a genuinely separable downstream consequence, and make it become eligible to resolve later. Demonstrated delays range from fractions of a second through an outstanding **17h16m** hard open-hand slap attached to Jake's face. The later spoken “24h1s” value was deliberate misinformation to Jake, not the real timer.
- **Source severed vs retained:** once a consequence is sufficiently established, severing its continuing dependency on Phill can leave it committed and waiting. If Phill retains the source relation and the eventual consequence requires his body (e.g. his hand touching Jake), continuity can reconcile his position to satisfy the established contact. This is not universal: authority/Record limits and whether the event is actually separable still matter.
- **Endpoint manipulation:** immediate attacks can have their terminal impact relocated/mirrored independently of the visible limb path; timing can vary over at least 0–1s in demonstrated sparring. A fake delayed tell can be produced by severing/removing the final impact so the visible action remains but no stored consequence follows.
- **Returned responses:** Phill demonstrated catching real downstream consequences generated by Jake's strikes/blocks, severing their effect on Phill where valid, and repurposing the already-generated result onto Jake. This remains grounded in `[Desolation of Connection]` plus `[The Hunt Takes What Is Returned]`; it is not a newly named separate skill.
- **Temporal-stasis experiments with Aeon:** a state event (`Phill is there`) matured while Phill alone was in stasis and relocated the still-frozen Phill without breaking stasis. A process event (`Phill takes three steps`) matured but could not execute while Phill was frozen; it remained overdue and executed normally when temporal progression resumed. Freezing the operative event structure paused its countdown. Freezing only the destination did not prevent a matured state event from relocating Phill into the frozen region, after which the local stasis applied to him.
- **Precognition cross-test:** `[Precognative Analysis]` delivered a concrete 15-second result including Aeon's later stasis intervention. Aeon deliberately tried to make that result false within bounded safety constraints; the delivered result remained true. This empirically reinforces the existing rule that temporal manipulation is downstream inside the realized history and that prediction supplies information rather than choice-authority or compulsion.
''')

# Character Bible currentization.
append_once(ALT / '01_Character_Bible.md', f'## Live Character Currentization — {SYNC}', f'''## Live Character Currentization — {SYNC}

**Phill:** 512 cognitive threads are stable; one can now carry Valdemar-level live combat information burden after the latest depth/compression training. Phill explicitly says fighting itself is now enjoyable/cathartic rather than a constant cognitive drain. He continues to preserve uncertainty and knowledge boundaries. His live causal experimentation culminated in Transcendent `[Stride Through Cause and Connection]`. Phill explicitly calls Jake his **brother** and distinguishes concern from disappointment: Jake can confuse him, disagree, or make choices Phill thinks are dumb, but those choices belong to Jake; Phill does not treat disagreement as authority to judge/control him.

**Jake:** remains Phill's chosen-family brother and adapts rapidly to causal-combat problems. Once he recognized Phill could repurpose generated defensive/offensive consequences, he reduced clean contact/force where possible and shifted toward defending what consequence actually became true rather than trusting visible attack tells. Phill intends to train him against causal attacks. Jake remains canonically an **exceptional alchemist**. His private media consent remains narrow: the butt-wiggle clip was authorized for Artemis privately only, not public/group projection.

**Aeon Clok:** Phill's patron/friend/technical collaborator is now directly informed of and has experimentally examined the new causal technique/evolution. Aeon teaches the explicit distinction that temporal authority changes a process's temporal progression while Phill's causal work changes relationships between action/event/consequence; time magic is not an exemption from causality. Their bounded stasis experiments established the current state-vs-process and event-clock findings recorded in File 02/File 07. Aeon continues to insist on bounded, stable, reversible tests rather than claiming rule-free time authority.

**Valdemar:** the trainer/student mentorship with Phill remains explicit and non-familial despite adoption jokes. The consensual tickle challenge became actual group play; Phill and Jake used highly synchronized teamwork against Valdemar for several minutes. No System teamwork skill or formal tickle-title record was created.

**Villy:** remains an expert alchemy mentor and social participant. Phill's private Eve-observed emotional-impression boundary remains unchanged: Phill will not raise it unless Villy initiates.

**Mira / Art / Goddess Artemis:** ALT continues to treat all three as Phill's girlfriends, each having explicitly reciprocated his love. They did not witness the original Valdemar training/Jake fight, only later debrief/replay. Artemis retains the privately shared Jake media under its established consent boundary. Phill and Artemis also shared a consensual kiss during the causal-technique experimentation; no relationship category changed.
''')

# Relationship authority.
append_once(ALT / '03_Relationship_Map.md', f'## Live Relationship Merge — {SYNC}', f'''## Live Relationship Merge — {SYNC}
- **Phill ↔ Jake:** explicitly chosen-family **brothers**. Phill states that Jake does not disappoint him: Phill may be concerned, confused, disagree, or think a choice dumb, but Jake's choices are Jake's to make and are not Phill's to judge/control. Their relationship includes competitive violence/training as an affectionate shared language, but this does not erase autonomy or consent. Phill has committed to training Jake to defend against causal attacks.
- **Phill ↔ Aeon Clok:** non-subordinate Chosen/patron relationship continues as genuine friendship and technical collaboration. The latest collaboration centers on causality versus temporal authority, with Aeon willingly running bounded/reversible stasis experiments rather than asserting patronal control.
- **Phill ↔ Mira / Art / Goddess Artemis:** all three remain explicit girlfriends in ALT; all three explicitly reciprocated `I love all of you`. The later causal-technique kiss with Artemis is ordinary consensual affection within that established relationship, not a new category.
- **Artemis ↔ Jake / media privacy:** secure romance unchanged. Artemis possesses the privately authorized Jake butt-wiggle clip and earlier happy/recovering image; the clip's permission was private-to-Artemis only and did not authorize public/group projection.
- **Phill ↔ Villy:** friendship/privacy boundary unchanged: Phill will not raise the private Eve-observed emotional impression unless Villy initiates.
- **Phill ↔ Valdemar:** clear trainer/student mentorship and friendship; any “adopted” phrasing remains joking/non-literal.
''')

# Timeline authority.
append_once(ALT / '04_Timeline.md', f'## Live continuation — {SYNC}', f'''## Live continuation — {SYNC}
- After the completed Valdemar replay/debrief, the group continued social teasing. Phill used an old inn selfie in the Coalition Vex chat to pretend he was elsewhere while physically hidden under Art, then used relational movement/remote perspective to deepen the prank. A shadow shell briefly preserved Art's tactile expectation while Phill appeared roughly twenty meters away and confronted Jake as part of the joke. Art explicitly confirmed Jake had not crossed a line; no real conflict resulted.
- The previously consented tickle challenge actually began. Phill tickled Jake; Jake retaliated; Phill rolled/propelled Jake into Valdemar, and Valdemar joined. Phill later traversed out of Valdemar's shadow and tickled him from behind while Jake joined. After roughly five minutes Valdemar was on his back laughing/panting and Phill/Jake were sitting together breathing. No injury or formal historical tickle-title result was established.
- Phill and Jake described their synchronization as hostile/competitive teamwork: if an enemy punishes coordination, they can make killing it a competition, with the loser buying drinks. This was demonstrated social/combat teamwork, not a named System skill.
- Phill began a causal-combat research sequence by asking how to “punch tomorrow.” He learned to hold a generated downstream strike consequence unresolved, delay it, relocate its terminal impact, and sever himself from an established consequence so it later resolves without a fist/projectile crossing the intervening space. Valdemar received the first 10-second delayed right hook and later a 3-second finger flick.
- Phill preloaded a known attack sequence against Jake with a 30-second delay. Jake could defend the arriving consequences but could not punish the original commitment in real time because the body/action had occurred thirty seconds earlier. Relational attachment to Jake meant simple movement away from the original spatial line did not invalidate the consequence.
- Phill secretly established a **hard open-hand slap attached to Jake's face for 17h16m later**, then severed himself from it. It remains outstanding. Phill later told Jake “24 hours and 1 second” as deliberate misinformation; that spoken value is not the true timer.
- Phill demonstrated a harmless causal feint by performing a strike and severing/removing its final impact, making the visible motion look like a delayed attack while leaving no stored consequence. He then sparred Jake using immediate mirrored/relocated endpoints and 0–1s variable timing. A separate cognitive thread could choose where an impact landed so Phill's main conscious expression did not reveal the variable, while the result still entered his instinctive information architecture for response.
- Phill also caught real downstream results generated by Jake's strikes/blocks, severed their effect on Phill where valid, and repositioned the already-generated consequence onto Jake. Jake adapted by reducing contact/force that gave Phill usable consequences and by focusing on what consequence actually became true rather than trusting visible attack motion.
- Phill explicitly promised to train Jake to defend against causal attacks so that a future temporal/causal specialist cannot rely on unfamiliarity. No completed mastery was claimed.
- Phill used Jake's private-auditory bell during the experiments. A preloaded five-second light attack to Jake's arm resolved during the first bell drill. After exploiting delayed contact, Jake revised the standing win condition: after the bell, Phill's **currently attached real hand** must make direct physical contact with Jake's present body within ten seconds, from an action initiated after the bell; stored/pre-bell/delayed substitute contact, constructs/borrowed hands do not itself satisfy the win. Jake may still win by physically touching Phill first; neither within ten seconds is a draw. Ordinary movement/feints/causal techniques remain allowed if the final winning condition is real hand contact.
- Phill immediately tested the revised rule: after the bell he leapt backward, created a two-second retained-source contact event attached to Jake's arm, and did **not** sever the source. When contact became due, continuity reconciled Phill to the endpoint and his actual hand physically touched Jake. Jake accepted the rules outcome and chose to learn to defend against the technique rather than rewrite again.
- Phill then used a retained-source one-second lip-motion event during a consensual kiss with Artemis, producing only a tiny continuity correction because he was already nearly at the required endpoint.
- Phill used the same principle on a step routed to the other end of his genuine connection with Aeon. The System issued a skill evolution: Divine `[Stride Along the Paths Between]` → Transcendent `[Stride Through Cause and Connection]`. The evolved skill generalizes connection traversal to valid event/consequence routing while preserving the standing “path is not permission” limits.
- Phill demonstrated the Jake experiments to Aeon. Aeon questioned what was actually preserved, the difference between historical origin and continuing dependency, failure under superior obstruction, intermediate consequences, long-delay cost, and event/process boundaries. Phill successfully separated punch impact from recoil in a controlled test; he declined to cut more tightly knotted sound/vibration structures he could not yet cleanly understand. He disclosed the still-pending 17h16m Jake slap and the false 24h1s statement.
- Aeon taught the explicit distinction between causal connection manipulation and time magic: Phill changes relationships/endpoints/timing between events and consequences; temporal authority changes how a process progresses through time. Time magic remains inside causality rather than bypassing it, and later temporal manipulation is part of the same realized history read by `[Precognative Analysis]`.
- Bounded stasis experiments followed. A delayed **location/state** event matured while Phill alone was in stasis and relocated the still-frozen Phill without breaking stasis. A delayed **three-step process** matured during stasis but could not execute; it remained overdue and completed normally when stasis ended.
- Phill then used `[Precognative Analysis]` for a 15-second self-referential test while Aeon committed to trying to falsify any concrete prediction with safe temporal manipulation. The delivered future stated that Phill would end three steps forward, experience under one subjective second during the movement, and that Aeon would believe he had prevented movement for over fourteen external seconds. Aeon held Phill in stasis accordingly; all delivered facts remained true. The result reinforced that precognition is information, not compulsion or authority over Aeon's/Phill's choices.
- Whole-region stasis including the operative causal event paused the event's countdown; when released it resumed from the same remaining delay. Splitting the field showed that freezing Phill plus the operative structure while leaving the destination outside still paused maturity, while freezing the destination but leaving the operative source/event outside allowed the state event to mature and relocate Phill into the frozen region; the local stasis then applied to him.
- Current endpoint: Phill and Aeon are at Aeon's unnamed current location, preparing the **next temporal-rate/dilation suite**. Aeon proposed comparing normal control, Phill accelerated, event accelerated, event slowed, fast-event/slow-target, slow-event/fast-target, then repeating selected cases with movement processes. Phill answered, “Then let's go.” No dilation run has begun yet.
''')

# Open/resolved thread authority.
append_once(ALT / '05_Open_Threads_and_Unfinished_Business.md', f'## Live Open Threads — {SYNC}', f'''## Live Open Threads — {SYNC}
- **Temporal-rate/dilation experiment — immediate next beat:** Phill and Aeon have finished the first bounded stasis/split-frame tests and are ready to begin the proposed rate suite (control; Phill fast/event normal; event fast; event slow; event fast/target slow; event slow/target fast; then movement-process variants). No run in this suite has started yet.
- **Outstanding Jake slap:** a hard open-hand consequence remains scheduled for **17h16m after its creation**, attached to Jake's face and severed from Phill. Jake was deliberately told “24h1s”; do not replace the real timer with the misinformation. The slap has not yet resolved.
- **Causal-defense training for Jake:** Phill intends to keep training Jake to defend against delayed/relocated/returned causal attacks. Jake already adapted by reducing reusable force/contact and by tracking consequences rather than visible attack tells; no completed mastery is established.
- **Failure/limit research:** still unresolved are the cost curve of long delay; failure under superior spatial/Record/temporal obstruction; what happens when retained-source continuity cannot reconcile Phill; and how temporal **rate** rather than stasis interacts with state/process events.
- **Desolation-compatible restorative architecture / poison work:** remains open from CP007; ordinary restoratives can still function, but active throughput disrupts delivery architecture and untargeted Desolation is not universal detox.
- **Villy privacy boundary:** Phill will not raise the private Eve-observed emotional impression again unless Villy initiates.
- **Other prior plans remain open:** proper Phill↔Artemis hunt wager; Phill+Jake vs full-strength Artemis challenge; Valdemar's escalating messy-objective curriculum; deeper Villy/Jake alchemy; contingent future Phill/Jake Order compound.
''')
append_once(ALT / '06_Resolved_Threads.md', f'## Live Resolutions / Settled Immediate Beats — {SYNC}', f'''## Live Resolutions / Settled Immediate Beats — {SYNC}
- The immediate post-replay **tickle challenge is no longer an unstarted setup**. Consent was checked, play occurred, and the scene moved on without injury or a formal historical win/title ledger. Preserve Phill's earlier “Jake is undefeated” wording as challenge framing rather than inventing prior quantified matches.
- The immediate **Jake bell loophole dispute** was settled in-scene by revising the touch win condition to require Phill's currently attached real hand making physical contact after the bell from an action initiated after the bell. Phill then satisfied that revised condition via retained-source continuity. Jake chose adaptation/training rather than another rewrite.
- The question whether stasis automatically invalidates Phill's delayed causality now has a bounded empirical answer for tested cases: state relocation can resolve while Phill is frozen; process execution can mature and wait; freezing the operative causal structure pauses its clock. These are demonstrated cases, not universal authority over all temporal effects.
''')

# Rules/mechanics authority.
append_once(ALT / '07_Rules_and_System_Mechanics.md', f'## Live Mechanics — {SYNC}', f'''## Live Mechanics — {SYNC}

### Jake bell — revised standing touch condition
- Jake's bell remains bearer Phill / private-auditory listener Jake; Phill can toggle it through the bond, and standing consent remains revocable with the existing exclusions for private conversations, sleep, bathing, important alchemy and dangerous sudden-reaction contexts.
- When the bell rings, the normal challenge window is **10 seconds**.
- Phill's win condition is now: after the bell, one of Phill's **currently attached actual hands** must make direct physical contact with Jake's **currently present body**, and the action that produces the winning contact must be initiated after the bell.
- A pre-bell stored contact resolving afterward does not count. A delayed/redirected consequence that substitutes for actual hand contact does not count by itself. Constructs, borrowed hands, shadow hands, past/future/philosophical stand-ins do not count.
- Movement skills, feints and causal techniques remain allowed; a causal technique may still win if it actually reconciles Phill's real hand into physical contact during the window.
- Jake retains the counter-condition: if Jake physically touches Phill first, Jake wins. Neither contact within ten seconds is a draw. Existing Vex-Coin/payment terms are otherwise unchanged unless separately renegotiated.

### `[Stride Through Cause and Connection]` — Transcendent live evolution
- Evolved from Divine `[Stride Along the Paths Between]` after Phill routed the **completion/result of a step** through his genuine connection to Aeon rather than merely traversing himself along the connection.
- Genuine relational paths remain valid and “a path is not permission” remains controlling. The evolution additionally recognizes sufficiently established causal/event relationships for Phill's own generated actions, movements, forces and consequences.
- **Demonstrated:** a downstream consequence may be delayed after generation; its terminal endpoint may be relocated/mirrored; a sufficiently established consequence can remain committed after its continuing dependency on Phill is severed; with source retained, continuity can relocate/reconcile Phill to satisfy an already-established required contact.
- **Not granted:** creation of nonexistent force/action/consequence; blanket authority over another person's agency; unrestricted time travel; automatic defeat of superior Records/spatial/temporal authority; traversal of a connection that is not real/reachable/understood; rescue from harmful output generated before any separable downstream consequence exists.
- A harmless false tell can be made by preserving the visible strike action while severing/removing its final impact, leaving no stored attack behind.
- Current causal-combat use can vary demonstrated impact delay over at least 0–1s and can use an independent cognitive thread to select endpoint variables without main-conscious expression leaking the choice; this does not create extra knowledge or raw cognition.

### Returned-response interaction
- `[Desolation of Connection]` plus `[The Hunt Takes What Is Returned]` can, where the actual relationships are perceived/understood and authority is sufficient, preserve and repurpose real consequences generated by an opponent's meaningful response to the Hunt.
- Current Jake tests include redirecting the downstream result of strikes/blocks away from Phill and onto Jake. The opponent's action/agency still occurs; Phill is manipulating the separable consequence, not retroactively deleting the decision/action that generated it.

### Causality versus temporal authority — Aeon teaching + bounded tests
- **Character-knowledge established for Phill:** Aeon explicitly teaches that “time magic” is not a privileged exemption from causality. Temporal authority acts on how a process progresses through time; Phill's causal work acts on relationships between events/actions/consequences. Similar visible outcomes can therefore have different mechanisms, counters and failure modes.
- Later temporal manipulation is still part of the realized causal history. It does not sit outside `[Precognative Analysis]` merely because it is temporal.
- **State vs process under stasis:** a matured state event (`Phill is there`) can relocate a temporally arrested Phill without requiring internal temporal progression; the stasis can remain intact during relocation. A matured process (`Phill takes three steps`) cannot execute while Phill has zero temporal progression in the tested setup, but can remain overdue and execute once temporal availability returns.
- **Event clock:** freezing Phill alone does not pause a delayed event if the operative causal structure remains outside the stasis. Freezing the operative event structure pauses its countdown. This is evidence against the tested delay being indexed simply to Phill's subjective time or to a proven universal absolute clock.
- **Endpoint split:** the destination's own temporal progression is not required for a tested state event to mature. With destination frozen but operative event/source outside, the state event matured and relocated Phill into the frozen region; the local temporal condition then applied to him.
- **Precognition cross-test:** a concrete delivered `[Precognative Analysis]` result remained true while Aeon deliberately used safe stasis to try to falsify it. This demonstrates information consistency, not prediction-as-force: the prediction did not override Aeon's authority, and Aeon's stasis did not make delivered information false. Had a different intervention actually been realized, the skill would have needed to deliver a different true result or no result under its existing rules.
- **Still hypotheses / next tests:** temporal dilation/rate scaling of the operative event clock; mixed source/target rates for state versus movement processes; failure under stronger obstruction; long-delay cost/storage substrate. Do not promote Aeon's expectations for these unrun tests into established mechanics.
''')

# Retcon/correction authority.
append_once(ALT / '08_Retcons_and_Corrections.md', f'## Live Corrections / Supersession — {SYNC}', f'''## Live Corrections / Supersession — {SYNC}
- **Jake alchemy correction:** any ALT-generated wording implying Jake is not an exceptional alchemist is superseded. Jake is canonically an **exceptional alchemist** and acted as expert peer/co-instructor during the Villy session.
- **RC-21 historical scope clarified:** the prior ruling that `[Stride Along the Paths Between]` is **Divine** remains authoritative for the historical Chapter-37/47/51/52a discrepancy and keeps the old Sacred `[Stride Through Connected Paths]` notification non-canon. It does **not** block the later, distinct live ALT System evolution established after Floor 100: Divine `[Stride Along the Paths Between]` legitimately evolved to Transcendent `[Stride Through Cause and Connection]` during the Phill/Aeon causal experiment. Current ALT mechanics use the Transcendent skill; the historical Sacred retcon remains non-canon.
- **Jake slap timing:** Phill's later spoken “24 hours and 1 second” was deliberate misinformation. The actual stored/severed slap timer established by his action is **17 hours 16 minutes from creation** unless later explicitly changed.
''')

append_once(ALT / '10_World_Glossary.md', f'## Live Glossary Additions — {SYNC}', f'''## Live Glossary Additions — {SYNC}
- **[Stride Through Cause and Connection] (Transcendent):** Phill's live ALT evolution of Divine `[Stride Along the Paths Between]`. Genuine connections remain paths, but sufficiently established self-generated event/consequence relationships can also be routed/deferred/relocated within the demonstrated limits. “A path is still not permission.”
- **Causal delay / overdue event (current research language):** Phill's technique can make a generated downstream consequence become eligible to resolve later. A process event that matures while temporal execution is unavailable can remain committed/overdue rather than automatically failing in the tested stasis case.
- **Causal feint (current research language):** visible action preserved while its final impact is severed/removed, allowing the setup to resemble a delayed attack without leaving a stored consequence.
''')

# Dedicated mirrors after higher-authority files.
inject_current_status(ALT / 'character_sheets/Phill_Character_Sheet.md', [
    'Mechanics now follow File 02: 512 stable cognitive threads; one thread can carry Valdemar-level live combat information burden; confirmed Transcendence count 9 after Divine [Stride Along the Paths Between] evolved to Transcendent [Stride Through Cause and Connection].',
    'Phill now genuinely enjoys fighting and calls it cathartic rather than a constant cognitive drain.',
    'Phill explicitly calls Jake his brother and frames autonomy as concern without ownership/judgment: Jake may disagree or make choices Phill thinks are dumb; those choices remain Jake’s.',
    'Current scene is with Aeon in bounded causal/temporal research; next planned step is the unrun temporal-rate/dilation suite. The real 17h16m delayed slap on Jake remains outstanding.'
])
inject_current_status(ALT / 'character_sheets/Jake_Thayne_Character_Sheet.md', [
    'Canon correction: Jake is an exceptional alchemist and recently functioned as expert peer/co-instructor under Villy.',
    'Phill explicitly identifies Jake as his brother/chosen family. During causal-combat testing Jake adapted after the first clear returned consequence by reducing reusable force/contact where possible and tracking what consequence actually became true.',
    'Phill intends to train Jake against causal attacks; this is active training intent, not completed immunity/mastery.',
    'Private media boundary: the potion-success butt-wiggle clip was authorized for Artemis privately only, not public/group projection; 83 concentration-quirk observations and 47 photos are social observations, not mechanics.',
    'Jake bell touch drill now uses the revised real-hand condition recorded in File 07.'
])
inject_current_status(ALT / 'character_sheets/Aeon_Clok_Character_Sheet.md', [
    'Aeon has directly examined Phill’s new causal-event routing and the evolution to [Stride Through Cause and Connection].',
    'He explicitly taught Phill that temporal authority changes temporal progression rather than bypassing causality, and that later time manipulation remains part of realized causal history.',
    'Aeon and Phill completed bounded/reversible stasis tests separating state resolution, process execution, event-clock progression and endpoint temporal availability. Current next test is temporal dilation/rate, not yet run.',
    'Their relationship remains non-subordinate patron/Chosen friendship and technical collaboration.'
])
inject_current_status(ALT / 'character_sheets/Valdemar_Character_Sheet.md', [
    'Mentorship with Phill is now clear trainer/student friendship; adoption jokes remain non-literal.',
    'Valdemar’s depth/compression training helped Phill reach one-thread handling of his live combat information burden and continues under the standing cost/dependency/simpler-answer critique.',
    'The later tickle challenge became consensual play with Phill/Jake using strong synchronized teamwork; no formal title/system mechanic resulted.'
])
inject_current_status(ALT / 'character_sheets/Villy_Character_Sheet.md', [
    'Villy recently led first-principles Desolation/restorative/poison experiments with Jake functioning as expert peer/co-instructor.',
    'Phill privately disclosed an unintended Eve/Nevermore-observed emotional impression, promised not to raise it unless Villy initiates, and Villy accepted that boundary without explaining the private history.'
])
inject_current_status(ALT / 'character_sheets/Nevermore_Eve_Character_Sheet.md', [
    'Phill explicitly clarified that “Eve” and “Nevermore” always refer to one continuous person/all of her, not avatar versus dungeon; Eve confirmed the same understanding.',
    'A quiet low-information mutual background weave remains available without forcing an overwhelming information flood.'
])
inject_current_status(ALT / 'character_sheets/Goddess_Artemis_Character_Sheet.md', [
    'ALT relationship status remains secure girlfriend of both Jake and Phill in their separate relationships; she explicitly reciprocated Phill’s “I love all of you.”',
    'She did not witness the original Valdemar training/Jake fight, learning it later through debrief/replay.',
    'She keeps the Jake potion-success clip under its explicit private-to-Artemis consent boundary; no public projection permission exists.',
    'Phill and Artemis shared a consensual kiss during the later causal-technique experiments; no relationship category changed.'
])
inject_current_status(ALT / 'character_sheets/Art_Character_Sheet.md', [
    'ALT relationship status remains Phill’s explicit girlfriend; she reciprocated Phill’s “I love all of you.”',
    'She did not witness the original Valdemar training/Jake fight, learning it later through debrief/replay.',
    'She participated in the post-replay cuddle/social prank sequence; no new standing consent or relationship category was created.'
])

# Character sheet index currentization.
idxp = ALT / 'character_sheets/00_Character_Sheets_INDEX.md'
idx = read(idxp)
idx = re.sub(r'\*\*Currentized through:\*\*[^\n]*', f'**Currentized through:** {CP} / {SYNC} (safe canon merged; transcript provenance repairs remain PENDING).', idx, count=1)
write(idxp, idx)

# Ledger: mark safe prior deltas merged, preserve coverage repair, append CP009 + sync receipt.
ledger = ALT / '11_LIVE_SESSION_LEDGER.md'
l = read(ledger)
l = l.replace('- Last checkpoint ID: `ALT-CP-20261007-008`', f'- Last checkpoint ID: `{CP}`', 1)
l = l.replace('- Last successful sync ID: `ALT-SYNC-20261006-006`', f'- Last successful sync ID: `{SYNC}`', 1)
l = l.replace('- Last sync attempt: `ALT-SYNC-20261006-006 — COMPLETE / SOURCE VERIFIED`', f'- Last sync attempt: `{SYNC} — COMPLETE FOR SAFE CANON / TRANSCRIPT COVERAGE REPAIRS PENDING`', 1)
l = l.replace('- Next checkpoint sequence: `009`', '- Next checkpoint sequence: `010`', 1)
l = l.replace('- Pending ALT checkpoints: `2`', '- Pending ALT checkpoints: `0`', 1)
l = l.replace('- Pending coverage-repair items: `1`', '- Pending coverage-repair items: `2`', 1)
l = l.replace('**Status:** `PENDING / SOURCE VERIFIED`', f'**Status:** `MERGED / SOURCE VERIFIED — {SYNC}`', 1)
l = l.replace('**Status:** `PENDING / SOURCE UNVERIFIED`', f'**Status:** `MERGED / SOURCE UNVERIFIED — SAFE DELTAS MERGED BY {SYNC}; PROVENANCE REPAIR REMAINS PENDING`', 1)
cp009 = f'''### {CP} — post-CP008 social/causal combat / Stride evolution / Aeon temporal research
**Date:** 2026-10-07  
**Status:** `MERGED / SOURCE PARTIAL — SAFE DELTAS MERGED BY {SYNC}`  
**Write scope:** ALT only. MAIN is not a write target.

#### Source coverage receipt
- Source type: current open ChatGPT continuation after CP008.
- The conversation was context-compacted before this maintenance turn. Exact full visible text/stable message IDs for the pre-compaction span are not available to the persistence backend.
- A new active transcript segment records an explicit `GAP / DO NOT RECONSTRUCT` instead of fabricating literal text.
- Safe canon facts are preserved from the active-session continuity record and user-established actions/corrections; exact missing prose remains a provenance gap tracked separately as `ALT-COVERAGE-REPAIR-20261007-002`.

#### Durable deltas
- The post-replay Coalition-photo prank, consensual tickle play, and Phill/Jake synchronized “hostile teamwork” occurred; no real Art/Jake conflict, no injury, and no named teamwork skill resulted.
- Phill developed delayed/relocated causal attacks, causal feints, mirrored endpoints, 0–1s variable timing, independent-thread endpoint selection, and repurposing of Jake-generated strike/block consequences within existing Desolation/Returned-Hunt authority limits.
- Outstanding committed event: hard open-hand slap attached to Jake's face for **17h16m** from creation. The later “24h1s” statement to Jake was deliberate misinformation.
- Jake bell challenge wording was revised to require Phill's currently attached actual hand physically touching Jake after the bell from an action initiated after the bell; Jake may still tag Phill first, and neither within 10 seconds is a draw. Phill then satisfied the revised condition by retaining the source relation of a two-second contact event so continuity reconciled his real hand to Jake.
- Phill used retained-source event routing during a consensual kiss with Artemis, then routed the result of a step to Aeon through their genuine connection.
- **System evolution:** `[Stride Along the Paths Between] — Divine` → `[Stride Through Cause and Connection] — Transcendent`. Confirmed Transcendence count becomes **9**. No level/attribute/title/equipment/profession change.
- Phill demonstrated the causal work to Aeon; Aeon and Phill then distinguished causal routing from temporal authority and ran bounded stasis experiments.
- State event under Phill-only stasis: event matured and relocated still-frozen Phill without breaking stasis.
- Process event under Phill-only stasis: event matured, remained overdue while execution lacked temporal progression, then executed normally on release.
- `[Precognative Analysis]` delivered a concrete 15-second future that incorporated Aeon's deliberate attempt to falsify it with safe stasis; delivered facts remained true, reinforcing information-not-authority and temporal manipulation as downstream realized history.
- Whole-region stasis including the operative event paused its countdown. Split tests showed destination time is not the maturity clock for the tested state event: freezing source+event pauses it; freezing only destination does not stop maturity, and Phill can resolve into the frozen region then inherit its stasis.
- Phill explicitly calls Jake his brother and rejects ownership/judgment framing: he can be concerned, confused or disagree, but Jake's choices are Jake's.

#### Exact current endpoint
Phill is with Aeon at Aeon's currently unnamed location after the bounded stasis/split-frame experiments. Aeon proposed the next **temporal-rate/dilation** suite: normal control; Phill accelerated/event normal; event accelerated; event slowed; fast event/slow target; slow event/fast target; then selected movement-process variants. Phill answered: `Then let's go.` **No dilation run has begun.**

---

### ALT-COVERAGE-REPAIR-20261007-002 — CP008→CP009 compacted-chat literal transcript gap
**Date:** 2026-10-07  
**Status:** `PENDING / COVERAGE REPAIR`  
**Scope:** transcript provenance only; no independent story delta.

The pre-compaction visible chat after CP008 is not fully available as literal text/stable IDs to the persistence backend. `12_LIVE_RAW_TRANSCRIPT_PART2.md` preserves an explicit GAP rather than reconstruction. Safe story/mechanical deltas were merged under {SYNC}; this repair remains PENDING until an exact ordered export becomes available or Phill explicitly accepts the gap as unrecoverable.

---

### {SYNC}
**Date:** 2026-10-07  
**Status:** `COMPLETE FOR SAFE CANON / VERIFIED TARGETS; COVERAGE REPAIRS PENDING`  
**Checkpoint range:** `ALT-CP-20261007-007` → `{CP}`.

#### Merge result
- CP007 safe deltas merged from source-verified import evidence.
- CP008 safe deltas merged with its source-boundary ambiguity preserved under `ALT-COVERAGE-REPAIR-20261007-001`.
- CP009 safe deltas merged with the compacted-chat literal gap preserved under `ALT-COVERAGE-REPAIR-20261007-002`.
- Higher-authority files updated before dedicated character mirrors.
- No uncertain transcript text was reconstructed.
- MAIN received no story/canon write.

#### Updated authoritative targets
`00_CURRENT_STATE.md`, `01_Character_Bible.md`, `02_Phill_Stat_Sheet.md`, `03_Relationship_Map.md`, `04_Timeline.md`, `05_Open_Threads_and_Unfinished_Business.md`, `06_Resolved_Threads.md`, `07_Rules_and_System_Mechanics.md`, `08_Retcons_and_Corrections.md`, `10_World_Glossary.md`, relevant `character_sheets/`, branch transcript routing and the new active transcript segment.

---
'''
anchor = '<<ALT_LEDGER_APPEND_ANCHOR>>'
if CP not in l:
    if anchor not in l:
        raise RuntimeError('ledger append anchor missing')
    l = l.replace(anchor, cp009 + '\n' + anchor, 1)
write(ledger, l)

# Current save state is a cache; replace with exact merged present state.
current = f'''# ALT — 00_CURRENT_STATE

**BRANCH GUARD:** ALT persistent canon only. Never use this file to update MAIN.

## Save Metadata
- Branch ID: **ALT**.
- Parent fork: MAIN `CP-20261002-004 / SYNC-20261002-003`.
- Last checkpoint ID: **{CP}**.
- Last fully merged safe-canon sync ID: **{SYNC}**.
- CP007: **MERGED / SOURCE VERIFIED**.
- CP008: **MERGED / SOURCE UNVERIFIED** for safe deltas; boundary provenance repair remains PENDING.
- CP009: **MERGED / SOURCE PARTIAL** for safe deltas; literal compacted-chat transcript repair remains PENDING.
- Pending ALT checkpoints: **0**.
- Pending coverage-repair items: **2** (`ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`).
- De-duplication guard remains: the Phill/Jake messy-objective fight is one event and Valdemar's replay is one later replay; overlapping source prose never creates duplicate fights/knockouts/replays.

## Exact Current Scene
- Nevermore Floor 100 remains complete; the group had remained voluntarily inside after completion.
- Phill has since left the immediate group scene through his genuine connection to **Aeon Clok** and is currently with Aeon at the other end of that connection. **The exact physical location was not named in-session; do not invent it.**
- Mira, Art, Goddess Artemis, Jake, Villy and Valdemar were left together at the prior Nevermore social area; no later movement for them has been established.
- Phill and Aeon have completed a series of bounded causality/temporal-stasis experiments and are preparing the next **temporal-rate/dilation** suite.
- Exact endpoint: Aeon proposed runs comparing normal control, Phill accelerated/event normal, event accelerated, event slowed, fast-event/slow-target, slow-event/fast-target, then movement-process variants. Phill answered: **`Then let's go.`** No dilation run has begun.
- Session-local presentation remains `/pov Phill`; POV is not story canon.

## Phill — Current Mechanical State
- Race/Class/Profession levels and native attributes remain unchanged from File 02; no new level, attribute, title, equipment or profession change occurred in CP007–CP009.
- **Confirmed Transcendences: 9.** The newest is **`[Stride Through Cause and Connection] — Transcendent`**, evolved live from Divine `[Stride Along the Paths Between]` after Phill routed the resolution of a step through his genuine connection with Aeon.
- `[Stride Through Cause and Connection]` preserves genuine relational traversal and “a path is not permission,” while additionally allowing demonstrated routing/deferment/relocation of sufficiently established self-generated event/consequence relationships within understanding/Record/authority/separability limits.
- **512 distinct cognitive threads are stable** and settle almost effortlessly; above 512 remains usable but increasingly costly. After Valdemar's depth training, one thread can keep up with his live combat information burden where roughly 256 had previously been required merely to track him. State/context handoff between threads is established.
- Phill genuinely enjoys fighting itself and calls it **cathartic**; ordinary fighting no longer requires constant multi-thread conscious supervision.

## Current Causal / Temporal Research
- Demonstrated delayed consequences: action/force generated now can have a genuinely separable downstream consequence held and made eligible later; demonstrated delays range from fractions of a second to an outstanding **17h16m** slap on Jake.
- **Outstanding event:** hard open-hand slap attached to Jake's face, scheduled 17h16m from its creation, severed from Phill. It has **not resolved**. Jake was deliberately told “24h1s”; that is misinformation, not the real timer.
- Terminal impact can be relocated/mirrored independently of visible limb path in demonstrated strikes; 0–1s variable timing and a no-impact causal feint are established.
- With sufficient authority/understanding Phill can repurpose already-generated consequences from Jake's meaningful strikes/blocks without deleting Jake's initiating agency/action; this remains grounded in `[Desolation of Connection]` + `[The Hunt Takes What Is Returned]`.
- **Source severed:** a sufficiently established consequence may persist committed without Phill's continuing dependency. **Source retained:** continuity may reconcile Phill/body position when the established event requires his real body at the endpoint.
- Stasis findings: state relocation can resolve while Phill is frozen; process execution can mature/overdue and wait; freezing the operative causal structure pauses its countdown; freezing only destination does not prevent tested state-event maturity.
- `[Precognative Analysis]` remained concretely true through Aeon's deliberate bounded attempt to falsify a delivered 15-second prediction using stasis. Prediction is information, not compulsion/choice-authority; temporal manipulation remains downstream in realized history.
- **Next unrun question:** temporal rate/dilation rather than stasis — what clock controls maturity when Phill, event and target run at different rates, and how state versus process differs across rate boundaries.

## Jake / Bell / Training
- Phill explicitly identifies Jake as his **brother**. Phill's stance: concern is valid; disappointment-as-ownership/judgment is not. Jake's choices remain Jake's even when Phill disagrees or thinks they are dumb.
- Phill intends to train Jake to defend against causal attacks. Jake has already adapted by reducing clean force/contact that can be repurposed and by tracking actual consequence rather than trusting visible attack tells.
- Jake is canonically an **exceptional alchemist**.
- Jake bell revised touch drill: after the private bell, Phill has 10 seconds to make direct physical contact with Jake using a currently attached real hand, from an action initiated after the bell. Jake may physically tag Phill first; neither = draw. Causal/movement tricks are allowed only insofar as the final condition is real hand contact. Existing exclusions/consent revocability remain.
- Phill demonstrated a retained-source two-second contact event after the bell that reconciled his real hand onto Jake's arm and satisfied the revised condition.

## Social / Relationship Continuity
- ALT continues to treat **Mira, Art and Goddess Artemis as Phill's girlfriends**; all three explicitly reciprocated Phill's `I love all of you`. Artemis remains Jake's secure romantic partner as well.
- Mira, Art and Artemis did **not** witness the original Valdemar training or Phill/Jake fight; they learned it through later debrief/replay.
- The post-replay tickle challenge was consented and actually occurred; no injury, System skill or formal historical title record resulted.
- Jake's alchemy-concentration quirk: 83 observed instances / 47 photos. The potion-success butt-wiggle clip was explicitly authorized **privately to Artemis only**; no public/group projection permission exists.
- Phill's private Villy boundary remains: he will not raise the Eve-observed emotional impression unless Villy initiates.
- Phill↔Eve/Nevermore remains one continuous-person relationship; a quiet low-information background weave remains available.

## Current Open Plans
- Begin the Aeon temporal-rate/dilation experiment suite from the exact endpoint above.
- Continue Jake causal-defense training.
- Observe/resolve the outstanding 17h16m slap naturally; do not substitute the false 24h1s claim.
- Continue Valdemar's messy-objective curriculum; Villy/Jake alchemy; Desolation-compatible restorative and poison/antidote research.
- Proper Phill↔Artemis hunt wager and Phill+Jake vs full-strength Artemis challenge remain open.
- Coverage repairs 001/002 remain provenance-only PENDING items and do not reopen merged safe story facts.

## Exact Resume Point
Phill is with Aeon after the bounded stasis/split-frame experiments. Aeon has just proposed the temporal-rate/dilation test matrix; Phill answered **`Then let's go.`**

Resume **before the first dilation run begins**, waiting for Phill/Aeon's next experimental setup. Do not invent Aeon's exact physical location, do not resolve Jake's 17h16m slap early, and do not convert unrun temporal-rate hypotheses into established mechanics.
'''
write(ALT / '00_CURRENT_STATE.md', current)

# Remove the one-shot workflow and this patch script from the resulting sync commit.
for path in [ROOT / '.github' / 'workflows' / 'alt-sync-20261007.yml', ROOT / '.github' / 'alt_sync_20261007.py']:
    if path.exists():
        path.unlink()
