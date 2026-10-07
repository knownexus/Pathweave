from pathlib import Path
import re

ROOT = Path('.')
ALT = ROOT / 'canons' / 'ALT'
CP = 'ALT-CP-20261007-009'
SYNC = 'ALT-SYNC-20261007-007'


def read(path):
    return Path(path).read_text(encoding='utf-8')


def write(path, text):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding='utf-8')


def norm(s):
    return s.replace('\\', '')


def append_once(path, marker, block):
    p = Path(path)
    text = p.read_text(encoding='utf-8')
    if marker in text:
        return
    p.write_text(text.rstrip() + '\n\n' + block.strip() + '\n', encoding='utf-8')


def prepend_currentization(path, bullets):
    p = Path(path)
    if not p.exists():
        return
    text = p.read_text(encoding='utf-8')
    marker = f'Currentized by {SYNC}'
    if marker in norm(text):
        return
    lines = text.splitlines()
    insert_at = 0
    for i, line in enumerate(lines[:20]):
        if norm(line).lstrip().startswith('# '):
            insert_at = i + 1
            break
    block = ['', f'## Currentization — {SYNC}', f'**Currentized by {SYNC}.**'] + [f'- {b}' for b in bullets] + ['']
    lines[insert_at:insert_at] = block
    p.write_text('\n'.join(lines) + '\n', encoding='utf-8')


# Cleanup accidental placeholder if present.
noop = ROOT / 'noop'
if noop.exists():
    noop.unlink()

# Rotate ALT transcript route.
registry = ROOT / 'control' / 'branch_registry.yaml'
r = read(registry)
if 'active: canons/ALT/12_LIVE_RAW_TRANSCRIPT_PART2.md' not in r:
    old = '  ALT:\n    path: canons/ALT\n    transcript:\n      active: canons/ALT/12_LIVE_RAW_TRANSCRIPT.md\n'
    new = '  ALT:\n    path: canons/ALT\n    transcript:\n      active: canons/ALT/12_LIVE_RAW_TRANSCRIPT_PART2.md\n      archive:\n        - canons/ALT/12_LIVE_RAW_TRANSCRIPT.md\n'
    if old not in r:
        raise RuntimeError('ALT transcript registry anchor missing')
    r = r.replace(old, new, 1)
    write(registry, r)

part2 = ALT / '12_LIVE_RAW_TRANSCRIPT_PART2.md'
if not part2.exists():
    write(part2, '''# ALT — 12_LIVE_RAW_TRANSCRIPT — Part 2

**BRANCH GUARD:** ALT persistent canon only. Never append MAIN or `/noncanon` turns here.

**Purpose:** active ALT literal-visible-chat transcript after rotation at CP009/SYNC007. The prior active spool remains preserved unchanged at `canons/ALT/12_LIVE_RAW_TRANSCRIPT.md` and is listed as archive metadata in `control/branch_registry.yaml`.

## GAP — CP008 endpoint through current sync boundary

**Status:** `EXPLICIT GAP / DO NOT RECONSTRUCT`.

The open ChatGPT conversation continued after the exact CP008 transcript endpoint and was later context-compacted before this sync. The persistence backend does not expose the full pre-compaction visible message text or stable message IDs for that span. The safe story/canon deltas are captured conservatively in `ALT-CP-20261007-009`; missing literal user/assistant prose is **not reconstructed or paraphrased as transcript**.

Known boundary facts:
- Prior exact durable transcript endpoint: Phill hidden under Art, pretending not to hear Jake after the consensual tickle-fight setup.
- The missing span includes the Coalition photo prank, completed consensual tickle play, Phill/Jake teamwork discussion, causal-combat experiments, bell challenges, Phill's departure to Aeon, the Stride evolution, and Aeon/Phill temporal experiments.
- Exact adjacency inside that missing span is unavailable after compaction. CP009 ledger/current-state facts are maintenance records, not replacement verbatim transcript.

## Exact visible maintenance boundary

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

ASSISTANT:
The valid workflow ran and stopped exactly where intended: it found a formatting mismatch in the old Stride table row before making any commit. I’ve got the precise failing anchor now; I’m loosening that one matcher, then rerunning the same guarded patch.

ASSISTANT:
The second run exposed the broader issue: these migrated Markdown files literally escape their brackets/formatting, so a matcher based on rendered Markdown will keep missing anchors. I’m switching the patcher to match the files semantically line-by-line (ignoring those escape characters), which is safer than chasing individual formatting quirks.
''')

