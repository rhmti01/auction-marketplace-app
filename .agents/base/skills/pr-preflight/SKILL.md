---
name: pr-preflight
description: >-
  Audit branch governance, diff containment, whitespace hygiene, forbidden dependencies, post-final-edit verification evidence, handoff policy compliance, and PR template readiness via .agents/project/profile.yaml before opening or updating a pull request.
---

# Pull Request Preflight (`pr-preflight`)

## 1. Identity and Description
- **Canonical Skill ID:** `pr-preflight`
- **Layer:** Universal Base (`MANIFEST.yaml` -> `components.core_skills` -> `pr-preflight`)
- **Profile & Script Bindings:** Reads `.agents/MANIFEST.yaml` -> `.agents/project/profile.yaml` (`git_governance`, `forbidden_dependencies`, `verification_entrypoints`, `handoff_policy`, `decision_gate`) and runs [forbidden_stack_scan.py](../../scripts/forbidden_stack_scan.py).

## 2. Purpose and Invocation Conditions
Verify that a completed branch diff is clean, policy-compliant, evidenced honestly, and ready for human peer PR review.
Invoke this skill whenever:
- Finishing Stage 5/6 of a workflow (`components.workflow_specs`) prior to creating or updating a pull request,
- Auditing working-tree or branch changes for forbidden dependencies, whitespace/diff defects, committed transient handoffs, or unverified check claims.

## 3. Required Inputs
- Active branch name, target branch (`profile.yaml:git_governance.target_branch`), and declared `Allowed-Files` / `Forbidden-Files`.
- Post-final-edit verification results and role review statuses (`code-reviewer` / `contract-auditor` where applicable).
- Task/Issue metadata required by `profile.yaml:git_governance.pr_template_path`.

## 4. Preconditions
- Implementation and remediation edits are complete (any subsequent source edit invalidates prior preflight results and requires re-running preflight).
- `.agents/project/profile.yaml` and `git_governance.pr_template_path` must be readable.

## 5. Execution Procedure
1. **Verify Branch & Commit Policy:** Inspect current branch, commits ahead of `git_governance.target_branch`, and `git status --short --untracked-files=all`. Confirm work sits on a single feature/fix/chore branch targeting `git_governance.target_branch` (`allow_stacked_branches: false` honored, never pushing directly to target branch) and commit messages match `git_governance.commit_style`.
2. **Verify Diff Containment & Hygiene:** Inspect `git diff --name-only` (and branch diff against `target_branch`) alongside `git diff --check`. Confirm `100%` of modified paths stay within `Allowed-Files`, `0` files match `Forbidden-Files`, and `0` whitespace/conflict markers exist.
3. **Run Deterministic Forbidden-Dependency Scan:** Execute `python .agents/base/scripts/forbidden_stack_scan.py --profile .agents/project/profile.yaml --git-changed` (or explicit modified path targets). Confirm `exit 0` (`violations_count == 0`).
4. **Verify Post-Final-Edit Checks:** Confirm all applicable active `profile.yaml:verification_entrypoints` ran *after the final code edit* and passed cleanly with `exit 0` and zero skipped or weakened assertions. Any `null` or deferred entrypoint dimension must be explicitly marked `NOT VERIFIED / DEFERRED`.
5. **Audit Secrets & Handoff Hygiene:** Confirm zero `.env` files, private keys, credentials, or un-sanitized DB dumps are tracked or staged, and confirm no transient session handoff artifacts exist in tracked/staged changes when `profile.yaml:handoff_policy.commit_handoff_files: false`.
6. **Assemble PR Checklist:** Populate all mandatory sections and issue links defined in `profile.yaml:git_governance.pr_template_path` strictly from observed command outputs and verified review verdicts.

## 6. Expected Outputs
- Binary PR readiness verdict (`READY_FOR_PR | BLOCKED | FAILED`) covering:
  - Branch & commit compliance (`git_governance`),
  - `Allowed-Files` containment & `git diff --check` result,
  - `forbidden_stack_scan.py` JSON summary (`exit 0`),
  - Post-final-edit `verification_entrypoints` evidence table (distinguishing verified runs vs. `NOT VERIFIED / DEFERRED`),
  - Populated PR checklist summary ready for human review submission.

## 7. Stop and Escalation Conditions
- Return `FAILED` and block PR creation if `forbidden_stack_scan.py` detects any prohibited dependency (`exit 1`), `git diff --check` reports errors, unapproved `Forbidden-Files` edits exist, secrets/transient handoffs appear in diff, or any required check fails/was not re-run post-final-edit.
- Return `BLOCKED` if open decision gates (`<decision_gate.stop_token>: <ID>`) or missing human/peer approvals remain unresolved.
- Never create, approve, or merge a PR autonomously when repository governance requires explicit human confirmation or peer review.

## 8. Security Boundaries
- Never inspect or print contents of secret `.env` files or key files while auditing staged/untracked paths.
- Never fabricate check outputs, omit failed test cases, or present deferred/null verification suites as passing.
- Advisory/verification only: does not grant merge approval or override protected-branch review gates.

## 9. Verification Requirements
- `git diff --check` must exit `0` with empty output.
- `python .agents/base/scripts/forbidden_stack_scan.py --profile .agents/project/profile.yaml --git-changed` must exit `0` with `"status": "PASS"`.
- Every check claimed in the PR checklist must trace directly to observed post-final-edit command output in the current session.
