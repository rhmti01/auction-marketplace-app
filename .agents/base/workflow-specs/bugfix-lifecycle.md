# Workflow Specification: Bug Fix Lifecycle (`bugfix-lifecycle`)

> **Layer:** Universal Base (`MANIFEST.yaml` -> `components.workflow_specs` -> `bugfix-lifecycle.md`)
> **Portability:** Runtime-neutral, project-agnostic workflow specification consuming `.agents/MANIFEST.yaml` and `.agents/project/profile.yaml`. Not an Antigravity `.agents/workflows/` file, skill recipe, or runtime adapter binding.

---

## 1. Identity, Purpose, and Invocation Trigger

- **Canonical Workflow ID:** `bugfix-lifecycle`
- **Workflow Title:** Reproduce-First Defect Diagnosis and Minimal Remediation Lifecycle
- **Resolved Profile Contract:** `.agents/MANIFEST.yaml` -> `components.project_profile` (`profile.yaml`)
- **Primary Upstream Roles:** `Task Implementer` (investigator & minimal patcher), `code-reviewer`, `contract-auditor` (`components.roles`), and mandatory **Human Approvers** (`Peer Reviewer` / `Project Lead`)
- **Purpose:** Resolve verified functional, transactional, concurrency, validation, security, or UI defects cleanly through deterministic reproduce-first testing and minimal reversible patches without masking failures or weakening baseline guarantees.
- **Invocation Trigger:** Triggered by a structured bug report or failing regression/production observation citing observed vs. expected behavior, impacted domain rules, and relevant decision references.
- **Boundary Against Unapproved Changes:**
  - Read-only root-cause **investigation and reproduction** may proceed while related policy decisions remain open, provided zero policy-assuming source patches are written.
  - Applying a **code fix** is permitted **only** when expected behavior is unambiguously governed by approved specifications (`profile.yaml:ssot_docs`) or code baseline guarantees. If choosing the fix requires deciding an unresolved `blocking_status` question, patch implementation must halt immediately.

---

## 2. Required Inputs and Preconditions

### Required Bug Report Inputs
- **Defect Reference:** Tracked bug Issue / Task ID and affected layer/component.
- **Deterministic Reproduction Evidence:** Exact preconditions, payload/state sequence, observed failure behavior (error/status/constraint trace), and expected behavior grounded in approved specs or existing tests.
- **Rule & Decision Context:** Impacted domain/cross-component business rule IDs and `Decision-References` checked against `profile.yaml:decision_gate.registry_path`.
- **Containment Bounds:** Initial `Allowed-Files` investigation/patch scope, `Forbidden-Files`, and `Database-Impact` classification (`NONE` unless coupled explicitly with [schema-change-lifecycle.md](./schema-change-lifecycle.md)).

### Mandatory Preconditions
1. **No Policy Guessing Precondition:** Expected post-fix behavior must trace to `APPROVED` specs or unambiguous existing baseline invariants; any ambiguity traced to `profile.yaml:decision_gate.blocking_status` halts code edits with `<decision_gate.stop_token>: <ID>`.
2. **Baseline Integrity Precondition:** Existing baseline test suites and applied migration history must be preserved intact; deleting or weakening an existing failing test to silence a defect is strictly forbidden.
3. **Schema Freeze Check:** If fixing the bug requires modifying persistent models or migrations, halt `bugfix-lifecycle` code edits and escalate via [schema-change-lifecycle.md](./schema-change-lifecycle.md).
4. **Branch Discipline:** Clean fix branch cut directly from up-to-date `profile.yaml:git_governance.target_branch` (`allow_stacked_branches: false`).

---

## 3. Explicit Outputs and Completion Evidence

- **Reproduce-First Regression Proof:**
  - Automated failing test added before the fix (`exit != 0` / observed failure matching the defect report), followed by post-final-edit pass (`exit 0`) after the minimal fix.
- **Minimal Scoped Patch:**
  - Source changes strictly within `Allowed-Files` leaving unrelated callers, formatting, and baseline tests undisturbed.
  - Zero prohibited packages (`profile.yaml:forbidden_dependencies`) and zero schema edits when `Database-Impact: NONE`.
- **Verification & Independent Review Deliverables:**
  - Full post-final-edit execution output across active `profile.yaml:verification_entrypoints` proving both the new regression test AND zero regressions in the existing baseline suite (`0` skipped or weakened assertions).
  - `code-reviewer` `Technical Review & Verification Report` (`components.roles/code-reviewer.md` Section 15).
  - `contract-auditor` `Contract Audit Report` (`components.roles/contract-auditor.md` Section 15) required whenever the defect touches authorization, server authority, concurrency/locks, error/status contracts, or cross-domain interfaces.
  - PR description matching `profile.yaml:git_governance.pr_template_path` with observed before/after verification evidence, root-cause summary, and rollback description.