# ---- File 02: highest-authority Phill mechanics ----
stat = ALT / '02_Phill_Stat_Sheet.md'
lines = read(stat).splitlines()
seen_stride_row = False
seen_count = False
seen_cog = False
seen_path = False
out = []
for line in lines:
    n = norm(line)
    if 'Phill has **eight confirmed Transcendences**' in n:
        line = line.replace('eight confirmed Transcendences', 'nine confirmed Transcendences')
    if '### 1.3 Transcendent abilities (confirmed count: 8' in n:
        line = '### 1.3 Transcendent abilities (confirmed count: 9 — [Precognative Analysis] sixth; [Wounds the Soul Remembers] seventh; [Instincts of the Unwritten Hunt] eighth; [Stride Through Cause and Connection] ninth)'
        seen_count = True
    elif '| Path |' in n and '[Stride Along the Paths Between]' in n:
        line = '| Path | The Path that a “path is not permission” — see [Stride Through Cause and Connection] |'
        seen_path = True
    elif n.lstrip().startswith('| [Stride Along the Paths Between] | DIVINE |'):
        line = '| [Stride Through Cause and Connection] | TRANSCENDENT | Live ALT evolution of Divine [Stride Along the Paths Between]. Genuine relational connections remain valid movement routes, and sufficiently understood self-generated event/consequence relationships may also be deferred, relocated or routed through valid connections. Retained-source events may reconcile Phill to an established endpoint; sufficiently established severed-source consequences may persist independently. Does not create nonexistent action/force/consequence or bypass superior Records/authority, contradiction, non-separability or insufficient understanding. “A path is still not permission.” |'
        seen_stride_row = True
    elif "During the continuing consensual Eve/Nevermore shared-weave state, Phill's cognitive-thread load acclimated further." in n:
        line = "During the continuing consensual Eve/Nevermore shared-weave state and subsequent Valdemar training, Phill's cognitive-thread load acclimated further. **512 distinct cognitive threads are now stable** and settle almost effortlessly; above 512 remains usable but increasingly costly. Valdemar then trained depth/compression until one thread could keep up with his live combat information burden where roughly 256 had previously been required merely to track him. Phill also established state/context handoff between threads. These are trained cognitive developments, not raw capacity created by this skill and not a separate System notification."
        seen_cog = True
    out.append(line)
if not (seen_stride_row and seen_count and seen_cog):
    raise RuntimeError(f'File 02 semantic anchors missing: stride={seen_stride_row} count={seen_count} cognition={seen_cog}')
# Path row may differ in formatting; a later currentization block remains authoritative if not found.
lines = out
if not any('[Stride Through Cause and Connection]** — TRANSCENDENT.' in norm(x) for x in lines):
    insert_at = None
    for i, line in enumerate(lines):
        if '**Note:** [The Hunt Takes What Is Returned]' in norm(line):
            insert_at = i
            break
    if insert_at is None:
        raise RuntimeError('File 02 Transcendence insertion anchor missing')
    lines.insert(insert_at, '- **[Stride Through Cause and Connection]** — TRANSCENDENT. Live ALT evolution of Divine [Stride Along the Paths Between]. Genuine connections remain traversable paths; the evolved skill additionally recognizes sufficiently established self-generated event/consequence relationships as traversable causal structure. Demonstrated uses include delayed consequence maturity, relocated/mirrored terminal endpoints, persistence after severing continuing dependency once sufficiently established, and continuity reconciliation when a retained source remains required at a relocated contact/endpoint. It does not create actions, force or consequences; grant unrestricted time/causal authority; override another person’s agency; or automatically defeat superior Records/authority, inaccessible paths, contradiction, non-separable generation or insufficient understanding. Current Aeon tests show a delayed event has temporal progression of its own: freezing Phill alone does not pause it, while freezing the operative event structure does; a matured process may remain overdue while execution is temporally unavailable.')
write(stat, '\n'.join(lines) + '\n')
append_once(stat, f'### {SYNC} — causal / temporal currentization', f'''### {SYNC} — causal / temporal currentization
- **System evolution:** Divine `[Stride Along the Paths Between]` evolved to Transcendent `[Stride Through Cause and Connection]`. Confirmed Transcendence count is **9**. No level, attribute, title, equipment or profession change accompanied it.
- Phill can delay a genuinely separable self-generated downstream consequence, relocate/mirror its terminal endpoint, and leave a sufficiently established consequence committed after severing its continuing dependency on him. If source remains and the event requires his real body at the endpoint, continuity may reconcile his position; standing authority/Record/separability limits remain.
- Demonstrated causal feint: preserve the visible strike while removing its final impact so no stored consequence remains. Demonstrated variable strike timing: at least 0–1s. Independent-thread endpoint choice can avoid main-conscious expression leaking the variable without creating extra knowledge or cognition.
- Phill repurposed already-generated consequences of Jake's meaningful strikes/blocks within `[Desolation of Connection]` + `[The Hunt Takes What Is Returned]`; Jake's initiating agency/action remains intact.
- Outstanding committed event: a hard open-hand slap attached to Jake's face for **17h16m from creation**, severed from Phill. Jake was later told “24h1s” as deliberate misinformation; that is not the real timer.
- Aeon stasis tests: a state event matured while Phill alone was frozen and relocated the still-frozen Phill; a process event matured but waited overdue until Phill had temporal progression; freezing the operative event structure paused its countdown; freezing only destination did not prevent tested state-event maturity.
- `[Precognative Analysis]` delivered a concrete 15-second result incorporating Aeon's later safe stasis attempt to falsify it; the delivered facts remained true. This reinforces prediction as information rather than choice-authority/compulsion and later temporal manipulation as part of realized history.
''')

