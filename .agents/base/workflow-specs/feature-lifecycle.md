# Workflow Specification: Feature Development Lifecycle (`feature-lifecycle`)

> **Layer:** Universal Base (`MANIFEST.yaml` -> `components.workflow_specs` -> `feature-lifecycle.md`)
> **Portability:** Runtime-neutral, project-agnostic workflow specification consuming `.agents/MANIFEST.yaml` and `.agents/project/profile.yaml`. Not an Antigravity `.agents/workflows/` file, skill recipe, or runtime adapter binding.

---

## 1. Identity, Purpose, and Invocation Trigger

- **Canonical Workflow ID:** `feature-lifecycle`
- **Workflow Title:** End-to-End Scoped Feature Delivery Lifecycle
- **Resolved Profile Contract:** `.agents/MANIFEST.yaml` -> `components.project_profile` (`profile.yaml`)
- **Primary Upstream Roles:** `Task Implementer` (human developer or authorized primary coding session), `code-reviewer`, `contract-auditor` (`components.roles`), and mandatory **Human Approvers** (`Project Lead` / `Peer Co-Owner`)
- **Purpose:** Govern end-to-end delivery of an approved functional feature task from tracked issue intake through minimal scoped implementation, independent verification, compliance audit, and human-reviewed pull request merge targeting `profile.yaml:git_governance.target_branch`.
- **Invocation Trigger:** Triggered when an approved domain or cross-layer feature task is assigned from the project's authoritative issue tracker (never speculative backlog invention), after prerequisite roadmap stages and blocking decisions are cleared.
- **Sibling Workflow Escalations:**
  - If an approved task requires schema or migration changes, couple Stage 2+ with [schema-change-lifecycle.md](./schema-change-lifecycle.md) before modifying persistent models.
  - If the task alters shared interface contracts or cross-layer APIs/error/auth envelopes, complete [contract-change-lifecycle.md](./contract-change-lifecycle.md) first.
  - If the task is purely a design-grounded client UI foundation slice without live API wiring, specialize implementation with [design-to-ui-lifecycle.md](./design-to-ui-lifecycle.md).

---

## 2. Required Inputs and Preconditions

### Required Task Inputs
An execution of `feature-lifecycle` requires all applicable fields before any repository edit begins:
- **Tracked Work Item Reference:** Unique Task ID and tracked Issue reference from the repository's authoritative task tracker.
- **Requirement & Domain Mapping:** Target domain/layer ownership, feature/requirement identifiers, business rules, and testable acceptance criteria (`AC-*`).
- **Scope Containment Bounds:** Explicit `Allowed-Files` and `Forbidden-Files` lists, plus `Database-Impact` classification (`NONE` by default unless paired with an approved schema change request).
- **Governance & Decision Inputs:** Declared `Decision-References` checked against `profile.yaml:decision_gate.registry_path`, specification approval states checked against `profile.yaml:ssot_docs`, and declared upstream dependencies checked against `profile.yaml:workflow_order`.

### Mandatory Preconditions (Hard Entry Gates)
1. **Approved Spec Gate:** Relevant technical specifications referenced via `profile.yaml:ssot_docs` must hold `APPROVED` authorization; `DRAFT` documents authorize analysis only, never feature coding.
2. **Closed Decision Gate:** Every relied-upon entry in `profile.yaml:decision_gate.registry_path` must be resolved/closed (none may hold `profile.yaml:decision_gate.blocking_status`).
3. **Stage Order Gate:** Prerequisite stages listed in `profile.yaml:workflow_order` and upstream task dependencies must already be completed and integrated on `git_governance.target_branch`.
4. **Baseline Reality Gate:** Source code, schema baseline, and working tree reality must match documented baseline assumptions before editing (`BASELINE_MISMATCH` stops execution).
5. **Branch Isolation Gate:** When `profile.yaml:git_governance.allow_stacked_branches` is `false`, work must start from a clean branch cut directly from up-to-date `git_governance.target_branch`.

---

## 3. Explicit Outputs and Completion Evidence

