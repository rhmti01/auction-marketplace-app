# Workflow Specification: API & Cross-Stack Contract Change Lifecycle (`contract-change-lifecycle`)

> **Layer:** Universal Base (`MANIFEST.yaml` -> `components.workflow_specs` -> `contract-change-lifecycle.md`)
> **Portability:** Runtime-neutral, project-agnostic workflow specification consuming `.agents/MANIFEST.yaml` and `.agents/project/profile.yaml`. Not an Antigravity `.agents/workflows/` file, skill recipe, or runtime adapter binding.

---

## 1. Identity, Purpose, and Invocation Trigger

- **Canonical Workflow ID:** `contract-change-lifecycle`
- **Workflow Title:** Contract-First Cross-Stack Interface Lock, Change, and Parity Lifecycle
- **Resolved Profile Contract:** `.agents/MANIFEST.yaml` -> `components.project_profile` (`profile.yaml`)
- **Primary Upstream Roles:** `Contract Proposer` / Cross-Stack Task Implementer(s), `ui-implementer` (client consumer when authorized), `code-reviewer`, `contract-auditor` (`components.roles`), and mandatory **Dual Human Co-Signers** (`Project Lead` + `Backend & Cross-Stack Co-Owner`)
- **Purpose:** Guarantee contract-first cross-stack alignment between server producers and client consumers by locking interface definitions before concurrent implementation, preventing invented endpoints/payloads/auth rules, and verifying parity through automated cross-layer tests.
- **Invocation Trigger:** Triggered whenever a task introduces, modifies, or deprecates shared server-client API contracts, URL routing conventions, request/form validation schemas, response/error envelopes, authentication/CSRF session semantics, serialization formats, or cross-domain integration hooks.
- **Execution Gate Notice:** Drafting *non-binding* contract proposals for human review is permitted during planning; however, **locking an authoritative contract OR implementing contract-dependent producer/consumer code is strictly blocked** whenever required entries in `profile.yaml:decision_gate.registry_path` carry `blocking_status` or contract specs in `profile.yaml:ssot_docs` remain `DRAFT`.

---

## 2. Required Inputs and Preconditions

### Required Contract Change Inputs
- **Tracked Contract Issue / Task Reference:** Unique Task ID and tracked cross-stack contract issue targeting shared scope.
- **Targeted Interface & Rule Mapping:** Impacted feature/page IDs, cross-domain interaction hooks, domain business rules, and acceptance criteria (`AC-*`).
- **Decision Lock Audit List:** Explicit inventory of all relevant entries in `profile.yaml:decision_gate.registry_path` distinguishing closed/approved decisions from `blocking_status` items.
- **Interface Change Specification Candidate:**
  - Endpoint path/method or shared schema identifier and versioning rules,
  - Request payload / form field validation bounds and authoritative server-derived fields (never client-trusted ownership, prices, or timestamps),
  - Canonical response & error envelopes (`success`, list/pagination, validation field errors, auth/permission/conflict/not-found HTTP statuses and stable machine error codes),
  - Authentication, session/cookie, and anti-CSRF token/header/origin topology,
  - Datetime, timezone, numeric/currency precision, nullability, and privacy masking rules,
  - Consumer client routes, local state feedback requirements, and backward-compatibility / breaking-change impact,
  - Explicitly bounded `Allowed-Files`, `Forbidden-Files`, and `Database-Impact`.

### Mandatory Preconditions (Strict No-Guesswork Gates)
1. **Closed Transport & Envelope Decisions:** No runtime endpoint, error envelope, auth/CSRF topology, serialization format, or retry policy may be finalized or coded while governing decisions in `decision_gate.registry_path` remain `blocking_status`.
2. **Document Approval Separation:** `DRAFT` contract specs never authorize producer/consumer feature implementation; specs must transition cleanly to `APPROVED` by explicit human decision before implementation subtasks unlock.
3. **Dual Co-Ownership Rule:** Contract locks and breaking changes spanning backend producers and frontend consumers require explicit approval from **both** cross-stack human owners (`profile.yaml:project.team_size: 2` alignment); neither side may mutate a shared contract unilaterally.
4. **No Prohibited Stack Leakage:** Contract designs must honor `profile.yaml:forbidden_dependencies` and approved architecture boundaries (`ssot_docs`).

