from pathlib import Path
import re

SYNC = "ALT-SYNC-20261011-010"
CP = "ALT-CP-20261011-012"
ROOT = Path('.')


def read(path):
    return (ROOT / path).read_text(encoding='utf-8')


def write(path, text):
    (ROOT / path).write_text(text, encoding='utf-8')


def replace_once(path, old, new):
    text = read(path)
    if new in text and old not in text:
        return
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{path}: expected exactly one anchor, found {count}: {old[:100]!r}")
    write(path, text.replace(old, new, 1))


def replace_all_required(path, old, new, minimum=1):
    text = read(path)
    if old not in text:
        if new in text:
            return
        raise RuntimeError(f"{path}: required anchor missing: {old[:120]!r}")
    if text.count(old) < minimum:
        raise RuntimeError(f"{path}: too few anchors")
    write(path, text.replace(old, new))


def insert_after_once(path, anchor, addition, sentinel):
    text = read(path)
    if sentinel in text:
        return
    count = text.count(anchor)
    if count != 1:
        raise RuntimeError(f"{path}: expected one insert anchor, found {count}")
    write(path, text.replace(anchor, anchor + addition, 1))


def insert_before_once(path, anchor, addition, sentinel):
    text = read(path)
    if sentinel in text:
        return
    count = text.count(anchor)
    if count != 1:
        raise RuntimeError(f"{path}: expected one insert-before anchor, found {count}")
    write(path, text.replace(anchor, addition + anchor, 1))


def append_once(path, block, sentinel):
    text = read(path)
    if sentinel in text:
        return
    write(path, text.rstrip() + "\n\n" + block.strip() + "\n")


# 02 — current mechanics/equipment state.
p = 'canons/ASCENDANT/02_Phill_Stat_Sheet.md'
replace_all_required(
    p,
    'The seven set-effect frameworks are currently \\*\\*OFF\\*\\*; Phill explicitly disabled them after the Floor-48 hunt with Artemis.',
    'The seven set-effect frameworks are currently \\*\\*ON\\*\\*; Phill explicitly reactivated all seven for the second Umbra spar and has not disabled them since.'
)
replace_all_required(
    p,
    'Treat the seven set effects as \\*\\*OFF\\*\\* at the current endpoint.',
    'Treat the seven set effects as \\*\\*ON\\*\\* at the current endpoint after Phill explicitly reactivated all seven for the second Umbra spar; no later deactivation is established.'
)
insert_after_once(
    p,
    '\\#\\#\\# 1.9 Equipment — current state\n\n',
    '\\*\\*ASCENDANT CP012 currentization:\\*\\* all seven stored set-effect frameworks are **ON** following the second Umbra spar. The physical pieces remain stored/unworn, and the persistent raw **+60,217** equipment-derived allocation remains active separately. By the round-one wager Phill owns Umbra\'s knives, but he later dropped them during the post-round-two reconciliation; their exact current physical location/possession is unresolved and must not be invented.\n\n',
    'ASCENDANT CP012 currentization:'
)
insert_before_once(
    p,
    '\\#\\# SECTION 2 — Chronological Progression Log',
    '\\#\\#\\# Current non-System technique note — CP012\nPhill has twice used a manually constructed private **Aizen-style feedback-loop / cognition-trap** against Umbra. It is **not a formal System skill** and grants no unrestricted mind-reading or mind control. Its demonstrated scope is bounded by the interface/illusion architecture Phill can legitimately construct and influence.\n\n',
    'Current non-System technique note — CP012'
)