- **Branch Artifacts:**
  - Single-purpose branch created from `git_governance.target_branch` (commits formatted per `git_governance.commit_style`).
  - Minimal code, validator/service/handler changes, and automated tests (positive, negative, and boundary/authorization coverage) confined strictly to `Allowed-Files`.
  - Updated technical docs strictly where scoped by the task (never altering closed/frozen historical baselines or unauthorized decision registries).
- **Verification & Audit Deliverables:**
  - Observed post-final-edit command outputs across all applicable active `profile.yaml:verification_entrypoints` (exit codes, pass/fail/skip counts, build/migration checks). Any missing or `null` entrypoint dimension must be labeled `NOT VERIFIED / DEFERRED`.
  - Forbidden dependency scan confirming `0` violations of `profile.yaml:forbidden_dependencies`.
  - Technical review evidence matching `code-reviewer` (`components.roles/code-reviewer.md` Section 15).
  - Read-only compliance verdict matching `contract-auditor` (`components.roles/contract-auditor.md` Section 15) with `0` workspace mutations by the auditor.
  - Pull request body satisfying `profile.yaml:git_governance.pr_template_path` linked to the tracked issue.
- **Continuity Artifact Rule:** Any session handoff note follows `profile.yaml:handoff_policy` cleanly; temporary handoff files are never committed when `handoff_policy.commit_handoff_files: false`.

---

## 4. Participating Agent Roles and Separation of Duties

| Participant Role | Source Definition | Stage Ownership | Explicit Boundaries & Authority |
|---|---|---|---|
| **Task Implementer** | Primary authorized coding session / developer *(or `ui-implementer` for UI tasks)* | Stages 1, 2, 3 | Reads manifests/SSoT, proposes bounded plan, edits strictly inside `Allowed-Files`, adds tests, executes local checks. **Cannot** close open decisions, promote `DRAFT` docs, bypass tests, or approve own PR. |
| **`code-reviewer`** | [code-reviewer.md](../roles/code-reviewer.md) | Stage 4 | Audits implementation correctness, concurrency/transaction safety, authorization/validation boundaries, code modularity, and baseline regressions; executes active non-destructive `verification_entrypoints`. Advisory technical gate only. |
| **`contract-auditor`** | [contract-auditor.md](../roles/contract-auditor.md) | Stage 5 *(read-only)* | Verifies decision locks, spec approval status, `Allowed-Files`/`Forbidden-Files` containment, `forbidden_dependencies`, server authority parity, and test assertion integrity. Zero file writes permitted. |
| **Human Approvers** | Project Lead / Peer Co-Owner (`project.team_size`) | Stages 1, 2, 6 *(mandatory)* | Resolves `blocking_status` decisions, approves specs/scope/plans, grants required human peer PR review, verifies CI status, and performs final merge to `git_governance.target_branch`. |

**Hard Separation Rule:** Analysis, implementation, independent audit/verification, and human merge approval are strictly separated. No agent role may merge changes, approve pull requests on behalf of human reviewers, or relax its own acceptance checks.

---

## 5. Execution Stages and Handoff Rules

### Stage 1 — Intake, Triage, and Pre-Task Gate (Analysis Only; Zero File Mutations)
1. Load `.agents/MANIFEST.yaml` -> `profile.yaml` (`ssot_docs`, `decision_gate`, `workflow_order`, `forbidden_dependencies`, `verification_entrypoints`).
2. Read the assigned issue specification, acceptance criteria, and exact SSoT sections for the target domain (avoid loading unrelated modules).
3. Run pre-task clearance (via Core Skill resolved from `components.core_skills` when present): confirm `APPROVED` spec status, `0` relied-upon `blocking_status` decisions, upstream `workflow_order` readiness, and baseline parity against current source code.
- **Stage 1 -> Stage 2 Handoff:** Structured readiness clearance packet (`Task-ID`, `Allowed-Files`, `Forbidden-Files`, `Database-Impact`, verified `DEC` IDs, baseline check status). If any gate fails, emit stop token and halt without branching/editing.

