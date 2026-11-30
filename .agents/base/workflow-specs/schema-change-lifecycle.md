# Workflow Specification: Schema & Migration Change Lifecycle (`schema-change-lifecycle`)

> **Layer:** Universal Base (`MANIFEST.yaml` -> `components.workflow_specs` -> `schema-change-lifecycle.md`)
> **Portability:** Runtime-neutral, project-agnostic workflow specification consuming `.agents/MANIFEST.yaml` and `.agents/project/profile.yaml`. Not an Antigravity `.agents/workflows/` file, skill recipe, or runtime adapter binding.

---

## 1. Identity, Purpose, and Invocation Trigger

- **Canonical Workflow ID:** `schema-change-lifecycle`
- **Workflow Title:** Controlled Database Schema, Model, and Forward-Only Migration Lifecycle
- **Resolved Profile Contract:** `.agents/MANIFEST.yaml` -> `components.project_profile` (`profile.yaml`)
- **Primary Upstream Roles:** `Schema Author` (authorized developer / primary task implementer), `code-reviewer`, `contract-auditor` (`components.roles`), and mandatory **Dual Human Approvers** (`Project Lead` + `Backend & Data Owner`)
- **Purpose:** Enforce strict baseline database protection so existing applied migrations, constraints, and persistent data structures remain untouched by normal feature work, and any justified schema evolution proceeds exclusively through an approved Change Request and forward-only, constraint-verified migrations.
- **Invocation Trigger:** Triggered **only** when a feature requirement, bug remediation, or approved contract evolution cannot be satisfied cleanly under `Database-Impact: NONE` and requires modifying persistent models, constraints, indexes, or generating a new forward schema migration.
- **Default Prohibition:** Standard feature or bugfix tasks carrying `Database-Impact: NONE` are strictly prohibited from touching schema definitions or migrations; encountering an unexpected schema need during those workflows must halt and initiate `schema-change-lifecycle` separately.

---

## 2. Required Inputs and Preconditions