# 01 — living character state and detailed Umbra/Caleb portrayal.
p = 'canons/ASCENDANT/01_Character_Bible.md'
text = read(p)
if f'ASCENDANT Current Living-State Update — {SYNC}' not in text:
    pattern = re.compile(r'\\# Character Bible\n\n\\#\\# ALT Current Living-State Update — ALT-SYNC-20261006-005\n.*?(?=\\*\\*Purpose:)', re.S)
    replacement = r'''\# Character Bible

\#\# ASCENDANT Current Living-State Update — ALT-SYNC-20261011-010

This current-state block is authoritative for the listed present character facts and supersedes stale current-status wording later in this living reference. Historical prose remains historical evidence.

\- \*\*Phill:\*\* current mechanics remain authoritative in File 02: nine confirmed Transcendences, 1,024 stable demonstrated cognitive threads, `[Cuddlebound]`, and all seven stored set-effect frameworks currently **ON** after the second Umbra spar. He is uninjured and currently in Haven in Vex fox form beside Jake, immediately before meeting Miranda. Morenaga now holds operational Finance and Arnold heads R&D; Phill remains Founder Director. His bounded “Aizen” feedback-loop against Umbra is a constructed technique, not a System skill or unrestricted mind control.
\- \*\*Umbra / Mistress of Shadows:\*\* dark elf; founder of the Court of Shadows; composed, terse, analytical, competitive, dryly amused, rational and predatory without being omniscient. Exact grade, skills and knife specifications remain unestablished. She and Phill completed a Divine-Realm security test plus two serious pursuit spars; Phill won all three contests under their agreed rules. Round two frightened her genuinely; Phill immediately stopped and comforted her, and they established that fear is manageable but trust must never become entertainment. “Umby” is accepted for Phill only. She and Phill then completed a mutually acknowledged first date and both want a second; they are **not** established partners. She wants any serious development to be honest with Phill’s existing partners and separate from Court/Vex business. She currently has no divine Chosen; a future Chosen conversation is only conditional on Phill first proving his multiple-Blessing theory and is not an offer.
\- \*\*Caleb Thayne:\*\* Jake’s younger brother and a Judge of the Court of Shadows. Calm, observant, security-minded and dry. Do not invent a grade, exact powers or extra Court title. Phill apologized for making him uncomfortable during the Umbra/cake sequence; Caleb accepted, while specifically asking not to have his discomfort treated as entertainment. He does **not** know the private banana-contract joke; an assistant leak of that knowledge was corrected in-session.
\- \*\*Morenaga / Manynaga:\*\* now Finance Executive of Vex Inc under the accepted CP012 terms. This is an executive role, not the vacant Finance & Audit Director board seat. His separate Minaga-guide 10%/foreword thread remains open.
\- \*\*Arnold:\*\* real source-canon Arnold is now Head of Research & Development at Vex Inc. He is reviewing Phill’s Project One notes from his existing Fort workshop. No Vex R&D facility is built; Project One is research/schematics only. Tiny Arnold remains a distinct prior construct and transfers no identity/memories to real Arnold.
\- \*\*Miranda:\*\* at the current Haven endpoint she still understands Vex as Jake’s fox companion, not Phill. Preserve that knowledge boundary until Phill reveals otherwise in-story.

'''
    text2, n = pattern.subn(replacement, text, count=1)
    if n != 1:
        raise RuntimeError(f'{p}: failed to replace top current-state block ({n})')
    write(p, text2)

append_once(p, r'''
\#\# Umbra / Mistress of Shadows — current ASCENDANT portrayal

\*\*Identity / role:\*\* dark elf; founder of the Court of Shadows; commonly styled Mistress of Shadows. Caleb is one of the Court's Judges. Do not invent Umbra's exact grade, System skill list, knife count/design/properties, or hidden powers merely because she is a divine assassin.

\*\*Personality / voice:\*\* composed, terse, analytical, high-status and dryly amused. Rational businesswoman and predatory assassin; competitive, actively resistant and willing to acknowledge a clean loss. Attraction to Phill does not erase her agency, judgment, boundaries or capacity to disagree. She can be playful and physically affectionate in private without becoming generically soft.

\*\*Current Phill relationship:\*\* mutual attraction is explicit. Umbra initiated a kiss/lip bite during the post-business personal escalation. After two serious spars and a trust-repair beat, they completed a successful mutually acknowledged first date and both want a second, preferably less public. They are not girlfriend/boyfriend or otherwise established partners. Umbra wants to learn who Phill is outside fighting/business before deciding whether the connection should become serious. She knows he has multiple partners and is not interested in secrecy, “stealing” him, becoming a side arrangement, or being an exception negotiated around existing relationships. If it becomes serious, she expects the necessary conversations with his existing partners first.

\*\*Trust boundary:\*\* the second spar's bounded feedback-loop made Umbra genuinely afraid. Phill stopped immediately after her concession, comforted her and stayed. Umbra can tolerate fear; she will not tolerate her trust being used as entertainment. “Umby” is accepted for Phill only. She explicitly rejected being categorized as prey; Phill accepted the correction.

\*\*Chosen/Blessing discussion:\*\* Umbra currently has no divine Chosen. She described an ideal Chosen as independent, responsible, discreet, capable of judgment and disagreement, possessing a Path of their own, and able to trust without blind obedience. Phill disclosed his multiple-Blessing theory and Aeon's support for experimentation. Umbra agreed only that, **if** Phill proves the theory and later remains interested, she will have a serious conversation about her vacant Chosen role. No offer, acceptance, Blessing or Chosen relationship currently exists.

\*\*Knowledge boundaries:\*\* Umbra knows Phill has multiple partners and broad good communication with them; she does not know private partner-chat wording unless told. She knows what she directly experienced/observed of Phill's Court infiltration, Divine-Realm test, two spars and date, but not hidden skill text or internal mechanics merely from observation. Court/Vex business is separate from personal conduct; no security contract has been signed.

\#\# Caleb Thayne — current ASCENDANT portrayal

\*\*Identity / role:\*\* Jake Thayne's younger brother; a **Judge of the Court of Shadows**. No exact grade, power set or higher/lower Court rank beyond Judge is established here.

\*\*Personality / voice:\*\* calm, observant, security-minded and dryly funny. Competent first; comedy comes from understated reactions rather than making him pure comic relief.

\*\*Current Phill boundary:\*\* after the Court/cake sequence Phill apologized specifically for the parts that made Caleb uncomfortable. Caleb said he had mostly been overwhelmed rather than genuinely angry, but disliked being volunteered for the second-date cameo and being kept around while Phill/Umbra's affection escalated. He asked Phill not to treat his discomfort as entertainment. Phill accepted that and Caleb accepted the apology.

\*\*Knowledge safeguard:\*\* Caleb does **not** know the later private banana-contract joke merely from being Caleb. An assistant line implying that knowledge was corrected immediately and is not canon.
''', 'Umbra / Mistress of Shadows — current ASCENDANT portrayal')

