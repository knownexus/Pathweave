# Phase 4m — multi-source claim dossier and scoped conflict review

**NO-GO for runtime answers, live canon writes, private disclosures or automatic semantic adjudication.** All artifacts remain on `work/canon-sharding-2026-11-10` and are non-authoritative.

## Why

Phases 4k and 4l validate a candidate's source path, Git SHA, section, subject heading and possible PENDING/retcon overlaps. They cannot yet compare **two or more competing assertions about the same narrowly scoped fact**, especially where a stat sheet, Character Bible, pending ledger entry, retcon or original transcript has different weight and knowledge visibility.

The live ASCENDANT rules prioritize explicit Phill/Mira stat-sheet values for mechanics; Character Bible portrayal and knowledge, Relationship Map, current state and scoped PENDING changes all have their own mandatory authority roles. A PENDING ledger entry can override stale long-term canon **only for exactly the facts it changes**. MERGED records cease to override updated canon. Retcons need their exact owner-approved scope checked before choosing a replacement. Source-model access to private text is **not** in-character knowledge or permission to disclose it.

## Phase 4m tool

`control/tools/assemble_canon_claim_dossier.py` creates a **cryptographically grounded, multi-source review dossier** for one declared claim scope.

The caller provides:
- An expected `main` commit SHA and one target claim scope defined by four exact, reviewer-declared strings: `subject`, `predicate`, `context_id`, and `time_scope`.
- Between two and eight evidence cards. Each has a distinct ID, its **own** four-field declared scope, a short value label and an exact source citation: path, source Git blob SHA, heading line and a literal evidence anchor.
- A separate knowledge-context hypothesis: actor, communication channel and uncertain access classification. Only `unknown`, `possibly_permitted` and `possibly_restricted` are accepted; an input cannot claim `approved`.

**All scope keys, subject labels, value labels and channel assertions are untrusted reviewer hypotheses.** The program cannot establish that two differently worded assertions mean the same thing. It can only compare their *declared* keys and literal value-label digests.

Steps:
1. The first card passes Phase 4k's **real read-only authenticated GitHub** handoff, which verifies fresh `main`, canonical registry selection, ten mandatory authority/knowledge source blobs, the source SHA and its heading.
2. Each further card is independently located in the **same immutable Git commit tree**; its expected Git blob is checked and its bytes downloaded and verified by Git SHA. No separate or moving `main` is used. A final HEAD read rejects drift after the added source reads.
3. For every card, bound its exact heading section or reference document, require the claimed literal evidence anchor to be inside that scope, and reject an explicit mismatched heading subject. A matching heading does **not** prove semantic relevance.
4. Compare **exact declared scope keys** and hash the value labels without printing their contents. A different label digest within the same declared scope raises `HOLD_COMPETING_SOURCE_ASSERTIONS`; equal digests do not establish truth.
5. Source paths determine **review priority classes**, never caller-supplied rank. Stat cards trigger mechanical-value priority review. Current state, Character Bible, Relationship Map, original transcript, reference mirrors, ledger and retcons have distinct review classes. Ledger statuses are read from their actual section (`PENDING`, `PARTIAL`, `MERGED`, or `UNPARSED`).
6. Potential same-scoped PENDING/PARTIAL records and owner-retcon sources are flagged for manual priority review. MERGED entries are listed separately and **never treated as a fresh overriding delta**.
7. Return only metadata (path, source blob SHA, section bounds and digests, scope/rejection flags, review classifications) and an explicit checklist. No source prose, claim labels, RP answer, consent determination, character knowledge or source-authority winner is returned.

### Safe outcomes

