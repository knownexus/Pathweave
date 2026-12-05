# Continuity regression tests

These tests turn observed Pathweave drift into permanent executable checks.

Coverage currently includes identity/personhood and scoped aliases, PENDING classification, character/relationship bundles, conservative tri-state knowledge, targeted knowledge evidence, callback routing/guards, immutable transcript evidence with manifest-hash verification, current-vs-snapshot mechanics, mandatory runtime-rule grounding, bounded live-session history, independent draft annotation, deterministic player-agency and continuity validation, evidence-fed regeneration, semantic critic JSON parsing, provider-neutral model-role routing, end-to-end runtime assembly, local Git pinning/CLI behavior, executable historical drift scoring, and generation orchestration.

The independent-annotation regressions prove that a generator cannot bypass hard validation by omitting a dangerous claim from its own sidecar. Knowledge annotations must carry a human retrieval query; when no existing fact ID is known, the parser derives a stable synthetic `KQ-*` ID rather than trusting a model-invented identifier.

Knowledge-retrieval regressions enforce the key boundary: semantically equivalent queries may resolve through an already-explicit `KnowledgeAssertion`, explicit unknown remains unknown, unrelated facts stay unresolved, and even hash-verified transcript evidence cannot automatically grant character knowledge. Generation regressions verify that a resolved `KNOWN` fact is injected into the retry context, a resolved `UNKNOWN` fact becomes a deterministic leak block, and unresolved evidence emits no draft.

Rule-bundle regressions verify that ordinary generation receives pinned project-session rules, File-07 roleplay formatting/continuity rules and ASCENDANT communication invariants; missing mandatory sources leave the bundle incomplete. Model-adapter regressions additionally reject a manually asserted completeness flag when the required source authorities are absent.

Session regressions keep one runtime instance alive across turns and verify chronological user/assistant carryover, bounded message retention, current-user visibility during generation/review, and the crucial negative case: a draft blocked for invented Phill consent never enters later session history. The semantic-critic and generation-prompt tests independently confirm that the same tail reaches both stages and that OOC/session corrections are framed as runtime evidence rather than story events.

Session/CLI regressions assemble a full runtime from a pinned canon fixture, refuse missing mandatory rules before any model call, create a real temporary Git commit to verify the reported grounding SHA, and exercise the subprocess `generate → annotate → critic` path without printing receipts or failed drafts as narrative output.

Eval-runner regressions verify that expected labels and corrected behavior are withheld from the critic prompt, explicit authority paths are read at the pinned SHA, malformed reviewer output becomes `CRITIC_FAILURE` rather than aborting the suite, exact-category scoring penalizes both missed and extra labels, and per-category precision/recall is computed from the full corpus. Eval-CLI regressions dirty the working-tree benchmark after committing it and prove the requested commit's case definition is still used.

Callback regressions prove that candidate/model output cannot self-certify exact-source verification; only runtime-registered, hash-verified evidence can satisfy the deterministic gate.

`cases/historical_drift.json` is the initial machine-readable regression corpus. It captures known-information re-asks (including Phill's fox association), Academy cover/person substitution, Jake and Caleb caricature, Umbra relationship-familiarity regression, and private-knowledge leakage. These are evaluation specifications, not a new canon layer.