# 03 — current relationship authority overlay.
p = 'canons/ASCENDANT/03_Relationship_Map.md'
append_once(p, r'''
\#\# ASCENDANT Current Relationship Update — ALT-SYNC-20261011-010

\#\#\# Phill & Umbra / Mistress of Shadows
\- Mutual attraction is explicit; they have kissed and completed a successful mutually acknowledged **first date** after the Court security/business phase and two serious spars.
\- Both want a **second date**, preferably less public. It is not scheduled yet.
\- They are **not** established romantic partners/girlfriend-boyfriend. Umbra does not want to define a serious relationship on the same intense day as business and fighting; she wants to know Phill outside those contexts first.
\- Umbra knows Phill has multiple partners and explicitly rejects secrecy, being a side arrangement, “stealing” him, or being negotiated around his existing relationships. If the connection becomes serious, she expects the necessary partner conversations before crossing that line.
\- After the date Phill disclosed the situation in private partner-chat. Mira, Art, Artemis and Eve expressed no current objection to a second date/continued exploration. Their shared concerns are pace, distinguishing intensity from compatibility, ordinary getting-to-know-you time, discussing any serious commitment before it is made, and strict separation of Court/Vex business from romance.
\- Round two of the spar created a real trust/vulnerability beat: Umbra was frightened by Phill's bounded mortality feedback-loop; Phill stopped immediately after concession and comforted her. Umbra's standing boundary is that fear can be managed but trust must never become entertainment.
\- “Umby” is accepted for Phill only. Umbra explicitly rejected being called/treated as prey; Phill accepted that correction.
\- Umbra currently has no divine Chosen. Her agreement to revisit a possible Chosen relationship **only if** Phill's multiple-Blessing experiments succeed is a future conversation, not an offer, acceptance or current Blessing.

\#\#\# Phill & Caleb Thayne
\- Phill apologized directly for making Caleb uncomfortable during the Court/cake sequence.
\- Caleb said he was mostly overwhelmed rather than genuinely angry, but specifically disliked being volunteered for the second-date cameo and being kept around while Phill/Umbra became increasingly affectionate. He asked not to have his discomfort treated as entertainment.
\- Caleb accepted the apology. No closer relationship label or commitment is implied.
\- Caleb does not know the later private banana-contract joke; an accidental assistant knowledge leak was corrected out of canon.

\#\#\# Phill & Jake Thayne
\- Relationship remains explicitly brother-like/best-friend/chosen-family and non-romantic. The Court/Umbra arc does not alter that status.
''', 'ASCENDANT Current Relationship Update — ALT-SYNC-20261011-010')