---

## 3. Explicit Outputs and Completion Evidence

- **Stage A (Contract Lock / Spec Update Deliverable, when locking specs):**
  - Human-reviewed and approved contract artifact (updated `APPROVED` contract documents, canonical schema definition, and decision-closure records where resolved by human owners — zero undocumented assumptions).
  - Unambiguous list of unblocked downstream producer and consumer tasks (`Allowed-Files` separated cleanly by layer).
- **Stage B (Cross-Stack Producer / Consumer Implementation Deliverable, once Stage A is `APPROVED`):**
  - Scoped backend handler/form/serializer/service changes and/or client transport/form-mapping/state changes strictly within task `Allowed-Files`.
  - Automated parity tests verifying:
    - Request validation & server-error field key alignment between producer and consumer,
    - Non-HTML structured machine error responses on unauthenticated, unauthorized, and CSRF-invalid requests (zero silent redirect HTML leaks on JSON endpoints),
    - Privacy/anonymity masking and zero client-controlled override of server-authoritative fields,
    - End-to-end integration verification via active `profile.yaml:verification_entrypoints` (`backend`, `frontend` when non-null/active).
- **Audit & Review Evidence:** `code-reviewer` (`PASS`) + read-only `contract-auditor` (`PASS`, `0` auditor edits) + dual human co-owner PR review.

---

## 4. Participating Agent Roles and Separation of Duties

| Participant Role | Source Definition | Stage Ownership | Explicit Boundaries & Authority |
|---|---|---|---|
| **Contract Proposer / Implementer** | Authorized cross-stack / layer developer (`ui-implementer` for UI client slice when unblocked) | Stages 1, 2, 3 | Analyzes dependencies, drafts candidate contract diffs clearly marked `PROPOSED` until human sign-off; once `APPROVED`, implements only authorized layer `Allowed-Files` and parity tests. **Cannot** unilaterally approve decisions, change `DRAFT` -> `APPROVED`, or mutate unscheduled layers. |
| **`code-reviewer`** | [code-reviewer.md](../roles/code-reviewer.md) | Stage 4 | Verifies server-authority enforcement, CSRF/auth JSON boundary behavior, validation/error mapping parity, concurrency safety, and executes active non-destructive `verification_entrypoints`. |
| **`contract-auditor`** | [contract-auditor.md](../roles/contract-auditor.md) | Stage 5 *(read-only)* | Mandatory read-only gate verifying `0` `blocking_status` decisions relied upon, `APPROVED` spec lock, strict schema/envelope parity across producer & consumer, zero field leakage, containment, and test assertion strength. |
| **Dual Human Co-Signers** | `Project Lead` + `Peer Co-Owner` (`project.team_size`) | Stages 1, 2, 6 *(mandatory)* | Close `blocking_status` decisions in `decision_gate.registry_path`, promote specs to `APPROVED`, grant mandatory dual sign-off on contract changes, and approve PR merge into `target_branch`. |

---

## 5. Execution Stages and Handoff Rules

### Stage 1 — Decision-Gate Audit and Contract Gap Identification (Read-Only)
1. Load `.agents/MANIFEST.yaml` -> `profile.yaml` (`ssot_docs`, `decision_gate`, `forbidden_dependencies`, `verification_entrypoints`).
2. Inspect affected endpoints/operations, forms, responses, auth/CSRF semantics, and client consumers in `ssot_docs`.
3. Check every required decision in `profile.yaml:decision_gate.registry_path`:
   - If the task asks to **implement runtime API/client behavior** and any required decision is `blocking_status` (or spec is `DRAFT`), emit `<decision_gate.stop_token>: <ID>` and stop immediately without writing implementation code.
   - If the task is an explicit **human-requested contract design/review task** aimed at proposing decision choices for closure, draft structured options without assuming or auto-closing any choice.