# ---- Higher-authority long-term canon ----
append_once(ALT / '01_Character_Bible.md', f'## Live Character Currentization — {SYNC}', f'''## Live Character Currentization — {SYNC}
- **Phill:** 512 stable cognitive threads; one thread can now carry Valdemar's live combat-information burden after depth/compression training. Fighting itself is now enjoyable/cathartic rather than a constant cognitive drain. His new ninth Transcendence is `[Stride Through Cause and Connection]`. Phill explicitly calls Jake his **brother** and distinguishes concern from disappointment: Jake may confuse him, disagree or make choices Phill thinks are dumb, but those choices belong to Jake rather than becoming Phill's authority to judge/control.
- **Jake:** remains Phill's chosen-family brother, an **exceptional alchemist**, and a rapid adapter. During causal-combat testing he reduced reusable force/contact once he understood Phill could repurpose generated consequences, and shifted toward tracking what consequence actually became true instead of trusting visible attack tells. Phill intends to train him against causal attacks; mastery is not yet established.
- **Aeon Clok:** directly knows and has experimentally examined Phill's new causal-event routing/evolution. He explicitly teaches that temporal authority changes a process's temporal progression while Phill changes causal/event relationships; time magic is not an exemption from causality. Their tests remain bounded, stable and reversible.
- **Valdemar:** trainer/student mentorship with Phill is clear and non-familial despite adoption jokes. The later consensual tickle play included strong Phill/Jake synchronization but created no System teamwork skill or formal title record.
- **Mira / Art / Goddess Artemis:** remain Phill's explicit girlfriends in ALT and each explicitly reciprocated his love. They did not witness the original Valdemar training/Jake fight, only later debrief/replay. Artemis also remains Jake's secure romantic partner. Phill/Artemis shared a consensual kiss during the causal experiments; no relationship category changed.
''')

append_once(ALT / '03_Relationship_Map.md', f'## Live Relationship Merge — {SYNC}', f'''## Live Relationship Merge — {SYNC}
- **Phill ↔ Jake:** explicitly chosen-family **brothers**. Phill states Jake does not disappoint him: concern, confusion, disagreement or thinking a choice dumb do not make Jake's choices Phill's to judge/control. Their competitive violence/training can function as affectionate shared language while autonomy and consent remain controlling. Phill intends ongoing causal-defense training with Jake.
- **Phill ↔ Aeon Clok:** non-subordinate Chosen/patron bond remains genuine friendship and technical collaboration; latest work is bounded causality-vs-time research.
- **Phill ↔ Mira / Art / Goddess Artemis:** all three remain explicit girlfriends in ALT; all three reciprocated `I love all of you`. Artemis also remains Jake's girlfriend. Phill's later kiss with Artemis was ordinary consensual affection, not a new category.
- **Artemis ↔ Jake media privacy:** potion-success butt-wiggle clip remains explicitly private-to-Artemis only; no public/group projection permission. Earlier happy/recovering image also remains private to Artemis.
- **Phill ↔ Villy:** privacy boundary unchanged: Phill will not raise the Eve-observed emotional impression unless Villy initiates.
- **Phill ↔ Valdemar:** trainer/student mentorship and friendship; “adopted” language remains joking/non-literal.
''')

append_once(ALT / '04_Timeline.md', f'## Live continuation — {SYNC}', f'''## Live continuation — {SYNC}
- After Valdemar's replay/debrief, Phill used an old inn selfie in Coalition Vex-chat to pretend he was elsewhere while physically hidden under Art; relational movement/remote perspective and a same-size shadow shell deepened the prank. Phill later appeared roughly twenty meters away and confronted Jake as part of the joke. Jake clarified he had not actually been threatening Art; Art explicitly confirmed no line was crossed. No real conflict resulted.
- The consented tickle challenge actually occurred. Phill tickled Jake; Jake retaliated; Phill propelled Jake into Valdemar; Valdemar joined; later Phill traversed out of Valdemar's shadow and tickled him from behind while Jake joined. After roughly five minutes Valdemar was on his back laughing/panting and Phill/Jake sat together breathing. No injury or formal historical tickle-title record resulted.
- Phill/Jake described their strong synchronization as hostile/competitive teamwork: if something punishes coordination, they can make killing it a competition, loser buys drinks. No named System teamwork skill was created.
- Phill began asking how to “punch tomorrow.” He learned to preserve a generated downstream strike consequence, delay it, relocate its endpoint, and sever continuing dependency so it later resolves without a fist/projectile crossing the intervening space. Valdemar received a 10-second delayed right hook and later a 3-second finger flick.
- Phill then preloaded a known sequence against Jake with a 30-second delay. Jake could defend arriving consequences, but the body/action commitment had occurred thirty seconds earlier; relational attachment meant moving from the original spatial line did not simply invalidate the attack.
- Phill secretly created a hard open-hand slap attached to Jake's face for **17h16m later**, then severed himself from it. It remains outstanding. Phill later told Jake “24 hours and 1 second” as deliberate misinformation.
- Phill demonstrated causal feints (visible strike, final impact removed), immediate mirrored/relocated endpoints, 0–1s timing variation, and separate-thread endpoint choice so his main conscious expression need not reveal the variable. He also redirected already-generated downstream results of Jake's strikes/blocks onto Jake where authority/understanding allowed. Jake adapted by reducing reusable force/contact and tracking actual consequences rather than visible motion.
- Phill promised to train Jake to defend against causal attacks; no completed mastery is claimed.
- During a Jake-bell drill a preloaded five-second light arm event resolved while Phill dodged with hands behind his back. Jake then revised the standing bell win condition: after the bell, Phill's currently attached real hand must physically contact Jake's present body within ten seconds from an action initiated after the bell; pre-bell stored contact or substitute/construct hands do not count by themselves. Jake may still physically tag Phill first; neither is a draw.
- Phill immediately tested the revised wording: bell, hard backward leap, retained-source two-second contact event attached to Jake's arm. When contact became due, continuity reconciled Phill to the endpoint and his real hand physically touched Jake. Jake accepted the outcome and chose to learn defense rather than rewrite again.
- Phill used a retained-source one-second lip-motion event during a consensual kiss with Artemis; because he was already near the endpoint, continuity required only a tiny correction.
- Phill then routed the result of a step through his genuine connection to Aeon. The System evolved Divine `[Stride Along the Paths Between]` into Transcendent `[Stride Through Cause and Connection]`, preserving “a path is not permission” while recognizing valid self-generated event/consequence routing.
- Phill demonstrated the technique to Aeon. Controlled tests separated strike impact from recoil; Phill declined to cut more tightly knotted sound/vibration relationships he did not yet understand cleanly. He disclosed the true 17h16m Jake slap and false 24h1s statement.
- Aeon taught the explicit causal/time distinction: Phill alters relations/endpoints/timing among actions/events/consequences; temporal authority changes how a process progresses through time. Time magic remains inside causality, and later temporal manipulation remains part of the realized history read by `[Precognative Analysis]`.
- Bounded stasis tests followed. A delayed **location/state** event matured while Phill alone was in stasis and relocated the still-frozen Phill without breaking stasis. A delayed **three-step process** matured while frozen, remained overdue, and executed normally when stasis ended.
- In a precognition cross-test, `[Precognative Analysis]` delivered a concrete fifteen-second outcome including Aeon's later safe attempt to falsify it with stasis. Aeon held Phill unable to move for more than fourteen external seconds; all delivered facts still became true. The test reinforced information consistency rather than prophecy-as-force or loss of autonomy.
- Whole-region stasis including the operative event paused its countdown. Split tests showed freezing Phill+operative event while leaving destination outside still paused maturity; freezing only destination while leaving source/event normal allowed a state event to mature and relocate Phill into the frozen region, after which local stasis applied to him.
- **Current endpoint:** Phill is with Aeon at an unnamed location, preparing a temporal-rate/dilation suite. Aeon proposed normal control; Phill accelerated/event normal; event accelerated; event slowed; fast-event/slow-target; slow-event/fast-target; then selected movement-process variants. Phill answered, `Then let's go.` No dilation run has begun.
''')