# 04 — durable chronology only.
p = 'canons/ASCENDANT/04_Timeline.md'
append_once(p, r'''
\#\# ALT-SYNC-20261011-010 — Finance/R&D, Court of Shadows, Umbra first date, Haven return

\- After the CP011 Minaga/Villy-DM endpoint, Vex Inc's operating structure advanced: **Morenaga became Finance Executive** and **Arnold became Head of Research & Development**. Finance & Audit Director remained vacant. Phill supplied Vex Inc a 25,000,000-Credit zero-interest founder loan with no fixed repayment date, repayable only when safe for the company and carrying no equity/votes/authority. Arnold received an 8,000,000-Credit R&D authorization split between discretionary research, staffing/infrastructure and Project One reserve; authorization is not expenditure.
\- **Project One** was established as a research/schematic effort toward a space-capable vessel using movement concepts analogous to connection manipulation and long-range transport. No vessel was built or flight-tested; no Vex R&D facility was completed. Arnold reviewed the notes from his existing Fort workshop.
\- Phill returned to Earth for the first time since the Tutorial. The continuing Miranda prank/knowledge boundary remained intact: Miranda understands Vex as Jake's fox companion, not Phill.
\- Phill and Jake infiltrated the Court of Shadows and turned the breach into an adversarial-security discussion. Caleb Thayne is established as a Court Judge. Umbra/Mistress of Shadows accepted a bounded Divine-Realm security test; Phill won cleanly by reaching the inner realm with credible continuing threat before she could decisively expel/contain him. The win granted no sovereignty, control or permanent permission.
\- Phill and Umbra then completed two serious pursuit/assassination-style spars. Phill won round one at sword-point and, by wager, gained ownership of Umbra's knives. In round two he activated all seven stored set-effect frameworks, used the knives and a bounded manually constructed cognition feedback-loop, and again reached a decisive knife-at-throat position. Umbra conceded after experiencing genuine fear; Phill immediately stopped and comforted her. They explicitly addressed trust, fear, choice and the boundary against making trust into entertainment.
\- Umbra accepted “Umby” for Phill only and rejected being categorized as prey; Phill accepted the correction. Vex/Court business was closed off from the personal phase; no consulting contract was signed, though official future contact about adversarial testing/training was welcomed through normal Vex business channels.
\- Phill and Umbra completed a mutually acknowledged **first date** over cake. Both want a second date, preferably less public, but deliberately did not define a serious relationship. Umbra knows Phill has multiple partners and rejects secrecy/side-arrangement framing. A later partner-chat with Mira, Art, Artemis and Eve produced no objection to continued dating, with explicit concerns about pace, compatibility beyond intensity and keeping business separate.
\- Umbra confirmed she currently has no divine Chosen. Phill discussed his existing multiple-Blessing theory and Aeon's support for experimentation; Umbra agreed only to revisit a serious Chosen conversation **if** the theory is successfully demonstrated. No offer/acceptance occurred.
\- Phill later apologized to Caleb for making the earlier afternoon uncomfortable. Caleb accepted, while stating that being volunteered for the date cameo and having his discomfort become part of the entertainment had crossed his preference boundary.
\- Current endpoint: Phill and Jake have returned to **Haven**. Phill is in Vex fox form; they intend to meet Miranda. No Miranda interaction has yet occurred at this endpoint.
''', 'ALT-SYNC-20261011-010 — Finance/R&D, Court of Shadows')

# 05 — current open-thread overlay.
p = 'canons/ASCENDANT/05_Open_Threads_and_Unfinished_Business.md'
append_once(p, r'''
\#\# ASCENDANT live open-thread overlay — ALT-SYNC-20261011-010

This overlay records current post-CP012 status for threads materially changed since the older chapter-era inventory. It does not erase unrelated historical open threads.

1. **Finance leadership / audit oversight.** Operational Finance is no longer solely Phill's responsibility: **Morenaga is Finance Executive**. The separate **Finance & Audit Director** board seat remains **OPEN / vacant**.
2. **R&D / Project One.** **Arnold is Head of Research & Development.** Project One remains **OPEN — research/schematics only**; no vessel is built or tested, no Vex R&D facility is built, and Arnold's 8m allocation is authorization rather than expenditure.
3. **Court of Shadows security consulting.** **OPEN.** Umbra welcomed official follow-up on adversarial testing/training, but no contract, price, scope or legal instrument exists. Future company contact begins through Eve/Commercial and appropriate Operations/Security/Legal review.
4. **Phill ↔ Umbra second date.** **OPEN.** Both want it; not scheduled. They are not established partners and deliberately left serious relationship status undecided.
5. **Possible future Umbra Chosen conversation.** **OPEN / CONDITIONAL.** Umbra currently has no divine Chosen and agreed only to discuss the possibility later if Phill first demonstrates that his multiple-Blessing theory works. No offer, acceptance or Blessing exists.
6. **Umbra's knives.** Phill owns them by the round-one wager, but after dropping them during the round-two reconciliation their exact current physical location/possession is **UNRESOLVED**. Do not silently place them in inventory, with Umbra, or elsewhere.
7. **P-132 / P-132b conflict-disclosure forms.** **DRAFT / OPEN FOR REVIEW.** The proposed Founder/client-romance early-disclosure concept was viewed as potentially useful, but formal adoption was not established.
8. **Altmar Empire bro-holiday.** Still **planned but unscheduled**; the previously established traveling party and Aeon conditions remain intact.
9. **Morenaga guide 10% / foreword.** Remains **OPEN** and separate from Morenaga's Finance employment.
10. **Previously open corporate items remain open unless separately resolved:** Finance & Audit Director, succession planning, Tiny Vex IP transfer, incomplete equity-registry transfers, Nevermore partnership proposal, time-dilated rest-area design and other explicitly preserved CP011 threads.
''', 'ASCENDANT live open-thread overlay — ALT-SYNC-20261011-010')