### Stage 2 — Branch Creation and Implementation Plan Sign-Off
1. Confirm clean working state and branch directly from `git_governance.target_branch` (never stack unmerged feature branches when `allow_stacked_branches: false`).
2. Produce a concise implementation plan identifying exact target files, server-authoritative fields/invariants, boundary/error cases, tests to add, verification commands, and rollback plan.
3. Obtain explicit human plan sign-off before modifying files when required by governance.
- **Stage 2 -> Stage 3 Handoff:** Approved branch ref + locked `Allowed-Files` / `Forbidden-Files` checklist + test plan.

### Stage 3 — Minimal Scoped Implementation and Self-Check
1. Implement only the minimal solution inside `Allowed-Files`, preserving unrelated existing comments/code and honoring `forbidden_dependencies`.
2. Enforce server-authoritative derivations (identity, ownership, monetary amounts, state transitions, authoritative timestamps), atomic transactions/locking where concurrent mutation is possible, and deterministic validation/authorization errors without leaking traces or PII.
3. Write automated positive, negative, unauthorized, and edge-case tests without weakening or removing baseline assertions.
4. Execute initial local checks via active `verification_entrypoints`.
- **Stage 3 -> Stage 4 Handoff:** Implementer summary packet containing exact `git diff` scope, list of touched files, tests added, and initial observed command results.

### Stage 4 — Technical Verification and Review (`code-reviewer`)
1. `code-reviewer` inspects full diff and adjacent callers/validators/tests line-by-line per `components.roles/code-reviewer.md`.
2. Re-runs active non-destructive verification suites post-final-edit and checks baseline regression preservation + `forbidden_dependencies`.
3. If `FAILED` or `BLOCKER`/`MAJOR` defects exist, hands concrete findings back to Stage 3 for minimal remediation and full re-verification after the last edit.
- **Stage 4 -> Stage 5 Handoff:** Completed `Technical Review & Verification Report` (`PASS` or explicitly scoped status with exact executed commands and exit `0` counts).

### Stage 5 — Read-Only Contract and Boundary Audit (`contract-auditor`)
1. `contract-auditor` performs a zero-mutation audit against `contract-auditor.md` Section 12:
   - Decision locks & spec approval parity,
   - `100%` containment inside `Allowed-Files` (`0` `Forbidden-Files` edits),
   - `0` added `forbidden_dependencies`,
   - `Database-Impact: NONE` respected (or verified coupled `schema-change-lifecycle.md` approval),
   - Server-authority parity and zero weakened/skipped test assertions,
   - Clean secret/PII hygiene.
2. Any `CRITICAL` or `HIGH` defect or `BLOCKED` condition returns execution to Stage 3 (or escalates to Human Approvers).
- **Stage 5 -> Stage 6 Handoff:** `Contract Audit Report` with `Status: PASS` and `Workspace Mutations by Auditor: NONE`.

### Stage 6 — Preflight, PR Submission, CI Checks, and Mandatory Human Merge
1. Run PR preflight check (via `components.core_skills` `pr-preflight` when present): verify branch target, clean whitespace diff, zero secrets, zero committed transient handoff files (`handoff_policy`), and populated PR checklist matching `git_governance.pr_template_path`.
2. Record only post-final-edit observed verification evidence in the PR description.
3. Submit PR targeting `git_governance.target_branch` (with explicit confirmation before mutating VCS/PR state).
4. Wait for automated CI workflows to pass and complete mandatory independent **Human Peer Review & Merge** (`project.team_size: 2` cross-review discipline). Optionally record cross-dev handoff strictly per `profile.yaml:handoff_policy`.

---

## 6. Applicable Governance Rules

1. **Runtime-Neutral Parameterization:** All repository paths, target branches, stop tokens, forbidden packages, and verification commands resolve exclusively through `.agents/MANIFEST.yaml` and `.agents/project/profile.yaml`.
2. **Non-Overridable Core Hard Invariants:** Resolved via `MANIFEST.yaml` -> `components.core_rules` (secret/PII protection, evidence honesty, server-authority enforcement, `<decision_gate.stop_token>` discipline) and never weakened by downstream policies.
3. **Project Policy Enforcement:** Resolved via `MANIFEST.yaml` -> `components.project_rules` and `profile.yaml:ssot_docs` (stack locks, single source of truth without spec duplication, stage ordering, database freeze unless approved).
4. **No Autonomous Authority:** Agents never resolve `blocking_status` decisions, approve `DRAFT` documents, expand task scope silently, self-approve PRs, or force-push/direct-push to `git_governance.target_branch`.