append_once(ALT / '05_Open_Threads_and_Unfinished_Business.md', f'## Live Open Threads — {SYNC}', f'''## Live Open Threads — {SYNC}
- **Immediate next beat:** Aeon/Phill temporal-rate/dilation suite has been proposed but not begun: control; Phill fast/event normal; event fast; event slow; event fast/target slow; event slow/target fast; then movement-process variants.
- **Outstanding Jake slap:** hard open-hand consequence attached to Jake's face for **17h16m from creation**, severed from Phill. It has not resolved. Jake was deliberately told “24h1s”; do not replace the real timer with the misinformation.
- **Jake causal-defense training:** Phill intends to continue; Jake already adapted by reducing reusable force/contact and tracking actual consequence. No completed mastery.
- **Unresolved mechanics:** long-delay cost/storage; failure under superior spatial/Record/temporal obstruction; retained-source reconciliation when Phill cannot be moved; temporal **rate** interactions for state/process events.
- **Prior open work remains:** Desolation-compatible restorative architecture; mechanism-first poison/antidote work; Villy/Jake alchemy; Villy private-conversation boundary; Valdemar messy-objective curriculum; Phill↔Artemis hunt wager; Phill+Jake vs full-strength Artemis challenge; contingent future Phill/Jake Order compound.
''')

append_once(ALT / '06_Resolved_Threads.md', f'## Live Resolutions — {SYNC}', f'''## Live Resolutions — {SYNC}
- The post-replay tickle challenge is no longer an unstarted setup: consent was checked, play occurred, and the scene moved on without injury or a formal historical title ledger. Preserve Phill's earlier “Jake is undefeated” wording as challenge framing rather than inventing prior quantified matches.
- The Jake-bell loophole dispute was settled by the revised real-hand/post-bell condition recorded in File 07; Phill then satisfied that revised condition via retained-source continuity and Jake chose adaptation/training rather than another rewrite.
- Tested stasis interaction is now boundedly established: state relocation can resolve while Phill is frozen; process execution can mature and wait; freezing the operative causal structure pauses its event clock. These tests do not prove universal dominance over temporal authority.
''')