---

## 4. Participating Agent Roles and Separation of Duties

| Participant Role | Source Definition | Stage Ownership | Explicit Boundaries & Authority |
|---|---|---|---|
| **Task Implementer** | Primary debugger/fixer *(or `ui-implementer` for isolated client UI bugs)* | Stages 1, 2, 3 | Investigates root cause, writes deterministic failing regression test first, applies smallest safe fix within `Allowed-Files`, runs local verification. **Cannot** relax assertions, guess unresolved policy choices, or approve own PR. |
| **`code-reviewer`** | [code-reviewer.md](../roles/code-reviewer.md) | Stage 4 | Verifies root-cause accuracy (not symptom masking), checks concurrency/atomicity/auth boundaries, confirms baseline preservation (`0` skipped/relaxed assertions), and re-runs active `verification_entrypoints`. |
| **`contract-auditor`** | [contract-auditor.md](../roles/contract-auditor.md) | Stage 5 *(read-only)* | Mandatory for security, concurrency, decision-lock, cross-domain, or schema-adjacent fixes; confirms `<decision_gate.stop_token>` compliance, `Allowed-Files` containment, and test integrity with `0` mutations. |
| **Human Approvers** | Peer Reviewer / Project Lead (`project.team_size`) | Stages 1, 6 *(and Stage 2 if scope/schema expands)* | Decides open policy ambiguities, authorizes any scope expansion or coupled schema request, reviews PR evidence, confirms green CI, and merges to `target_branch`. |

---

## 5. Execution Stages and Handoff Rules

### Stage 1 — Triage, Root-Cause Isolation, and Decision Guard (Read-Only)
1. Load `.agents/MANIFEST.yaml` -> `profile.yaml` (`ssot_docs`, `decision_gate`, `forbidden_dependencies`, `verification_entrypoints`).
2. Reproduce or trace the reported defect across source code, validators, services, constraints, or UI state transitions without applying code workarounds.
3. Classify whether expected behavior is settled by approved specs/baseline invariants or blocked by an open decision in `decision_gate.registry_path` (`blocking_status`).
4. Verify containment: confirm whether remediation fits `Allowed-Files` with `Database-Impact: NONE` or needs [schema-change-lifecycle.md](./schema-change-lifecycle.md) / [contract-change-lifecycle.md](./contract-change-lifecycle.md).
- **Stage 1 -> Stage 2 Handoff:** Root-cause note + affected files + decision/spec clearance verdict (if policy-blocked, report diagnosis + stop with `<decision_gate.stop_token>: <ID>` and no code changes).

### Stage 2 — Deterministic Regression Reproduction First
1. Cut a clean fix branch directly from `profile.yaml:git_governance.target_branch`.
2. Write or stage an automated test encoding the exact failing scenario cleanly (testing real transactional/constraint behavior where applicable rather than mocking out invariants).
3. Execute the new test against the unmodified implementation and record its failure output (`Observed Pre-Fix Failure`) confirming it reproduces the exact bug.
- **Stage 2 -> Stage 3 Handoff:** Branch ref + failing test identifier + observed pre-fix failure log.

### Stage 3 — Minimal Reversible Patch and Local Verification
1. Apply the narrowest correct fix inside `Allowed-Files` addressing root cause rather than adding brittle special cases or broad catch-all try/except masking.
2. Re-run the new regression test AND the full existing baseline suite + active `verification_entrypoints` after the last edit.
3. Verify `0` `forbidden_dependencies`, `0` skipped tests, and clean `git diff --check`.
- **Stage 3 -> Stage 4 Handoff:** Complete diff + before/after test evidence + side-effect/risk note.

### Stage 4 — Independent Technical Verification (`code-reviewer`)
1. `code-reviewer` audits the diff and regression test to confirm:
   - The regression test genuinely failed pre-fix and asserts the real invariant (never circularly mocked),
   - No baseline test coverage was removed or softened,
   - Adjacent callers, race paths, and authorization/validation checks hold cleanly.
2. Executes active non-destructive `verification_entrypoints` post-final-edit (`NOT VERIFIED / DEFERRED` if any domain entrypoint is `null`/unavailable).
- **Stage 4 -> Stage 5 Handoff:** `Technical Review & Verification Report` (`PASS` required before audit sign-off; `FAILED` returns cleanly to Stage 3).

### Stage 5 — Compliance Audit (`contract-auditor`)
1. Triggered unconditionally for auth, concurrency, error/status contract, cross-domain, or schema-boundary fixes (and recommended as pre-PR containment check on all non-trivial fixes).
2. `contract-auditor` verifies decision clearance, `100%` `Allowed-Files` containment, `0` forbidden dependencies, server-authority preservation, and test assertion integrity without modifying workspace files.
- **Stage 5 -> Stage 6 Handoff:** `Contract Audit Report` (`PASS`) -> clear for preflight/PR.