---

## 7. Failure Handling, Stop Conditions, and Escalation

| Condition Detected | Stop Token / Terminal State | Mandatory Action | Escalation Target |
|---|---|---|---|
| Relied-upon decision has `decision_gate.blocking_status` or relied spec is `DRAFT` | `<decision_gate.stop_token>: <ID>` (`BLOCKED`) | Halt implementation before coding; document exact missing decision/spec and candidate options without choosing one. | Human Project Lead / Decision Owner |
| Required upstream `workflow_order` stage or prerequisite task unmerged | `BLOCKED_BY_DEPENDENCY` (`BLOCKED`) | Stop coding; cite unmerged prerequisite gate/issue. | Task / Project Owner |
| Source code or schema state contradicts `ssot_docs` baseline | `BASELINE_MISMATCH` (`BLOCKED`) | Record exact file/symbol mismatch; make no speculative edits. | Peer Co-Owner & Project Lead |
| Fix/feature requires editing `Forbidden-Files`, forbidden dependency, or unapproved schema edit | `SCOPE_VIOLATION` (`BLOCKED`) | Refuse out-of-scope edit; request formal scope/model-change approval instead of widening scope locally. | Issue Owner & Human Reviewers |
| Applicable verification entrypoint failed, unavailable, or `null` | `FAILED` or `UNVERIFIED_RESULT` (`PARTIAL`/`BLOCKED`) | Report exact command + stderr/exit code or `NOT VERIFIED / DEFERRED`; prohibit claiming `PASS`. | Task Implementer / Environment Owner |
| Potential exposure of secrets, credentials, PII, or unrecoverable data | `DATA_RISK` (`FAILED`/`BLOCKED`) | Abort immediately; redact any trace metadata without echoing secret contents; rotate/remediate via human owners. | Human Security / Repo Owners |

---

## 8. Acceptance and Validation Criteria

A `feature-lifecycle` run is ready for PR merge **only when every criterion passes**:
- [ ] Tracked issue, `Allowed-Files`, `Forbidden-Files`, and `Database-Impact` were locked prior to code changes.
- [ ] Zero relied-upon `blocking_status` decisions or unapproved `DRAFT` specs were assumed or implemented.
- [ ] Upstream `profile.yaml:workflow_order` dependencies are satisfied; branch targets `git_governance.target_branch` without stacked branches.
- [ ] `100%` of modified/created files sit strictly inside `Allowed-Files` with clean whitespace (`git diff --check` exit `0`).
- [ ] `0` packages matching `profile.yaml:forbidden_dependencies` appear in manifests, lockfiles, or source imports.
- [ ] All applicable active `verification_entrypoints` executed *after the final edit* and passed (`exit 0`, zero skipped/weakened tests), with explicit positive, negative, and boundary test coverage for every new acceptance criterion.
- [ ] `code-reviewer` verdict is `PASS` and `contract-auditor` read-only verdict is `PASS` (`0` auditor edits).
- [ ] PR template (`git_governance.pr_template_path`) contains solely observed verification outputs, transient handoff files are uncommitted (`handoff_policy`), required CI checks are green, and human peer approval is granted.

### Standard Workflow Output Summary
```markdown
## Feature Lifecycle Completion Summary (`feature-lifecycle`)
- **Status:** `PASS | PARTIAL | BLOCKED | FAILED`
- **Task / Issue Ref:** `<Issue/Task ID and feature branch>`
- **Spec & Decision Clearance:** `<Approved specs and decisions verified or <stop_token>: <IDs>>`
- **Files Changed (Inside Allowed-Files):** `<exact list>`
- **Verification Entrypoints Executed (Post-Final-Edit):** `<commands + exit codes + counts or NOT VERIFIED / DEFERRED>`
- **Role Gate Verdicts:** `code-reviewer: <status>` | `contract-auditor: <status>`
- **Escalations / Next Gate:** `<None | Human PR Peer Review | exact blocker>`
```