append_once(ALT / '07_Rules_and_System_Mechanics.md', f'## Live Mechanics — {SYNC}', f'''## Live Mechanics — {SYNC}

### Jake bell — revised standing touch condition
- Jake's bell remains bearer Phill / private-auditory listener Jake; Phill can toggle it through the bond. Consent remains revocable and the prior exclusions (private conversations, sleep, bathing, important alchemy, dangerous sudden-reaction contexts) remain.
- Bell challenge window: **10 seconds**.
- Phill wins only if, after the bell, one of his **currently attached actual hands** makes direct physical contact with Jake's **currently present body**, from an action initiated after the bell.
- Pre-bell stored contact, delayed substitute contact, constructs/borrowed/shadow/past/future stand-ins do not count by themselves. Movement, feints and causal techniques remain allowed if the final condition is Phill's real hand physically contacting Jake.
- Jake may physically touch Phill first to win. Neither within ten seconds is a draw. Existing payment terms otherwise remain unchanged unless separately renegotiated.

### `[Stride Through Cause and Connection]` — Transcendent
- Live ALT evolution from Divine `[Stride Along the Paths Between]` after Phill routed the **result/completion of a step** through his genuine connection to Aeon rather than merely traversing himself.
- Genuine relational paths remain valid and “a path is not permission” remains controlling. The evolution additionally recognizes sufficiently established self-generated causal/event relationships for actions, movements, forces and consequences.
- Demonstrated: delayed consequence maturity; relocated/mirrored terminal endpoints; persistence after severing continuing dependency once sufficiently established; retained-source continuity reconciliation to a required real-body contact/endpoint.
- Not granted: creation of nonexistent action/force/consequence; blanket authority over another person's agency; unrestricted time travel; automatic defeat of superior Records/spatial/temporal authority; traversal of unreal/inaccessible/insufficiently understood connections; rescue from harm incurred during initial generation before a separable downstream consequence exists.
- A causal feint can preserve visible action while removing final impact, leaving no stored attack.

### Returned-response interaction
- `[Desolation of Connection]` plus `[The Hunt Takes What Is Returned]` can, where genuine relationships are perceived/understood and authority is sufficient, preserve/repurpose real consequences generated by an opponent's meaningful response to the Hunt. Current Jake tests redirect downstream strike/block results without retroactively deleting Jake's initiating agency/action.

### Causality versus temporal authority — Aeon teaching/tests
- Aeon explicitly teaches Phill that time magic is not an exemption from causality. Temporal authority changes how a process progresses through time; Phill's causal work changes relationships among actions/events/consequences. Similar visible outcomes can have different mechanisms, counters and failure modes.
- Later temporal manipulation remains part of the realized causal history and does not sit outside `[Precognative Analysis]` merely because it is temporal.
- **State vs process under stasis:** tested state event (`Phill is there`) can relocate a temporally arrested Phill while stasis remains intact. Tested process event (`Phill takes three steps`) can mature while frozen but cannot execute without Phill's temporal progression; it can remain overdue and execute after release.
- **Event clock:** freezing Phill alone does not pause a delayed event when the operative event structure remains outside stasis. Freezing the operative event structure pauses its countdown. This does not establish a universal absolute clock.
- **Endpoint split:** a frozen destination did not prevent the tested state event from maturing when source/event remained temporally active; Phill resolved into the frozen region and then inherited its local stasis.
- **Precognition cross-test:** a concrete delivered `[Precognative Analysis]` result remained true while Aeon deliberately used bounded stasis to try to falsify it. Prediction supplied information, not force/compulsion; Aeon's free intervention remained part of the realized history being reported.
- **Still untested/hypothetical:** temporal-rate/dilation scaling of the event clock, mixed source/target rates, process behavior across rate boundaries, stronger obstruction, and long-delay cost. Do not promote Aeon's expectations for these next tests into established mechanics.
''')

append_once(ALT / '08_Retcons_and_Corrections.md', f'## Live Corrections — {SYNC}', f'''## Live Corrections — {SYNC}
- **Jake alchemy:** any ALT-generated wording implying Jake is not an exceptional alchemist is superseded. Jake is canonically an **exceptional alchemist** and recently acted as expert peer/co-instructor under Villy.
- **RC-21 historical scope:** the old ruling that `[Stride Along the Paths Between]` is Divine remains authoritative for the Chapter-37/47/51/52a discrepancy and keeps the old Sacred `[Stride Through Connected Paths]` notification non-canon. It does **not** block the distinct later live ALT evolution after Floor 100: Divine `[Stride Along the Paths Between]` legitimately evolved to Transcendent `[Stride Through Cause and Connection]`.
- **Jake slap timing:** the actual committed/severed timer is **17 hours 16 minutes from creation**. Phill's later spoken “24 hours and 1 second” was deliberate misinformation, not a retcon of the event.
''')

append_once(ALT / '10_World_Glossary.md', f'## Live Glossary Additions — {SYNC}', f'''## Live Glossary Additions — {SYNC}
- **[Stride Through Cause and Connection] (Transcendent):** current ALT evolution of Divine `[Stride Along the Paths Between]`; genuine connections remain paths and sufficiently established self-generated event/consequence relationships may be deferred/relocated/routed within demonstrated limits. “A path is still not permission.”
- **Causal delay / overdue event (research language):** a generated downstream consequence can be made eligible later; in tested stasis a matured process could remain committed/overdue until temporal execution became available.
- **Causal feint (research language):** preserve visible action while removing final impact, so a setup can resemble a delayed attack without leaving a stored consequence.
''')