| Synthetic scenario | Result |
|---|---|
| Current mechanical stat and stale Bible labels differ | Hold competing assertions; flag stat priority, **no chosen value** |
| Same-scope PENDING versus older source | Hold competing assertions; flag exact PENDING record |
| MERGED ledger record | Explicitly separate; never reactivate it as an overriding pending entry |
| PENDING record about a different event/time | Mark out-of-declared-scope, **do not override the target** |
| Owner retcon conflicts with another source | Flag retcon scope and owner approval review; no implicit winner |
| Mira question with Phill heading | Reject explicit wrong-subject citation |
| Anchor exists only in adjacent section | Reject out-of-section literal citation |
| Two identical reviewer value labels | Hold semantic and knowledge review; **never infer confirmed truth** |
| Private Vex/other channel review hypothetically 'permitted' | No disclosure, consent or character knowledge grant |
| Missing/stale Git SHA, source corruption, moving main or forged approval flag | Fail closed |

## Command

Use a secure read-only GitHub token `GH_TOKEN` or `GITHUB_TOKEN`. The request JSON must live outside the repository and must not be logged if it contains private quotations. Example *synthetic* request shape:

```json
{
  "expected_main_sha": "REPLACE_WITH_FRESH_40_CHARACTER_GIT_COMMIT_SHA",
  "target_scope": {
    "subject": "Mira",
    "predicate": "synthetic-cake-fact",
    "context_id": "TEST-EVENT",
    "time_scope": "TEST-ERA"
  },
  "evidence_cards": [
    {
      "id": "example_bible",
      "scope": {
        "subject": "Mira",
        "predicate": "synthetic-cake-fact",
        "context_id": "TEST-EVENT",
        "time_scope": "TEST-ERA"
      },
      "value_label": "synthetic-value-a",
      "path": "canons/ASCENDANT/01_Character_Bible.md",
      "source_blob_sha": "REPLACE_WITH_SAME_COMMIT_SOURCE_BLOB_SHA",
      "heading_line": 2,
      "evidence_anchor": "REPLACE_WITH_EXACT_PINNED_SOURCE_TEXT"
    },
    {
      "id": "example_stats",
      "scope": {
        "subject": "Mira",
        "predicate": "synthetic-cake-fact",
        "context_id": "TEST-EVENT",
        "time_scope": "TEST-ERA"
      },
      "value_label": "synthetic-value-b",
      "path": "canons/ASCENDANT/02b_Mira_Stat_Sheet.md",
      "source_blob_sha": "REPLACE_WITH_SAME_COMMIT_SOURCE_BLOB_SHA",
      "heading_line": 2,
      "evidence_anchor": "REPLACE_WITH_EXACT_PINNED_SOURCE_TEXT"
    }
  ],
  "knowledge_context": {
    "actor": "Jake",
    "channel": "unknown",
    "reviewer_access_hypothesis": "unknown"
  }
}
```

```bash
python3 control/tools/assemble_canon_claim_dossier.py \
  --request-json /private/path/synthetic-review.json

# No real token/network or live canon mutation:
python3 control/tools/test_assemble_canon_claim_dossier.py
```

**Note:** The JSON example uses placeholders, so it does not itself pass source validation. The actual runner must first acquire the main commit and each source SHA from authenticated GitHub.

## Scope and limitations

This tool is an **evidence and collision detection harness**, *not an AI semantic judge*. A mismatch between two user-supplied value labels is not evidence of a real contradiction unless a qualified reviewer confirms that both passages address the same fact, time, context and subject. An identical label is not proof of agreement. The full source authority text must still be interpreted, and additional sources may be absent entirely. No archived ledger PENDING item or transcript gap is cleared by an empty result.

This phase was developed against pinned `main` `15ee59d84228d381ba65e796758bf12a8d0b0df3`, using synthetic mock GitHub trees to test exact input contracts. The standalone Python GitHub client still needs a securely credentialed private-repo integration run; CI validates synthetic transport shape, not live latency or uptime. No independent blind semantic review corpus was created here.

Next: collect independent review decisions and disaggregated adjudication metrics for **same fact/same scope**, **superseded exact scope**, and **explicitly unknown audience knowledge**; then test a full evidence packet end-to-end in a protected environment. Open review queues remain **26 nonappend** groups and **116 mixed-owner** groups. No physical authority sharding or RP runtime cutover is justified.