### Required Change Request Inputs
A valid Model/Schema Change Request (tracked via the project's formal contract/schema issue process and verified via `profile.yaml:verification_entrypoints.schema`) MUST specify all items below before code edits begin:
1. **Requirement / Defect Justification:** Approved requirement/feature ID or verified defect trace demonstrating why existing schema models/constraints cannot support the behavior safely.
2. **Decision & Spec Lock Clearance:** All impacted entries in `profile.yaml:decision_gate.registry_path` closed (`0` `blocking_status` items) and governing contract specs in `profile.yaml:ssot_docs` approved.
3. **Backward Compatibility & Legacy Data Analysis:** Exact effect on existing tables, rows, nulls/defaults, unique/check constraints, foreign keys, `on_delete` semantics, and zero-destructive-loss guarantees for existing persisted records.
4. **Migration & Rollback Plan:** Exact forward-only migration scope, expected generated DDL/SQL impact, data backfill strategy (if any), test coverage plan (schema/constraint/migration/admin/concurrency), affected documentation (`ssot_docs`), and explicit rollback procedure.
5. **Dual Human Approval:** Written sign-off from required repository co-owners prior to applying schema edits (`Allowed-Files` explicitly naming affected schema/migration/test paths).

### Mandatory Preconditions
- **Frozen Applied Migrations Invariant:** Existing applied migrations from baseline history must **never** be edited, reordered, deleted, or squashed.
- **Zero Forbidden Engine / Unsafe Command Usage:** Must run solely against the approved primary relational engine configured in project rules/profile (zero prohibited fallback engines per `profile.yaml:forbidden_dependencies`) and never use destructive reset/flush/fake-migration shortcuts.
- **Anti-Denormalization / No-Sprawl Guard:** Redundant materialized cache columns, separate duplicate role tables, or out-of-phase domain tables are rejected unless explicitly specified in an approved Change Request and decision lock.

---

## 3. Explicit Outputs and Completion Evidence

- **Approved Schema Change Record:** Linked Issue / Change Request capturing rationale, compatibility analysis, affected models/constraints, and explicit dual human approval before merge.
- **Forward-Only Code & Migration Artifacts (Strictly Within `Allowed-Files`):**
  - Minimal persistent model/constraint changes cleanly isolated to authorized files,
  - New **forward-only** numbered migration file(s) preserving all existing applied migrations intact,
  - Updated admin/validator/serializer registrations where affected,
  - Automated migration-integrity, constraint enforcement, and baseline regression tests (`0` weakened or deleted existing baseline tests),
  - Synchronized data-model/contract documentation (`ssot_docs`) within authorized scope.
- **Observed Schema Verification Evidence (Post-Final-Edit):**
  - Dry-run migration-consistency check (`0` un-generated/drifted model changes remaining),
  - Generated migration DDL inspection (`sqlmigrate` / schema-diff preview reviewed for unintended table rebuilds, locks, or data loss),
  - Clean execution of forward migration onto clean test/verify database AND existing-baseline compatibility check,
  - System check + baseline test suite + new migration/constraint/concurrency tests (`exit 0`, exact observed counts), executed through active `profile.yaml:verification_entrypoints.schema` and `profile.yaml:verification_entrypoints.backend`.
- **Gate Verdicts:** `code-reviewer` (`PASS`) + read-only `contract-auditor` (`PASS`, `0` auditor file writes).

---

## 4. Participating Agent Roles and Separation of Duties

| Participant Role | Source Definition | Stage Ownership | Explicit Boundaries & Authority |
|---|---|---|---|
| **Schema Author / Task Implementer** | Authorized developer / coding session | Stages 1, 2, 3 | Prepares Model/Schema Change Request analysis; after human sign-off, implements model + forward-only migration + constraint/migration tests inside `Allowed-Files`. **Cannot** approve own change request, alter historical applied migrations, run fake/flush resets, or self-approve PR. |
| **`code-reviewer`** | [code-reviewer.md](../roles/code-reviewer.md) | Stage 4 | Reviews schema diff, constraint/transaction parity, validation alignment, index/locking impact, and migration safety; runs active non-destructive `verification_entrypoints.schema` & `backend` checks post-final-edit. |
| **`contract-auditor`** | [contract-auditor.md](../roles/contract-auditor.md) | Stage 5 *(read-only)* | Mandatory read-only audit verifying approved Change Request existence, untouched historical applied migrations, `Allowed-Files` containment, `0` forbidden engines/dependencies, decision closure, and test integrity. |
| **Dual Human Approvers** | `Project Lead` + `Backend & Data Co-Owner` (`project.team_size`) | Stages 1, 6 *(mandatory)* | Jointly review and approve Change Request prior to implementation, review migration DDL & compatibility plan in PR, and grant required human PR merge approval on `git_governance.target_branch`. |

---

## 5. Execution Stages and Handoff Rules

### Stage 1 — Change Request Proposal, Decision Check, and Baseline Inspection (No Schema Edits)
1. Confirm why existing models/constraints cannot satisfy the requirement under `Database-Impact: NONE`.
2. Verify all dependent entries in `profile.yaml:decision_gate.registry_path` are closed (`0` `blocking_status` items) and inspect current schema + migration baseline state.
3. Draft the structured Model/Schema Change Request covering justification, compatibility, constraints, forward migration impact, admin/test/doc updates, and rollback strategy.
4. Obtain explicit **Dual Human Approval** before creating or editing any model/migration files.
- **Stage 1 -> Stage 2 Handoff:** Approved Change Request reference + locked `Allowed-Files` / `Forbidden-Files` + closed decision IDs.

### Stage 2 — Forward-Only Branch Setup and Pre-Edit Baseline Check
1. Create a clean single-purpose branch directly from up-to-date `profile.yaml:git_governance.target_branch`.
2. Run read-only baseline health and schema-consistency checks (`profile.yaml:verification_entrypoints.schema` / `backend` when active) confirming `0` pending model drift before editing (`BASELINE_MISMATCH` stops if existing repo already has unapplied drift).
- **Stage 2 -> Stage 3 Handoff:** Clean branch ref + verified zero-drift pre-edit baseline output.

### Stage 3 — Model Update, Forward Migration Generation, and Constraint Tests
1. Apply the approved minimal model/validator/constraint edits strictly inside `Allowed-Files`; never touch previously applied migration files.
2. Generate the new forward-only migration(s) cleanly and inspect the generated migration file and rendered DDL/SQL line-by-line for locking risk, non-null defaults, constraints, and safe reversibility notes.
3. Update affected admin registrations, tests (migration integrity, DB constraint failure tests, model validation parity, concurrency tests where relevant), and authorized schema reference docs.
4. Execute dry-run migration check, apply migration cleanly on verified test DB environment, and run full baseline + new tests post-final-edit.
- **Stage 3 -> Stage 4 Handoff:** Complete schema/migration diff, rendered migration DDL summary, and observed post-final-edit command outputs.

### Stage 4 — Technical Schema & Migration Verification (`code-reviewer`)
1. `code-reviewer` audits model constraints vs. application-layer `clean()`/service enforcement, confirming database-level checks and application-level locks stay coherent without redundant denormalization.
2. Verifies zero `forbidden_dependencies` (prohibited database drivers/engines), executes active `verification_entrypoints.schema` + `verification_entrypoints.backend` cleanly after final edit, and confirms zero baseline test weakening.
- **Stage 4 -> Stage 5 Handoff:** `Technical Review & Verification Report` (`PASS` required; any defect returns to Stage 3).

### Stage 5 — Read-Only Governance & Migration Preservation Audit (`contract-auditor`)
1. `contract-auditor` executes [contract-auditor.md](../roles/contract-auditor.md) Schema Integrity Gate:
   - Confirms explicit approved Change Request accompanies any model/migration diff,
   - Confirms `0` edits/deletions/squashes on historical applied migrations,
   - Confirms `100%` `Allowed-Files` containment and `0` open decision assumptions,
   - Confirms positive, negative constraint-violation, and migration integrity tests exist without weakened assertions.
- **Stage 5 -> Stage 6 Handoff:** `Contract Audit Report` (`PASS`, `Workspace Mutations by Auditor: NONE`).

### Stage 6 — Preflight, PR with DDL Evidence, CI Checks, and Mandatory Dual Human Merge
1. Populate PR template (`git_governance.pr_template_path`) attaching Model Change Request link, migration check outputs, migration DDL summary, and observed test evidence.
2. Open PR to `git_governance.target_branch` (never force-push or direct-push), pass automated database CI checks on clean database infrastructure, obtain mandatory human co-owner review & approval, and merge cleanly.

---

## 6. Applicable Governance Rules

1. **Change-Request Mandatory Rule:** Unapproved edits to persistent models, DB constraints, or migration directories are `SCOPE_VIOLATION` blockers regardless of upstream task wording.
2. **Forward-Only & No-Fake Rule:** Never delete, edit, or squash existing applied migrations; never fake migration history, drop/flush databases silently, or disable constraints to pass failing tests.
3. **Engine & Stack Purity:** Execute all schema checks strictly from the repository's approved backend directory against the approved primary relational database engine (`forbidden_dependencies` strictly enforced; zero unapproved fallback engines).
4. **Defense-in-Depth Boundary:** Domain invariants enforced only in app helpers remain explicitly tested alongside DB-level constraints so partial writes or raw invalid states cannot occur silently.

---

## 7. Failure Handling, Stop Conditions, and Escalation

| Condition Detected | Stop Token / Terminal State | Mandatory Action | Escalation Target |
|---|---|---|---|
| No approved Model/Schema Change Request exists or scope relies on `blocking_status` decision | `<decision_gate.stop_token>: <ID>` or `SCOPE_VIOLATION` (`BLOCKED`) | Halt before touching models/migrations; require explicit Change Request & decision resolution. | Dual Human Owners (`Project Lead` + `Backend Owner`) |
| Uncommitted/untracked pre-existing model drift or broken applied migrations detected pre-edit | `BASELINE_MISMATCH` (`BLOCKED`) | Do not generate new migrations onto drifted state; report exact dry-run diff output. | Backend Owner & Project Lead |
| Proposed schema change modifies historical migrations, drops existing data, or triggers unsafe destructive DDL | `DATA_RISK` (`FAILED`/`BLOCKED`) | Abort migration creation/execution immediately; redesign forward-only compatible path. | Dual Human Owners |
| Required schema verification entrypoint (`verification_entrypoints.schema` / DB check) fails or cannot connect | `FAILED` or `UNVERIFIED_RESULT` (`BLOCKED`) | Report exact command output honestly; never mark migration/constraint checks `PASS` by inspection alone. | Task Implementer / Environment Owner |
| Audit detects out-of-scope edits, weakened tests, or prohibited DB engine usage | `FAILED` | Reject PR readiness cleanly with exact file + hunk citations. | Schema Author & Human Reviewers |

---

## 8. Acceptance and Validation Criteria

A `schema-change-lifecycle` deliverable is complete **only when all checks verify `PASS`**:
- [ ] Approved Model/Schema Change Request recorded before implementation began, with `0` `blocking_status` decisions relied upon.
- [ ] `0` modifications, deletions, or squashes on previously applied baseline migrations; new migration(s) are strictly forward-only.
- [ ] Dry-run migration check confirms `0` remaining unmigrated model deltas (`exit 0`).
- [ ] Generated migration DDL/SQL reviewed cleanly with explicit rollback/compatibility notes and zero unintended destructive drops.
- [ ] Existing baseline tests + new constraint/migration/compatibility tests execute post-final-edit against the approved relational database (`exit 0`, `0` skipped/relaxed cases).
- [ ] `0` `forbidden_dependencies` violations; `100%` `Allowed-Files` containment verified by read-only `contract-auditor` (`PASS`) and `code-reviewer` (`PASS`).
- [ ] Automated CI database checks pass and mandatory human PR review approves merge into `git_governance.target_branch`.

### Standard Workflow Output Summary
```markdown
## Schema Change Lifecycle Completion Summary (`schema-change-lifecycle`)
- **Status:** `PASS | PARTIAL | BLOCKED | FAILED`
- **Change Request / Issue Ref:** `<Issue/Task ID and branch>`
- **Human Change Approval & Decision Clearance:** `<Approved refs or <stop_token>: <IDs>>`
- **Historical Migrations Modified/Deleted:** `NONE (Verified)`
- **New Forward Migrations & Affected Models:** `<exact paths>`
- **Post-Final-Edit Schema & Suite Verification:** `<dry-run check, DDL review, migrate, test suite outputs>`
- **Role Gate Verdicts:** `code-reviewer: <status>` | `contract-auditor: <status>`
- **Escalations / Next Gate:** `<None | Dual Human PR Review | exact blocker>`
```
