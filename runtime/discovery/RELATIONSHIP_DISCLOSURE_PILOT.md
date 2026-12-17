# Relationship and disclosure pilot

Source review pinned to 43891efbd878c587e43acc92c405956541cf3ae4. Derived private discovery annotations only.
Ten milestones, eleven order constraints, two relationship validity intervals
and twenty-one holder-specific knowledge transitions. No canon writes.

The first proposal (TX-ASC-20261109-009) changes the engagement predicate from
not_engaged to engaged_not_married. The earlier marriage wish was not a
proposal. The later Realm proposal (Mira present) and Umbra's reciprocal
proposal reaffirm the same relationship; neither creates a new engagement
or marriage. The relationship value remains independent of every other
partner's consent and status. No wedding date, legal marriage or hierarchy
inferred.

Knowledge fact phill-umbra-engagement: Phill and Umbra know their own
engagement, Jake Thayne and Caleb explicitly witnessed it, and Mira, Eve,
Villy, Artemis and Art are later explicitly told (exact proposal and selected
disclosure shards; authoritative timeline and relationship map for remaining
routes). Art was told last among partners. Villy/Viridia disclosure is an
event; no Viridia transition because the current identity graph lacks a
dedicated verified ID for her. No automatic public disclosure, inference about
bystanders, or knowledge of private proposal details. Before a recorded
transition, return UNRESOLVED rather than infer that nobody knew.

Knowledge fact phill-actual-a-race: Phill knows the true racial identity at
completion. The subsequent elven return is a distinct milestone. Jake's
spoken response and current save's explicit collective belief establish Elf
as a belief for the indexed study attendees, not as a true racial fact. Eve
is Nevermore (one holder); no aliases/cover identities create extra people.
Tonken and Bobo are not automatically assigned independent entity IDs. Caleb
is not given a belief or knowledge state. No current-state knowledge grant
is changed. The current save's group statement applies only at its recorded
endpoint, not the general inference that attendance implies belief.

Evidence anchors from dated narrative timeline sections are reviewed story
sequence relationships, not an automated date sort. The original progression
pilot and skill pilot provide the preceding and succeeding connected events.
The partial-order engine returns unresolved for unsupported comparisons.
Open engagement interval is reviewed as of pinned source SHA, not a claim
about future canon. No other relationship or disclosure histories are implied.

Example query:
  PYTHONPATH=runtime python -m pathweave_runtime.discovery knowledge-at \
    --db .git/pathweave-discovery.sqlite --holder JAKE_THAYNE \
    --fact phill-actual-a-race --event EVT-PHILL-ELVEN-RETURN
Expected BELIEVED Elf (A), whereas fact-at --subject PHILL --predicate race
at the same event returns Eidolon (A).

CI provenance correction: the first-proposal package is a registered immutable
live_capture_chunk, but the current temporal importer accepts only transcript
classification exact. Anchor the proposal and the couple's own knowledge to
the authoritative Relationship Map's accepted-proposal quotation instead.
The original package is a review route, not an imported exact anchor.