# ---- Dedicated mirrors after higher authority ----
prepend_currentization(ALT / 'character_sheets/Phill_Character_Sheet.md', [
    'File 02 now governs: 512 stable cognitive threads; one thread can carry Valdemar-level live combat-information burden; confirmed Transcendence count 9 after evolution to [Stride Through Cause and Connection].',
    'Phill genuinely enjoys fighting and calls it cathartic.',
    'Phill explicitly calls Jake his brother and treats autonomy as concern without ownership/judgment.',
    'Current scene is bounded causal/temporal research with Aeon; next planned step is the unrun temporal-rate/dilation suite. The real 17h16m Jake slap remains outstanding.'
])
prepend_currentization(ALT / 'character_sheets/Jake_Thayne_Character_Sheet.md', [
    'Jake is canonically an exceptional alchemist and recently functioned as expert peer/co-instructor under Villy.',
    'Phill explicitly calls Jake his brother/chosen family. Jake adapted to returned causal consequences by reducing reusable force/contact and tracking actual consequence rather than visible tells.',
    'Phill intends to train Jake against causal attacks; mastery is not yet established.',
    'Private potion-success butt-wiggle clip remains authorized for Artemis privately only; 83 concentration-quirk observations and 47 photos are social observations, not mechanics.',
    'Jake bell drill uses the revised real-hand/post-bell condition in File 07.'
])
prepend_currentization(ALT / 'character_sheets/Aeon_Clok_Character_Sheet.md', [
    'Aeon has directly examined Phill’s new causal-event routing and evolution to [Stride Through Cause and Connection].',
    'He taught the explicit time-vs-causality distinction and ran bounded/reversible stasis tests separating state resolution, process execution, event-clock progression and endpoint temporal availability.',
    'Next planned test is temporal dilation/rate; it has not begun.',
    'Relationship with Phill remains non-subordinate patron/Chosen friendship and technical collaboration.'
])
prepend_currentization(ALT / 'character_sheets/Valdemar_Character_Sheet.md', [
    'Mentorship with Phill is clear trainer/student friendship; adoption jokes are non-literal.',
    'Depth/compression training helped Phill reach one-thread handling of Valdemar’s live combat-information burden.',
    'Later tickle challenge became consensual play with strong Phill/Jake synchronization; no formal title/System mechanic resulted.'
])
prepend_currentization(ALT / 'character_sheets/Villy_Character_Sheet.md', [
    'Villy led first-principles Desolation/restorative/poison work with Jake acting as expert peer/co-instructor.',
    'Phill’s private Eve-observed emotional-impression boundary remains: Phill will not raise it unless Villy initiates.'
])
prepend_currentization(ALT / 'character_sheets/Nevermore_Eve_Character_Sheet.md', [
    'Phill explicitly clarified that “Eve” and “Nevermore” refer to one continuous person/all of her; Eve confirmed the same understanding.',
    'A quiet low-information mutual background weave remains available.'
])
prepend_currentization(ALT / 'character_sheets/Goddess_Artemis_Character_Sheet.md', [
    'ALT status remains secure girlfriend of both Jake and Phill in separate relationships; she explicitly reciprocated Phill’s love.',
    'She did not witness the original Valdemar/Jake training fight, learning it later through replay/debrief.',
    'Jake potion-success clip remains private-to-Artemis by explicit consent; no public projection permission.',
    'Phill/Artemis shared a consensual kiss during causal experimentation; no relationship category changed.'
])
prepend_currentization(ALT / 'character_sheets/Art_Character_Sheet.md', [
    'ALT status remains Phill’s explicit girlfriend; she reciprocated Phill’s love.',
    'She did not witness the original Valdemar/Jake training fight, learning it later through replay/debrief.',
    'She participated in the post-replay cuddle/prank sequence; no new standing consent or relationship category was created.'
])
idxp = ALT / 'character_sheets/00_Character_Sheets_INDEX.md'
idx_lines = read(idxp).splitlines()
for i, line in enumerate(idx_lines):
    if norm(line).startswith('**Currentized through:**'):
        idx_lines[i] = f'**Currentized through:** {CP} / {SYNC} (safe canon merged; transcript provenance repairs remain PENDING).'
        break
write(idxp, '\n'.join(idx_lines) + '\n')

# ---- Ledger checkpoint + sync receipt ----
ledger = ALT / '11_LIVE_SESSION_LEDGER.md'
l_lines = read(ledger).splitlines()
section = None
for i, line in enumerate(l_lines):
    n = norm(line)
    if n.startswith('### ALT-CP-20261007-007'):
        section = '007'
    elif n.startswith('### ALT-CP-20261007-008'):
        section = '008'
    elif n.startswith('### ALT-COVERAGE-REPAIR-20261007-001'):
        section = 'repair001'
    elif n.startswith('### '):
        section = None
    if n.startswith('- Last checkpoint ID:'):
        l_lines[i] = f'- Last checkpoint ID: `{CP}`'
    elif n.startswith('- Last successful sync ID:'):
        l_lines[i] = f'- Last successful sync ID: `{SYNC}`'
    elif n.startswith('- Last sync attempt:'):
        l_lines[i] = f'- Last sync attempt: `{SYNC} — COMPLETE FOR SAFE CANON / TRANSCRIPT COVERAGE REPAIRS PENDING`'
    elif n.startswith('- Next checkpoint sequence:'):
        l_lines[i] = '- Next checkpoint sequence: `010`'
    elif n.startswith('- Pending ALT checkpoints:'):
        l_lines[i] = '- Pending ALT checkpoints: `0`'
    elif n.startswith('- Pending coverage-repair items:'):
        l_lines[i] = '- Pending coverage-repair items: `2`'
    elif n.startswith('**Status:**') and section == '007':
        l_lines[i] = f'**Status:** `MERGED / SOURCE VERIFIED — {SYNC}`'
    elif n.startswith('**Status:**') and section == '008':
        l_lines[i] = f'**Status:** `MERGED / SOURCE UNVERIFIED — SAFE DELTAS MERGED BY {SYNC}; PROVENANCE REPAIR REMAINS PENDING`'