### Stage 6 — Preflight, PR Submission, CI Checks, and Mandatory Human Merge
1. Run PR preflight check (`components.core_skills` `pr-preflight` when present) verifying `git_governance.pr_template_path`, commit style, clean diff, secret/PII hygiene, and uncommitted handoff policy (`handoff_policy.commit_handoff_files: false`).
2. Open PR to `git_governance.target_branch` (with explicit confirmation), verify automated CI checks pass, complete mandatory human peer review, and merge cleanly.

---

## 6. Applicable Governance Rules

1. **No Silent Workarounds or Masked Failures:** Catching broad exceptions, bypassing validation layers, or loosening constraints/tests to make failing checks green violates Core Hard Invariants.
2. **Baseline Test & Migration Preservation:** Existing passing baseline tests and applied database migrations remain invariant across every bugfix (`05`/profile schema contract discipline).
3. **Decision & Spec Lock Precedence:** Unresolved behavior questions in `decision_gate.registry_path` halt patch implementation immediately; diagnostics may be documented, fixes cannot be guessed.
4. **Layer 1 Portability:** Zero repository-specific stack commands or hardcoded bug/project identifiers belong inside this spec; runtime checks resolve via `profile.yaml:verification_entrypoints`.

---

## 7. Failure Handling, Stop Conditions, and Escalation

| Condition Detected | Stop Token / Terminal State | Mandatory Action | Escalation Target |
|---|---|---|---|
| Expected behavior depends on `decision_gate.blocking_status` or `DRAFT` ambiguity | `<decision_gate.stop_token>: <ID>` (`BLOCKED`) | Record reproducible diagnosis and options clearly; apply **zero** policy-assuming patches. | Human Project Lead / Decision Owner |
| Reproduction cannot be established deterministically or contradicts baseline specs | `BASELINE_MISMATCH` (`BLOCKED`) | Document observed vs. documented discrepancy and environment assumptions honestly. | Issue Reporter & Peer Owner |
| Defect root cause lives in locked schema/constraints or outside `Allowed-Files` | `SCOPE_VIOLATION` (`BLOCKED`) | Halt edits; request explicit scope extension or escalate to `schema-change-lifecycle.md` / `contract-change-lifecycle.md`. | Peer Co-Owners & Project Lead |
| Fix breaks baseline tests, introduces `forbidden_dependencies`, or cannot run required verification | `FAILED` or `UNVERIFIED_RESULT` (`PARTIAL`) | Report failing output or unverified environment honestly; prohibit `PASS`. | Task Implementer / Peer Reviewer |
| Potential data loss, destructive DB action, or secret/PII exposure during triage | `DATA_RISK` (`BLOCKED`/`FAILED`) | Stop immediately; never echo credentials/dumps or run destructive DB commands. | Human Repo Owners |

---

## 8. Acceptance and Validation Criteria

A `bugfix-lifecycle` deliverable is complete **only when all criteria hold**:
- [ ] Root cause verified deterministically; zero open decisions or `DRAFT` specs were guessed during remediation.
- [ ] At least one automated regression test failed before the fix and passes post-final-edit (`0` mocked-away core invariants).
- [ ] Existing baseline tests pass `100%` post-final-edit with zero skipped or relaxed assertions.
- [ ] Changes sit `100%` within `Allowed-Files`, with `0` `forbidden_dependencies` added and `Database-Impact: NONE` respected (or coupled approved schema lifecycle completed).
- [ ] `code-reviewer` (`PASS`) and applicable `contract-auditor` (`PASS`, `0` mutations) sign-offs recorded.
- [ ] PR satisfies `git_governance.pr_template_path`, CI passes, and mandatory human peer approval is granted before merge to `git_governance.target_branch`.

### Standard Workflow Output Summary
```markdown
## Bug Fix Lifecycle Completion Summary (`bugfix-lifecycle`)
- **Status:** `PASS | PARTIAL | BLOCKED | FAILED`
- **Bug / Issue Ref:** `<Issue/Task ID and fix branch>`
- **Root Cause & Decision Clearance:** `<Verified invariant/spec or <stop_token>: <IDs>>`
- **Pre-Fix Failure Proof:** `<Failing test command + observed failure summary>`
- **Files Changed (Inside Allowed-Files):** `<exact list>`
- **Post-Final-Edit Verification:** `<baseline + regression test commands, exit codes, counts>`
- **Role Gate Verdicts:** `code-reviewer: <status>` | `contract-auditor: <status | N/A>`
- **Escalations / Next Gate:** `<None | Human PR Peer Review | exact blocker>`
```