- **Stage 1 -> Stage 2 Handoff:** Decision dependency table + impact matrix across producer, consumer, schema (`Database-Impact`), and privacy/security rules.

### Stage 2 — Contract Specification Lock and Dual Human Sign-Off
1. Cut a clean branch from `git_governance.target_branch` (`allow_stacked_branches: false`).
2. Author or update the contract specification and formal decision-closure inputs strictly inside authorized contract documentation paths (`Allowed-Files`), matching approved architectural principles.
3. Obtain explicit **Dual Human Sign-Off** from both cross-stack owners closing relevant `blocking_status` decisions and marking the contract spec `APPROVED`.
- **Stage 2 -> Stage 3 Handoff:** `APPROVED` contract lock ref + closed decision IDs + disjoint per-layer `Allowed-Files` for Stage 3 implementation (may run as this PR's next stage only if implementation is explicitly in scope; otherwise stop after contract PR merge cleanly).

### Stage 3 — Producer / Consumer Implementation and Cross-Stack Parity Tests
*(Executes ONLY after Stage 2 contract lock is `APPROVED` and required decisions are closed.)*
1. Implement backend handler/form/error envelope changes and/or frontend Fetch/form/state consumer changes strictly inside authorized `Allowed-Files`, matching locked field names, HTTP status codes, headers, CSRF/session rules, timestamps, and error mappings verbatim.
2. Ensure no client-side payload field can override server-derived authority, no HTML auth/CSRF error leaks occur on structured API endpoints, and no failed mutation silently auto-replays after re-auth unless explicitly authorized.
3. Add producer tests, consumer component tests, and cross-stack parity / browser integration tests without skipping or weakening baseline tests.
4. Execute applicable active `profile.yaml:verification_entrypoints` post-final-edit (labeling any `null` / deferred entrypoint honestly as `NOT VERIFIED / DEFERRED`).
- **Stage 3 -> Stage 4 Handoff:** Exact contract diff vs. `APPROVED` spec + parity test matrix + post-final-edit command outputs.

### Stage 4 — Technical Parity & Security Verification (`code-reviewer`)
1. `code-reviewer` audits both contract compliance and runtime safety: auth/CSRF enforcement, JSON error handling, race/idempotency guarantees on retries, server-side input validation, and client state error mapping.
2. Re-runs active non-destructive verification suites post-final-edit and confirms zero `forbidden_dependencies`.
- **Stage 4 -> Stage 5 Handoff:** `Technical Review & Verification Report` (`PASS`; any defect returns cleanly to Stage 3).

### Stage 5 — Independent Read-Only Contract Audit (`contract-auditor`)
1. `contract-auditor` verifies verbatim parity against the locked `APPROVED` contract across `contract-auditor.md` Section 12 gates:
   - Decision locks closed & specs `APPROVED`,
   - Zero undocumented fields, status codes, or ad-hoc envelopes,
   - Zero unauthorized PII/identity disclosure or client-trusted authority fields,
   - `100%` `Allowed-Files` containment & `0` assertions weakened,
   - Zero auditor workspace edits (`NONE`).
- **Stage 5 -> Stage 6 Handoff:** `Contract Audit Report` (`PASS`).

### Stage 6 — Preflight, PR Submission, CI Checks, and Mandatory Dual Human Merge
1. Run PR preflight check (`components.core_skills` `pr-preflight` when present) verifying PR template compliance (`git_governance.pr_template_path`), issue links, observed verification evidence, and clean diff.
2. Submit PR to `git_governance.target_branch`; pass backend + contract/frontend CI checks; complete **mandatory dual human co-owner review** before merge.

---

## 6. Applicable Governance Rules

1. **Contract-First Precedence:** Shared contracts govern both backend producers and frontend consumers identically; implementation never leads specification approval.
2. **Zero Invented Endpoints or Envelopes:** No URL prefix, HTTP status, field key, error code, CSRF header, CORS rule, or proxy configuration may be guessed before explicit decision closure.
3. **Server-Authority Non-Overridable Invariant:** Client consumers mirror UX constraints strictly for user feedback while server handlers remain exclusively authoritative for authentication, permissions, ownership, timestamps, state transitions, and computed amounts.
4. **Dual-Owner Cross-Stack Discipline:** Shared contract PRs require both cross-stack co-owners' explicit sign-off (`project.team_size: 2`), preventing unilateral schema/payload drift.

---

## 7. Failure Handling, Stop Conditions, and Escalation

| Condition Detected | Stop Token / Terminal State | Mandatory Action | Escalation Target |
|---|---|---|---|
| Any required contract, error, auth/CSRF, serialization, pagination, or routing decision holds `blocking_status`, or spec is `DRAFT` | `<decision_gate.stop_token>: <ID>` (`BLOCKED`) | Halt contract lock/code edits immediately; present concrete decision options cleanly without picking one. | Dual Human Owners (`Project Lead` + `Peer Co-Owner`) |
| Producer vs. consumer field names, error keys, status codes, or route contracts diverge | `CONTRACT_DRIFT` / `FAILED` | Reject PR readiness; cite exact spec line vs. producer/consumer mismatch for fix alignment. | Contract Proposer & Peer Owner |
| API edit touches excluded packages (`forbidden_dependencies`) or out-of-scope files/schemas | `SCOPE_VIOLATION` (`BLOCKED`) | Refuse unauthorized change; isolate layer scope or escalate via `schema-change-lifecycle.md`. | Dual Human Owners |
| Required integration/parity verification entrypoint is `null`/deferred or fails | `FAILED` or `UNVERIFIED_RESULT` (`PARTIAL`) | State exact failing command or label deferred suites `NOT VERIFIED / DEFERRED` transparently. | Task Implementer / Co-Owners |
| Client payload trusted for security/ownership/amount or HTML auth/CSRF leak detected | `CRITICAL` (`FAILED`) | Immediate rejection; require server-authoritative fix and negative regression tests. | Security / Human Reviewers |

---

## 8. Acceptance and Validation Criteria

A `contract-change-lifecycle` deliverable is ready for merge **only when all criteria verify `PASS`**:
- [ ] All dependent `decision_gate.registry_path` items are explicitly closed by human owners and target contract specs are `APPROVED`.
- [ ] Contract definition specifies exact method/path/schema/status/error/auth/CSRF/timezone/numeric/masking semantics with zero ambiguity.
- [ ] Producer implementation, consumer implementation, and canonical contract specification match verbatim (`0` ad-hoc keys, `0` unapproved routes).
- [ ] Unauthenticated, unauthorized, malformed, and invalid-CSRF requests produce deterministic structured JSON rejections (`0` HTML redirects on API routes) covered by automated negative tests.
- [ ] `0` `forbidden_dependencies` violations, `0` unauthorized schema/migration changes (`Database-Impact: NONE` unless coupled approved schema change), and `100%` `Allowed-Files` containment.
- [ ] Both `code-reviewer` (`PASS`) and `contract-auditor` (`PASS`, `0` workspace writes) pass post-final-edit checks, CI passes, and mandatory dual human co-owner review approves merge into `git_governance.target_branch`.

### Standard Workflow Output Summary
```markdown
## Contract Change Lifecycle Completion Summary (`contract-change-lifecycle`)
- **Status:** `PASS | PARTIAL | BLOCKED | FAILED`
- **Contract / Issue Ref:** `<Issue/Task ID and branch>`
- **Phase Executed:** `contract-spec-lock-only | full-cross-stack-implementation`
- **Decision & Spec Status:** `<Approved IDs & Specs or <stop_token>: <IDs>>`
- **Files Changed (Inside Allowed-Files):** `<exact list>`
- **Cross-Stack Parity & Negative Tests:** `<commands + observed results or NOT VERIFIED / DEFERRED>`
- **Role Gate Verdicts:** `code-reviewer: <status>` | `contract-auditor: <status>`
- **Escalations / Next Gate:** `<None | Dual Human Co-Owner PR Review | exact blocker>`
```