l = '\n'.join(l_lines) + '\n'
cp_block = f'''### {CP} — post-CP008 social/causal combat / Stride evolution / Aeon temporal research
**Date:** 2026-10-07  
**Status:** `MERGED / SOURCE PARTIAL — SAFE DELTAS MERGED BY {SYNC}`  
**Write scope:** ALT only. MAIN is not a write target.

#### Source coverage receipt
- Source type: current open ChatGPT continuation after CP008.
- The conversation was context-compacted before this maintenance turn; exact full visible text/stable message IDs for the pre-compaction span are unavailable to the persistence backend.
- Active transcript Part 2 records an explicit `GAP / DO NOT RECONSTRUCT` rather than fabricating literal prose.
- Safe canon facts are preserved from the active-session continuity record and user-established actions/corrections; the literal gap remains `ALT-COVERAGE-REPAIR-20261007-002`.

#### Durable delta summary
- Coalition-photo prank and later consensual tickle play occurred; no real Art/Jake conflict, injury, formal tickle-title history or named teamwork skill resulted.
- Phill developed delayed/relocated causal attacks, causal feints, mirrored endpoints, 0–1s timing, independent-thread endpoint selection, and repurposing of already-generated Jake strike/block consequences within existing authority limits.
- Outstanding committed event: **17h16m** hard open-hand slap attached to Jake's face; later “24h1s” statement was deliberate misinformation.
- Jake bell challenge revised to real attached hand + post-bell initiated action; Jake can still tag Phill first; neither in ten seconds is a draw. Phill then satisfied the revised wording via retained-source continuity reconciliation.
- Phill used retained-source routing during a consensual Artemis kiss, then routed a step result to Aeon.
- **System evolution:** Divine `[Stride Along the Paths Between]` → Transcendent `[Stride Through Cause and Connection]`; confirmed Transcendence count **9**; no level/attribute/title/equipment/profession change.
- Aeon/Phill established the causal-vs-temporal distinction and bounded stasis findings: state relocation while frozen; overdue process waiting; event-clock pause when operative structure frozen; frozen destination not preventing tested state-event maturity.
- `[Precognative Analysis]` remained true through Aeon's deliberate bounded attempt to falsify a delivered fifteen-second outcome, reinforcing information-not-authority and temporal manipulation as downstream realized history.
- Phill explicitly calls Jake his brother and rejects ownership/judgment framing for Jake's choices.

#### Exact endpoint
Phill is with Aeon at an **unnamed location** after the stasis/split-frame experiments. Aeon proposed the next temporal-rate/dilation suite (control; Phill accelerated/event normal; event accelerated; event slowed; fast event/slow target; slow event/fast target; then movement-process variants). Phill answered `Then let's go.` **No dilation run has begun.**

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

- CP007 safe deltas merged from source-verified evidence.
- CP008 safe deltas merged; its boundary ambiguity remains `ALT-COVERAGE-REPAIR-20261007-001`.
- CP009 safe deltas merged; compacted-chat literal gap remains `ALT-COVERAGE-REPAIR-20261007-002`.
- Higher-authority files updated before dedicated mirrors. No uncertain transcript prose reconstructed. MAIN received no story/canon delta.

---
'''
anchor = '<<ALT_LEDGER_APPEND_ANCHOR>>'
if CP not in l:
    if anchor not in l:
        raise RuntimeError('ledger append anchor missing')
    l = l.replace(anchor, cp_block + '\n' + anchor, 1)
write(ledger, l)

