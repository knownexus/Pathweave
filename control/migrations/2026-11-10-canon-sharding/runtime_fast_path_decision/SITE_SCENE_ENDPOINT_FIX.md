# Pathweave Site saved-endpoint selector — narrowly scoped backend fix

**Current status: reference implementation and regression tests only. NOT deployed to the Site backend.** Engineering branch work; no story canon, transcript, registry or runtime server mutation.

## Reproduced defect

At immutable GitHub main `15ee59d84228d381ba65e796758bf12a8d0b0df3`, `canons/ASCENDANT/00_CURRENT_STATE.md` Git blob `60db204d827b9861785136a958e18ac60c2eda77` has its **leading current** `**Saved endpoint:**` set to `TX-ASC-20261111-031`, message 0012, **Jake Thayne's lab** with Eve. The document's later `## Resume instruction — ALT-SYNC-20261111-110` corroborates that endpoint.

The connected `Pathweave.get_scene_context` tool instead returned a structured `scene.location` of the **late-night soul-space obstacle course**, text copied from `## Earlier checkpoint endpoint — ALT-CP-20261102-034 (superseded for resumption)`. This older section contains `**When/where:**` and `**Who:**`, which are *historical*, not the current scene. Returning `status: GROUNDED` does not make the derived scene correct.

## Exact backend correction to port

The Python reference `control/tools/check_saved_scene_endpoint.py` demonstrates these fail-closed rules. The managed Site backend can implement them in its own language.

1. Parse the **unsectioned preamble before the first `##`** in the verified `00_CURRENT_STATE.md` source. Require **exactly one** `**Saved endpoint:**`, with a single exact TX package ID and message ordinal. This is the active saved endpoint. `Current checkpoint` is *not* necessarily the latest endpoint; a later sync can advance the endpoint without creating a checkpoint.
2. Read the latest active `## Resume instruction` section, if present. Its `**Exact endpoint**` TX ID / ordinal must match the leading saved endpoint. Its `**Location:**` must be consistent with the saved location. A mismatch **blocks** generation of an actionable derived scene.
3. Never populate current `scene.location` or roster from `## Earlier checkpoint endpoint`, archived state, `**When/where:**` or `**Who:**` under a superseded section. Historical headings are available for older-callback evidence only.
4. If a derived scene points to a superseded location, reject it; when the summary is unclear, mark it **unverified** instead of guessing. Provide the authenticated current-state source and latest resume instruction to the caller; no `GROUNDED` scene approval from the obsolete summary.
5. Saved GitHub state can still lag **unsaved visible conversation events**. The latest saved endpoint is the persistent floor, not permission to discard more recent in-chat progress. Keep PENDING ledger, knowledge/consent boundaries, naming rules and other bootstrap requirements intact.

**Known regression:** the existing Site output must change from soul-space / obstacle-course location to Jake Thayne's lab, with the saved TX endpoint above. The scene participants and narrative state must be derived from current grounded text and known unsaved conversation, not the old `Who` list.

## Tests included in the engineering branch

`control/tools/test_check_saved_scene_endpoint.py` uses Git's immutable saved-state blob at the pinned main SHA, plus synthetic examples. Its 11 tests require:

- Rejection of the **actual** erroneous soul-space summary and recognition of `TX-ASC-20261111-031` msg 0012 in Jake's lab.
- Acceptance of a matching location only as **structural consistency**, not RP or private-knowledge authorization.
- Superseded historical `When/where` never winning against newer saved endpoint.
- Conflicting resume TX IDs or locations fail closed.
- Duplicate/missing leading saved endpoints fail closed; no fallback to an earlier checkpoint.
- Unknown/missing scene summaries trigger review, not an imagined current scene.
- A missing explicit saved location or malformed source/candidate fails closed.

Run the branch CI or:

```bash
# Requires the exact observed historical Git commit object to be fetched:
python control/tools/test_check_saved_scene_endpoint.py
```

## Deployment blocker and verification gate

The connected Pathweave plugin release **v1.1.5** contains a *caller-side safeguard* that instructs the assistant to reject stale `scene` summaries. The published plugin package contains skill/configuration guidance, **not the Site's server implementation**. No Site source-edit/deploy tool is available in this conversation, and `knownexus/Pathweave` contains no `get_scene_context` server implementation. Therefore these Python files cannot directly patch the managed Site runtime.

Once the Site backend source is accessible, port the tested selector into the actual `get_scene_context` scene extraction logic, deploy with its own test suite, and confirm a new **live connected tool call** produces a correct same-SHA scene summary. Until then, **backend bug remains OPEN**, and use the v1.1.5 caller-side guard and original current-state text for RP.

This is a small correctness repair, **not** a restart of the 4a–4m retrieval optimisation framework. Do not merge the experimental index/sharding pipeline or alter canon as a workaround.
