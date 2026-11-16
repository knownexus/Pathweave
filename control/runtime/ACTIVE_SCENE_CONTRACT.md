# Pathweave active-scene reliability contract (development proposal)

**Status:** experimental, non-canonical runtime aid. This does not replace 00b, 00d, ASCENDANT authority, or the transcript boundary rules. It does not authorize story/canon writes. A caller-maintained snapshot is **not** independent server storage.

## One scene state, two distinct clocks

Maintain (A) a SHA-pinned durable saved endpoint from get_scene_context and (B) the **accepted visible in-chat delta since that endpoint**. Never overwrite either with the other. 00_CURRENT_STATE remains the last durable save until an explicitly authorized checkpoint. If an older get_scene_context derived location disagrees with the saved endpoint field, prefer the source field (existing bounded-turn rule). If it disagrees with *newer visible events*, use those events for the active scene; preserve the saved origin for audit.

Use the example JSON in examples/ascendant_training_hall_20261116.json as the shape of a compact snapshot, not as live authority. Retain in chat a monotonically increasing *local turn marker*, source provenance and the last reviewed events. Stage only observed changes, never a proposed draft. Summarize accepted activities and protected constraints in as few words as possible. All privacy facts must distinguish narrator evidence from characters who actually know.

## Runtime procedure (no new routine tool calls)

1. Reuse the existing SHA/grounded authority and active snapshot.
2. Parse the entire user turn, including unprefixed spoken text after italic actions, retcons and private communications.
3. Apply explicit owner corrections immediately, leaving a source note. For meaningful changes update the compact scene delta: locations/presence, active activity, mechanics, private knowledge, promises and pending decisions.
4. Before displaying a draft, compare **each action and knowledge claim** to this state and directly available recent dialogue. Run the existing plugin validate_draft normally; RETRIEVE/SEMANTIC_REVIEW_UNAVAILABLE is not an approval. Do a human/model semantic review of identity, relationships, re-asking known information, voice, unsupported invented history, privacy, callbacks, mechanics and Phill's agency.
5. If an explicit source-backed constraint conflicts with the proposed draft, revise **once**. If essential evidence is unresolved, give focused OOC uncertainty rather than inventing it. Do not introduce a new scene beat to hide a known mistake.
6. After a reply is actually visible, append only its accepted events. Do not treat unpresented draft or hidden reasoning as historical evidence. Do not create a checkpoint unless requested.

No model call, hooks, background jobs, external API or auto-save are implied by this procedure. The scene snapshot may be lost on context compaction; preserve it through existing handoff/checkpoint tools when warranted. This is a reliability aid, not a promised enforcement guarantee.

## High-risk transition checklist

- Enter/leave: who moves, from where, to where? Is the transition visible or clearly grounded?
- Exercise: does an action obey the specific target's actual mechanics? Distinguish Valdemar's twelve untouchable severed shadows from separate Shadow Valdemar.
- Knowledge: was the actor a witness, later told, or recipient? Private Vex and reader exposition are not shared knowledge.
- Commitments: does Phill need to decide or ask? Intention is not acceptance.
- Equipment/environment: distinguish proposed simulated schematics from built installations; do not convert testing plans into completed construction.
- Voice: character continues their own activity, not a turn-taking committee delivering exposition.
- Corrections: user corrections remain active until explicitly superseded; do not use mirror/reference phrasing to undo them.

## Optional bounded lexical hotspot check

The tool control/tools/scene_continuity_guard.py evaluates source-labelled regex hotspots in a **trusted** scene fixture. It yields **REVIEW_REQUIRED**, never a semantic PASS/BLOCK. Its only claim is that known risky wordings were spotted. A clean result has no evidentiary value for unrecognised paraphrases. Do not run it routinely via remote tool calls: CI/regression use only unless a targeted disputed draft warrants checking.

## Deployment boundary

This file is staged on a GitHub development branch. The installed Pathweave skill and Site backend are separate release surfaces. Updating these docs does **not** update that installed plugin. Once tests pass, port the short operating rules into the editable Pathweave plugin skill through its owning source/deployment process; preserve the existing bounded-tool limit. Do not claim this is live merely because GitHub branch CI passes.