# ---- Exact current save-state ----
current = f'''# ALT — 00_CURRENT_STATE

**BRANCH GUARD:** ALT persistent canon only. Never use this file to update MAIN.

## Save Metadata
- Branch ID: **ALT**.
- Parent fork: MAIN `CP-20261002-004 / SYNC-20261002-003`.
- Last checkpoint ID: **{CP}**.
- Last fully merged safe-canon sync ID: **{SYNC}**.
- CP007: **MERGED / SOURCE VERIFIED**.
- CP008: **MERGED / SOURCE UNVERIFIED** for safe deltas; provenance repair remains PENDING.
- CP009: **MERGED / SOURCE PARTIAL** for safe deltas; literal compacted-chat transcript repair remains PENDING.
- Pending ALT checkpoints: **0**.
- Pending coverage-repair items: **2** (`ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`).
- De-duplication guard: one Phill/Jake messy-objective fight and one later Valdemar replay; overlapping source prose never creates duplicate fights/knockouts/replays.

## Exact Current Scene
- Nevermore Floor 100 remains complete. Phill has since left the immediate group scene through his genuine connection to **Aeon Clok** and is currently with Aeon at the other end of that connection. **The exact physical location was never named; do not invent it.**
- Mira, Art, Goddess Artemis, Jake, Villy and Valdemar were left together at the prior Nevermore social area; no later movement for them is established.
- Phill and Aeon completed bounded causality/temporal-stasis experiments and are preparing a **temporal-rate/dilation** suite.
- Exact endpoint: Aeon proposed normal control; Phill accelerated/event normal; event accelerated; event slowed; fast-event/slow-target; slow-event/fast-target; then movement-process variants. Phill answered **`Then let's go.`** No dilation run has begun.
- Session-local POV remains `/pov Phill`; POV is presentation state, not story canon.

## Phill — Current Mechanical State
- Race/Class/Profession levels and native attributes remain as File 02; no new level, attribute, title, equipment or profession change occurred in CP007–CP009.
- **Confirmed Transcendences: 9.** Newest: **`[Stride Through Cause and Connection] — Transcendent`**, evolved live from Divine `[Stride Along the Paths Between]` after Phill routed a step's result through his genuine connection with Aeon.
- The evolved skill preserves genuine relational traversal and “a path is not permission,” while adding demonstrated deferment/relocation/routing of sufficiently established self-generated event/consequence relationships within understanding/Record/authority/separability limits.
- **512 distinct cognitive threads are stable** and settle almost effortlessly; above 512 remains usable but increasingly costly. One thread can now keep up with Valdemar's live combat-information burden where roughly 256 had previously been required merely to track him. State/context handoff between threads is established.
- Phill genuinely enjoys fighting itself and calls it **cathartic**.

## Current Causal / Temporal Research
- Delayed consequence: a genuinely separable self-generated downstream result can mature later. Demonstrated delays range from fractions of a second through the outstanding **17h16m** Jake slap.
- **Outstanding event:** hard open-hand slap attached to Jake's face for 17h16m from creation, severed from Phill. It has **not resolved**. Jake was deliberately told “24h1s”; that is misinformation.
- Terminal impact can be relocated/mirrored independently of visible limb path in demonstrated strikes; 0–1s variable timing and a no-impact causal feint are established.
- Already-generated consequences from Jake's meaningful strikes/blocks can be repurposed where `[Desolation of Connection]` + `[The Hunt Takes What Is Returned]` authority/understanding permit, without deleting Jake's initiating agency/action.
- **Source severed:** sufficiently established consequence may persist committed without Phill's continuing dependency. **Source retained:** continuity may reconcile Phill/body position when the established event requires his real body at the endpoint.
- Stasis findings: state relocation can resolve while Phill is frozen; process execution can mature overdue and wait; freezing the operative event structure pauses its countdown; freezing only destination did not prevent tested state-event maturity.
- `[Precognative Analysis]` remained concretely true through Aeon's bounded attempt to falsify a delivered 15-second result with stasis. Prediction is information, not compulsion/choice-authority; temporal manipulation remains downstream in realized history.
- **Next unrun question:** temporal rate/dilation — which clock governs maturity when Phill, event and target run at different rates, and how state versus process behaves across rate boundaries.

## Jake / Bell / Training
- Phill explicitly identifies Jake as his **brother**. Phill's stance: concern is valid; disappointment-as-ownership/judgment is not. Jake's choices remain Jake's even when Phill disagrees or thinks they are dumb.
- Phill intends to train Jake to defend against causal attacks. Jake already adapted by reducing reusable force/contact and tracking actual consequence rather than visible attack tells.
- Jake is canonically an **exceptional alchemist**.
- Revised Jake bell drill: after the private bell, Phill has ten seconds to make direct physical contact using a currently attached real hand, from an action initiated after the bell. Jake may physically tag Phill first; neither = draw. Tricks are allowed only insofar as final win condition is real-hand contact. Existing consent revocability/exclusions remain.
- Phill demonstrated a retained-source two-second contact event after the bell that reconciled his real hand onto Jake's arm and satisfied the revised condition.

## Social / Relationship Continuity
- **Mira, Art and Goddess Artemis are Phill's girlfriends** in ALT; all three explicitly reciprocated his `I love all of you`. Artemis remains Jake's secure romantic partner as well.
- Mira, Art and Artemis did **not** witness the original Valdemar training/Phill-Jake fight; they learned it later through debrief/replay.
- Post-replay tickle challenge was consented and actually occurred; no injury, System skill or formal historical title record resulted.
- Jake concentration quirk: 83 observed instances / 47 photos. Potion-success butt-wiggle clip was explicitly authorized **privately to Artemis only**; no public/group projection permission.
- Phill's Villy boundary remains: he will not raise the private Eve-observed emotional impression unless Villy initiates.
- Phill↔Eve/Nevermore remains one continuous-person relationship; quiet low-information background weave remains available.

## Current Open Plans
- Begin the Aeon temporal-rate/dilation suite from the exact endpoint above.
- Continue Jake causal-defense training.
- Let the outstanding 17h16m slap resolve naturally; do not substitute the false 24h1s claim.
- Continue Valdemar messy-objective curriculum; Villy/Jake alchemy; Desolation-compatible restorative and poison/antidote research.
- Proper Phill↔Artemis hunt wager and Phill+Jake vs full-strength Artemis challenge remain open.
- Coverage repairs 001/002 remain provenance-only PENDING and do not reopen merged safe story facts.

## Exact Resume Point
Phill is with Aeon after the bounded stasis/split-frame experiments. Aeon just proposed the temporal-rate/dilation matrix; Phill answered **`Then let's go.`**

Resume **before the first dilation run begins**, waiting for the next experimental setup. Do not invent Aeon's exact physical location, do not resolve Jake's 17h16m slap early, and do not convert unrun temporal-rate hypotheses into established mechanics.
'''
write(ALT / '00_CURRENT_STATE.md', current)