# Vex dossier index.
p = 'canons/ASCENDANT/vex_inc/00_VEX_INC_INDEX.md'
replace_once(p, '- Mira — Marketing & Communications Executive.\n- Phill — currently handling Finance operationally.', '- Mira — Marketing & Communications Executive.\n- Morenaga — Finance Executive.\n- Arnold — Head of Research & Development.\n- Phill — Founder Director; no longer the sole operational Finance holder after Morenaga\'s appointment.')
insert_before_once(p, '## Core invariant\n', '''## CP012 finance / R&D currentization\n\n- Phill funded Vex Inc through a **25,000,000-Credit zero-interest founder loan** with no fixed repayment date, repayable only when safe for the company and carrying no equity, votes or authority.\n- Morenaga is **Finance Executive**. This does not fill the separate Finance & Audit Director board seat.\n- Arnold is **Head of Research & Development**. His **8,000,000-Credit authorization** is a budget/authority ceiling, not proof that the money was spent.\n- **Project One** is research/schematics for a space-capable vessel; it is not built or flight-tested, and no Vex R&D facility has been completed.\n\n''', 'CP012 finance / R&D currentization')

# Vex executive responsibilities.
p = 'canons/ASCENDANT/vex_inc/03_EXECUTIVE_POSITIONS_AND_RESPONSIBILITIES.md'
replace_once(p, '**Current holder:** Phill handles Finance operationally; no dedicated Finance executive is established.', '**Current holder:** Morenaga — Finance Executive. Phill remains Founder Director; this appointment is operational Finance and does not fill the separate Finance & Audit Director board seat.')
insert_before_once(p, '## Production & Manufacturing\n', '''## Research & Development\n\n**Current holder:** Arnold — Head of Research & Development.\n\nEstablished CP012 scope/authority:\n- lead Vex Inc research and development within legitimate delegated remit;\n- hire research/support staff within approved remit and budget;\n- stage Project One rather than treating authorization as a command to build immediately;\n- use the approved **8,000,000-Credit R&D authorization** as: 2m discretionary research, 2m staffing/infrastructure, 4m Project One reserve;\n- document/coordinate material expenditure through ordinary Finance/Governance controls.\n\nNo Vex R&D facility is currently built. Arnold's current work used his existing Fort workshop. Project One remains research/schematics only.\n\n''', '## Research & Development')

# Vex compensation/ownership.
p = 'canons/ASCENDANT/vex_inc/04_COMPENSATION_AND_OWNERSHIP.md'
replace_once(p, '## Phill — Founder Director / current Finance handling', '## Phill — Founder Director')
insert_after_once(p, '- No salary/retainer/equity grant to Phill has been established as employee/director compensation.\n', '- Founder funding: **25,000,000-Credit loan to Vex Inc**, 0% interest, no fixed repayment date, repayable only when safe for the company; the loan creates no equity, votes or authority.\n', 'Founder funding: **25,000,000-Credit loan')
insert_before_once(p, '## Distributable Profit — agreed meaning for Villy\'s participation\n', '''## Morenaga / Manynaga — Finance Executive\n\n- Salary: **500,000 Credits/year**.\n- Parent-level equity grant: **0.50% Vex Inc**, vesting quarterly over five years.\n- Twenty quarters; **0.025% of Vex Inc per completed quarter**.\n- No cliff and no performance condition.\n- Ordinary departure: future vesting stops; already vested ownership survives.\n- Misconduct does not silently confiscate vested ownership; any repurchase consequence requires the express agreed process/terms.\n- Finance Executive is an operating role and creates **no board authority**.\n- Registry transfer is not shown.\n- The separate Minaga-guide 10%/foreword arrangement remains a separate unresolved publishing matter.\n\n## Arnold — Head of Research & Development\n\n- Salary: **500,000 Credits/year**.\n- Parent-level equity grant: **0.50% Vex Inc** under the accepted arrangement.\n- Registry transfer is not shown.\n- Corporate R&D authorization: **8,000,000 Credits** total — 2m discretionary research, 2m staffing/infrastructure and 4m Project One reserve. This is company authorization, **not personal compensation and not proof of expenditure**.\n\n''', '## Morenaga / Manynaga — Finance Executive')

