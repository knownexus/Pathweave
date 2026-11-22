# Read-only API and browser Codex

[Discovery index](../../DISCOVERY.md)

## Read-only discovery API (Phase 6)

The stdlib discovery_api service exposes current indexed discovery and
selected archived queries over JSON HTTP. It is a private owner-facing
developer service: no write route, arbitrary SQL, file read, external Git
query, remote binding, or character knowledge grant. It is NOT a deployed
or production-hardened Internet service. Keep the bearer token private;
do not expose the port through a public proxy or tunnel.

Build the intended revision first, then configure a random bearer token
of at least 32 printable ASCII characters in PATHWEAVE_DISCOVERY_TOKEN.
Do not put credentials in a URL, committed file, browser storage, or logs.

    PYTHONPATH=runtime python -m pathweave_runtime.discovery_api --db .git/pathweave-discovery.sqlite --commit <indexed-full-sha> --port 8765

The service binds exclusively to 127.0.0.1. Every GET, including health,
requires Authorization: Bearer <token>. Host must be localhost or
127.0.0.1 with the actual service port; foreign origins are rejected,
no CORS headers are emitted, and all responses disable caching. No
request/response body or query is written to access logs. The token is
supplied by the host environment, not a query parameter. Single-threaded
local transport and SQLite query budgets limit accidental resource use.

    curl -H "Authorization: Bearer $PATHWEAVE_DISCOVERY_TOKEN" 'http://127.0.0.1:8765/v1/search?q=Shadownet&canon=ASCENDANT&limit=10'

All successful responses wrap data with api_version, indexed_commit and
authority=discovery_only. Every request opens one read-only SQLite
transaction; if the index's current commit no longer equals the launch
commit, the service returns 409 until explicitly restarted at the
intended revision. Historical recorded_at is a separate full SHA in
the archived projection; data.commit then denotes the historical
revision. A historical revision is not available simply because Git has
it. Current full-text search does not search historical versions.

Routes (GET only; optional canon defaults to registry primary):
- /v1/health (current commit, canons, schema and route list)
- /v1/search: q required; canon, kind, role, package, include_shared,
  phrase, limit
- /v1/record: path and locator required; canon, include_shared.
  Reads only the exact existing indexed record, never a disk path.
- /v1/entities: canon, name, scope, limit
- /v1/events: canon, family, participant, entity_id, tag, event_id, kind,
  status, limit
- /v1/relationships: canon, entity_id, other_id, limit
- /v1/knowledge: canon, entity_id, fact_id, q, limit
- /v1/temporal-nodes: canon, node_id, kind, limit, offset
- /v1/chronology: left/right required; canon, basis
- /v1/temporal-revisions: limit, offset
- /v1/temporal-assertions: canon, subject, predicate, recorded_at, limit, offset
- /v1/fact-at: subject/predicate/event required; canon, recorded_at
- /v1/compare-assertions: before/after required; canon, subject, predicate,
  limit, offset
- /v1/knowledge-history: canon, holder, fact, recorded_at, limit, offset
- /v1/knowledge-at: holder/fact/event required; canon, recorded_at
- /v1/branch-history: recorded_at
- /v1/branch-matches: canon, node_id, other_canon, recorded_at, limit, offset
- /v1/compare-branches: left_canon/left_event/right_canon/right_event/
  subject/predicate required; recorded_at, knowledge

Booleans are literal true/false. Limits 1–100, offsets 0–100000;
text is bounded and search queries permit at most 32 word terms.
Unknown, repeated, malformed and unsupported parameters fail closed.
Responses over 2 MiB fail with 413; narrow the query, not the evidence.
The point-query endpoints retain provenance, conflicts and uncertainty
from the runtime. Unresolved is a successful result, not an HTTP error.
Errors are JSON with api_version and error.code/message; they do not echo
raw inputs or SQL diagnostics. Current query results are discovery-only
even when returned from a verified exact transcript or historical archive.
No HTTP service has been deployed by the development workflow.


## Codex browser interface (Phase 7a)

The local discovery API also serves a static Codex shell at
http://127.0.0.1:8765/codex/ (or the configured port). Start the existing
API with the intended index commit and environment bearer token. Open
that address in a browser; enter the token in the unlock form. The token
stays in tab memory, never in a URL, cookie, local/session storage, or
generated HTML. Lock or reload discards it. The shell and its two assets
contain no private corpus data; every API query still requires bearer
authorization. Assets have a fixed allowlist, strict content security
policy, no third-party JavaScript, and no external resources.

The interface exposes search with source filters, source record
inspection, identity and alias discovery, event browsing, relationship
and knowledge evidence, temporal milestones, fact and skill histories,
historical point queries, revision comparison and branch comparison.
Entity cards link to scoped relationships, knowledge, history and events.
History cards link to point queries. Canon changes invalidate previous
results and pending source requests. All evidence is rendered as plain
text, not interpreted as HTML or Markdown. Full JSON and provenance
remain inspectable. List endpoints with offset support offer pagination;
other list endpoints return a bounded first result set. No invented
ordering or character knowledge is generated by the interface.

The shell is local-only, not a deployed Internet application. No
automatic GitHub pulls, index rebuilds, writes, review approvals or
semantic/vector search. Current-state authority still lives in main.
CI exercises asset serving, credential/host protections and API
fixtures. Browser interaction and accessibility still need manual or
browser-automation verification before production use.


## Codex character profiles and browser checks (Phase 7b)

GET /v1/profile requires entity_id, optional canon, alias scope and
limit (sections per document, 1–100). Profile is an indexed discovery
route, not a new compiled character authority. Uses the canonical-name
sheet naming convention only within the selected canon. Current mirrors
are listed first among mirrors; matching older duplicates receive the
superseded_mirror role and no present-status section previews. The
explicit Phill/Mira stat sheet routes precede mirrors. Missing or
ambiguous routes are not reconstructed. Sections have exact indexed
locators and blobs, and open through the existing record endpoint.
Coverage counts distinguish relationship pairs, current effective
knowledge facts, historical assertions, knowledge transitions and
indexed events. Zero means zero indexed results, not absence in canon.

Character results open profiles directly; profile coverage cards link
to corresponding scoped queries. Profile sections open in the existing
source inspector. Historical point results present supporting and
uncertain evidence separately; raw structured provenance remains
available. Lock clears visible and hidden query inputs, revision and
results; pagehide clears the tab on navigation/back-forward caching.
Pagination keeps the displayed offset aligned with the requested page.
No additional credentials or external assets.

CI uses a test-only pinned Playwright package and Chromium on the 3.12
job after the private corpus smoke test. tests/browser/codex_smoke.py
runs a real local service, tests unlock failure/success, search and
source inspection, profile navigation, real historical race and belief
queries, canon invalidation, literal markup rendering, mobile overflow,
memory-only authentication and lock/reload. Browser traffic is restricted
to the loopback service. Dependency/browser installation uses the CI
package/download services, but no private corpus is uploaded. No
screenshots, traces or private browser artifacts are retained. This is
a smoke test, not a complete usability, accessibility or penetration
test. Local runtime remains standard-library-only.
