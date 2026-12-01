---
name: pre-task-gate
description: >-
  Run mandatory pre-implementation intake, decision-lock verification, specification-status check, stage-order validation, and scope containment locking via .agents/project/profile.yaml before modifying any code.
---

# Pre-Task Gate (`pre-task-gate`)

## 1. Identity and Description
- **Canonical Skill ID:** `pre-task-gate`
- **Layer:** Universal Base (`MANIFEST.yaml` -> `components.core_skills` -> `pre-task-gate`)
- **Profile Bindings:** Reads `.agents/MANIFEST.yaml` -> `.agents/project/profile.yaml` (`ssot_docs`, `decision_gate`, `workflow_order`, `git_governance`, `verification_entrypoints`).

## 2. Purpose and Invocation Conditions
Verify whether an assigned work item is authorized for implementation before creating a branch or editing files.
Invoke this skill whenever:
- Starting a new feature, bugfix, contract, schema, or UI task from an issue tracker item or user prompt,
- Checking whether open decisions or `DRAFT` specifications block a requested change,
- Locking `Allowed-Files`, `Forbidden-Files`, and `Database-Impact` prior to writing code.

## 3. Required Inputs
- Tracked work item / Issue reference and acceptance criteria (`AC-*`).
- Target domain/component, declared `Decision-References`, `Database-Impact` classification (`NONE` or approved change request), `Allowed-Files`, and `Forbidden-Files`.
- Manifest context from `.agents/MANIFEST.yaml` resolving `components.project_profile`.

## 4. Preconditions
- Read-only inspection only; zero files may be edited during gate evaluation.
- `.agents/MANIFEST.yaml` and `.agents/project/profile.yaml` must exist and parse cleanly.
- Authoritative sources listed in `profile.yaml:ssot_docs` and `decision_gate.registry_path` must be readable.

## 5. Execution Procedure
1. **Load Configuration Contract:** Read `.agents/MANIFEST.yaml` -> `profile.yaml` to resolve `ssot_docs`, `decision_gate` (`registry_path`, `blocking_status`, `stop_token`), `workflow_order`, `git_governance`, and `verification_entrypoints`.
2. **Audit Specification Approval State:** Inspect target references in `profile.yaml:ssot_docs`. Separate `DRAFT` or `PROPOSED` specs (non-authoritative for implementation) from `APPROVED` contracts and actual implemented baseline source code.
3. **Evaluate Decision Locks:** Inspect every relied-upon entry in `profile.yaml:decision_gate.registry_path`. If any required decision carries `decision_gate.blocking_status` (for example `OPEN`) or any relied-upon spec lacks `APPROVED` authorization, halt immediately and emit `<decision_gate.stop_token>: <ID>`.
4. **Verify Upstream Stage Dependencies:** Check target domain placement against `profile.yaml:workflow_order` and verify prerequisite tasks are completed/merged without violating stage order or requiring unapproved cross-domain changes.
5. **Verify Baseline & Schema Parity:** Inspect real repository source files and current Git working tree/branch against `git_governance.target_branch` (`allow_stacked_branches` respected). Verify `Database-Impact: NONE` unless an explicit human-approved schema/model change request accompanies the task.
6. **Lock Minimal Scope:** Confirm explicit `Allowed-Files`, `Forbidden-Files`, rollback plan, and applicable verification commands (`profile.yaml:verification_entrypoints`) before handing off to implementation.

## 6. Expected Outputs
- Structured gate verdict (`GO | BLOCKED | BASELINE_MISMATCH | SCOPE_VIOLATION`) containing:
  - Verified Issue/Task reference and branch precondition,
  - Checked decision IDs (exact closed vs. `blocking_status` entries),
  - Specification approval state and baseline parity status,
  - Locked `Allowed-Files`, `Forbidden-Files`, `Database-Impact`, and active `verification_entrypoints` (explicitly noting any `null`/deferred entrypoints).

## 7. Stop and Escalation Conditions
- Emit `<decision_gate.stop_token>: <ID>` and stop immediately before editing if any required decision holds `blocking_status` or target behavior relies on `DRAFT`/`PROPOSED` specs.
- Stop with `BLOCKED_BY_DEPENDENCY` if an upstream `workflow_order` stage or prerequisite work item is incomplete.
- Stop with `BASELINE_MISMATCH` if documented baseline assumptions contradict existing code or migration state.
- Stop with `SCOPE_VIOLATION` if completing the task requires modifying `Forbidden-Files`, protected schemas without an approved change request, or adding `forbidden_dependencies`. Escalate blockers directly to Human Project Lead / Repo Owners without selecting defaults automatically.

## 8. Security Boundaries
- Never invent API routes, payloads, status codes, schema fields, or approvals to clear a blocked gate.
- Never read or echo secret `.env` files, credentials, or raw PII during baseline inspection.
- Strictly read-only execution; this skill holds zero authority to approve decisions, promote `DRAFT` documents, or override `security-boundaries.md`.

## 9. Verification Requirements
- Every gate decision (`GO` or `BLOCKED`) must cite exact inspected file paths, section headings/IDs, and observed decision statuses read directly during this run.
- Do not claim upstream gates pass from memory without checking actual source files and `git status` / branch target cleanly.