# Signed role terms.
p = 'canons/ASCENDANT/vex_inc/05_SIGNED_CONTRACTS_AND_ROLE_TERMS.md'
insert_before_once(p, '## Contract/common framework\n', '''## Morenaga / Manynaga\n\n**Signed role:** Finance Executive.\n\nKey accepted role terms:\n- operating Finance leadership, not Finance & Audit Director board authority;\n- outcome-focused hours rather than performative time-at-desk requirements; support/hiring may be used if the workload becomes unreasonable;\n- information access is sufficient for the role but remains subject to legitimate compartmentalization/confidentiality;\n- compensation/equity as in File 04; ordinary departure stops future vesting while vested ownership survives; misconduct consequences require the agreed express process rather than automatic forfeiture.\n\n## Arnold\n\n**Signed role:** Head of Research & Development.\n\nKey accepted role terms:\n- leads R&D within legitimate delegated remit and may hire within approved remit/budget;\n- 8m R&D authorization is staged authority, not a requirement to spend it immediately;\n- Project One reserve does not establish that a vessel has been built or construction completed;\n- current research may use Arnold's existing Fort workshop; no Vex R&D facility is implied as already built;\n- compensation/equity as in File 04.\n\n''', '## Morenaga / Manynaga')

# Document/form registry.
p = 'canons/ASCENDANT/vex_inc/06_DOCUMENT_SUITE_AND_POLICIES.md'
insert_before_once(p, '## Gross Misconduct — final established substance\n', '''## CP012 form-number clarifications\n\nThe following identifiers/purposes were explicitly established in the live conversation. They clarify parts of the already-existing form architecture; they do not imply unseen form bodies beyond what was stated.\n\n### V-series core forms\n- `V-001` — application/request to remove or reject form implementation.\n- `V-003`–`V-007` — complaint/grievance family by level/type.\n- `V-006` — the live exchange identified this as the relevant classification for a complaint that the Founder was using procedural compliance to torment senior staff. Do not extrapolate a full unseen template from the joke/context.\n- `V-007` — complaints/grievances against forms, documentation, procedures or other bureaucratic measures.\n- `V-010` — resignation. The user described it as two pages long.\n- `V-011` — application to bypass V-010.\n- `V-011b` — appeal from denial of V-011; a further formal review may be requested in writing to the Founder Director or entered into the board-review docket.\n- `V-012` — application to have V-010 or V-011 completed by proxy.\n\n### People forms\n- `P-007` — resignation via People, with People handling the paperwork.\n- `P-007b` — edge-case route where the People function/People Executive is the resigning party; exact shown line: **“Please see V-010”**. The surrounding live discussion preserved Founder-or-board handling for the self-review problem.\n- `P-010` — minor grievances. Phill used one privately with Art; Art processed it under People confidentiality and later disclosed that case only after Phill expressly authorized disclosure.\n\n### Draft client/romance disclosure forms\n- `P-132` — draft only.\n- `P-132b — Declaration of Intent to Pursue` — draft only; intended as voluntary early disclosure that the Founder intends to pursue a personal relationship with a client/prospective client so conflict review can occur if needed. Eve judged the concept potentially useful. **No formal adoption was established.**\n\n''', '## CP012 form-number clarifications')

# Open corporate items.
p = 'canons/ASCENDANT/vex_inc/08_OPEN_CORPORATE_ITEMS.md'
replace_once(p, '- **Dedicated Finance executive:** not established; Phill currently handles Finance operationally.', '- **Finance Executive:** filled by **Morenaga**. This does not fill the separate Finance & Audit Director board seat.')
insert_before_once(p, '## Ownership registry\n', '''## Research & Development / Project One\n\n- **Head of R&D:** Arnold — filled.\n- **Vex R&D facility:** not built. Arnold's current review used his existing Fort workshop.\n- **Project One:** open research/schematic project; no completed vessel, flight test or completed construction funding is established.\n- Arnold's **8m authorization** is not equivalent to money already spent.\n\n## Court of Shadows / conflict disclosure\n\n- Court adversarial-security work is a **prospect only**. Umbra welcomed official follow-up, but no signed contract, price, scope or legal instrument exists. Future company contact routes through Commercial and appropriate Operations/Security/Legal review.\n- `P-132` / `P-132b` remain **draft** early-disclosure forms for Founder/client romantic pursuit. Do not treat them as adopted policy until a later governance action does so.\n\n''', '## Research & Development / Project One')

# Character-sheet index.
p = 'canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md'
insert_after_once(p, '- `current/Morenaga_Manynaga_Character_Sheet.md`\n', '- `current/Arnold_Character_Sheet.md`\n- `current/Umbra_Character_Sheet.md`\n- `current/Caleb_Thayne_Character_Sheet.md`\n', 'current/Umbra_Character_Sheet.md')
replace_once(p, '**Currentized through:** ALT-CP-20261010-011 / ALT-SYNC-20261010-009. Transcript provenance repairs 003/004 are source-verified; full payload mirroring of the large 2026-10-10 supplied transcript remains a separate storage task.', '**Currentized through:** ALT-CP-20261011-012 / ALT-SYNC-20261011-010. CP011→CP012 literal transcript coverage is explicitly gapped after compaction; safe factual deltas are merged, while missing prose is not reconstructed. Historical coverage repairs 001/002 remain pending.')

# Replace concise current mirrors.
write('canons/ASCENDANT/character_sheets/current/Phill_Character_Sheet.md', '''# Phill — Current Character / Voice Mirror (ASCENDANT)\n\n**Authority:** fast-reference mirror only. `02_Phill_Stat_Sheet.md` controls mechanics; `01_Character_Bible.md` controls portrayal; `03_Relationship_Map.md` controls relationships; newer PENDING ledger/corrections win.\n\n**Currentized through:** ALT-CP-20261011-012 / ALT-SYNC-20261011-010.\n\n## Current roles / status\n- Founder Director of Vex Inc. Morenaga now holds operational Finance; Arnold heads R&D. Finance & Audit Director remains vacant.\n- Vex-chat icon: **🦊**.\n- Current scene: Haven, Earth, beside Jake; Phill is in Vex fox form and they are about to meet Miranda. Miranda still believes Vex is Jake's fox companion.\n- Current mechanics: defer to File 02; anchors are 9 Transcendences, 1,024 stable cognitive threads, `[Cuddlebound]`, and all seven stored set-effect frameworks **ON**.\n- Phill is uninjured.\n\n## Current relationship context\n- Established romantic/intimate partners: Mira, Art, Artemis and Eve/Nevermore.\n- Umbra/Mistress of Shadows: successful first date and mutual attraction; both want a second date, but **not** an established partner relationship. Existing partners have no current objection to continued exploration under the disclosed pace/business-separation boundaries.\n- Jake remains explicitly brother-like/best-friend/chosen-family and non-romantic.\n- Caleb accepted Phill's apology over the uncomfortable Court/cake sequence.\n\n## Current equipment / technique notes\n- Physical hunting sets remain stored/unworn; +60,217 raw equipment-stat relation remains active; all seven set-effect frameworks are ON.\n- Phill owns Umbra's knives by wager, but their exact current physical location is unresolved after he dropped them.\n- “Aizen” is a bounded constructed cognition/illusion feedback technique, not a formal System skill or unrestricted mind control.\n\n## Voice / agency\n- Phill remains player-controlled for meaningful choices, emotional declarations, consent, commitments, secrets, major risk/combat, mechanical choices and retcons.\n- When situationally voiced by the assistant, keep him brief, local, dry/playful, curious and canon-grounded; never invent his inner thoughts.\n\n## Current open priorities\n- Finance & Audit Director vacant; succession planning incomplete.\n- Project One research/schematics; R&D facility not built.\n- Court security consulting prospect has no contract.\n- Umbra second date wanted but unscheduled; possible future Chosen talk is conditional/no offer.\n- Tiny Vex parent IP transfer and several registry transfers remain incomplete.\n''')

write('canons/ASCENDANT/character_sheets/current/Morenaga_Manynaga_Character_Sheet.md', '''# Morenaga / Manynaga — Current Character Mirror (ASCENDANT)\n\n**Authority:** fast-reference mirror only; higher-authority ASCENDANT canon wins.\n\n**Currentized through:** ALT-CP-20261011-012 / ALT-SYNC-20261011-010.\n\n## Current Vex role\n- **Finance Executive of Vex Inc.** This is an operational executive role, not the separate Finance & Audit Director board seat.\n- Compensation: **500,000 Credits/year**.\n- Equity: **0.50% parent equity over five years**, quarterly at **0.025% per completed quarter**, no cliff/performance condition. Ordinary departure stops future vesting while vested ownership survives; misconduct consequences require the agreed express process rather than automatic forfeiture. Registry transfer is not shown.\n- Access follows legitimate role/reason/need and compartmentalization; executive appointment is not a universal-information license.\n- Outcome-focused hours; support/hiring may be used if workload is unreasonable.\n\n## Publishing thread\n- Morenaga completed substantive review of **A Beginner's Guide to Mastering Minaga — Spoiler-Free Edition**.\n- His separate **10% / foreword** thread remains open and is not converted into employment compensation.\n\n## Portrayal\nPractical, knowledgeable, skeptical of spoiler/design leakage and comfortable challenging Phill. Finance employment does not make him automatically agreeable or give him board authority.\n''')

write('canons/ASCENDANT/character_sheets/current/Arnold_Character_Sheet.md', '''# Arnold — Current Pathweave Character Mirror (ASCENDANT)\n\n**Authority:** fast-reference mirror only. The long-form `../Arnold_Character_Sheet.md` controls source-canon portrayal/history subject to its timeline guard; higher-authority ASCENDANT canon controls Pathweave-specific events/knowledge.\n\n**Currentized through:** ALT-CP-20261011-012 / ALT-SYNC-20261011-010.\n\n## Current Pathweave role\n- **Head of Research & Development, Vex Inc.**\n- Salary: **500,000 Credits/year**.\n- Parent equity grant: **0.50%** under the accepted arrangement; registry transfer not shown.\n- R&D authorization: **8,000,000 Credits** total — 2m discretionary research, 2m staffing/infrastructure, 4m Project One reserve. Authorization is not expenditure.\n- May hire within legitimate R&D remit/budget.\n\n## Current research\n- **Project One:** research/schematics for a space-capable vessel using movement concepts analogous to Phill's connection manipulation plus long-range transport. It is not built or flight-tested.\n- No Vex R&D facility has been built. Arnold was reviewing Phill's notes from his existing Fort workshop.\n\n## Knowledge / identity safeguards\n- Real Arnold is not Tiny Arnold. Tiny Arnold's prior existence creates no memories, relationship or identity transfer for real Arnold.\n- Do not import future B-grade/source-canon Arnold facts backward unless the live story legitimately establishes them.\n''')

write('canons/ASCENDANT/character_sheets/current/Umbra_Character_Sheet.md', '''# Umbra / Mistress of Shadows — Current Character Mirror (ASCENDANT)\n\n**Authority:** fast-reference mirror only. `01_Character_Bible.md` controls portrayal/knowledge and `03_Relationship_Map.md` controls relationship status.\n\n**Currentized through:** ALT-CP-20261011-012 / ALT-SYNC-20261011-010.\n\n## Identity / role\n- Dark elf.\n- Founder of the Court of Shadows / Mistress of Shadows.\n- Exact grade, System skill list, knife count/design/properties and hidden powers are unestablished; do not invent them.\n\n## Portrayal\n- Composed, terse, analytical, high-status, dryly amused and rational.\n- Predatory assassin mindset; competitive and actively resistant; acknowledges clean losses.\n- Attraction to Phill is explicit but never means automatic agreement, obedience or loss of agency.\n- Can be playful/affectionate in private without becoming generically soft.\n\n## Phill relationship\n- Mutual attraction; kisses occurred; completed a successful mutually acknowledged first date.\n- Both want a second date, preferably less public; not scheduled.\n- **Not established partners/girlfriend-boyfriend.** Umbra wants to know Phill outside fighting/business before deciding whether it should become serious.\n- Knows Phill has multiple partners and rejects secrecy, side-arrangement framing, “stealing” him, or being an exception negotiated around existing relationships.\n- “Umby” accepted **for Phill only**.\n- Explicitly rejected being categorized as prey.\n\n## Trust / fight history\n- Phill won the bounded Divine-Realm security test and both subsequent serious pursuit spars.\n- Round two's bounded mortality feedback-loop genuinely frightened Umbra. Phill stopped after concession and comforted her. Her boundary: fear can be handled; trust must not become entertainment.\n- Round-one wager transferred ownership of Umbra's knives to Phill.\n\n## Business boundary\n- Vex/Court business and personal Phill/Umbra conduct are separate. No consulting contract is signed. Future official work routes through normal Vex Commercial / Operations / Security / Legal channels.\n\n## Chosen discussion\n- Umbra currently has **no divine Chosen**.\n- She values independent judgment, discretion, responsibility, a Path of one's own, ability to disagree and non-blind mutual trust rather than obedience.\n- If Phill proves his multiple-Blessing theory, she is willing to have a serious future conversation. **No offer, acceptance or current Blessing exists.**\n\n## Knowledge boundaries\n- Knows Phill has multiple partners and broad good communication with them; does not know private partner-chat wording unless told.\n- Knows only observed/disclosed portions of Phill's mechanics, not hidden skill text or internal architecture by inference alone.\n''')

write('canons/ASCENDANT/character_sheets/current/Caleb_Thayne_Character_Sheet.md', '''# Caleb Thayne — Current Character Mirror (ASCENDANT)\n\n**Authority:** fast-reference mirror only. Higher-authority ASCENDANT canon wins.\n\n**Currentized through:** ALT-CP-20261011-012 / ALT-SYNC-20261011-010.\n\n## Identity / role\n- Jake Thayne's younger brother.\n- **Judge of the Court of Shadows.**\n- No exact grade, System power set or further Court rank/title is established here.\n\n## Portrayal\n- Calm, observant, security-minded and dry.\n- Competent first; understated humor rather than pure comic relief.\n\n## Current Phill boundary\n- Court/cake afternoon left Caleb mostly overwhelmed rather than genuinely angry.\n- He specifically disliked being volunteered for a second-date cameo and remaining an audience while Phill/Umbra's affection escalated.\n- Phill apologized; Caleb asked not to have his discomfort treated as entertainment and accepted the apology.\n\n## Knowledge safeguard\n- Caleb **does not know** the later private banana-contract joke. An assistant line implying otherwise was corrected immediately and is not story knowledge.\n''')

print('ASCENDANT CP012 safe canon patch applied successfully')
