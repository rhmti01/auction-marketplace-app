---
name: session-handoff
disable-model-invocation: true
description: >-
  Generate a concise, verified continuity handoff note strictly complying with .agents/project/profile.yaml handoff_policy without committing transient handoff files or inventing unverified progress. Invoke explicitly when transferring work across sessions or collaborators.
---

# Session Handoff (`session-handoff`)

## 1. Identity and Description
- **Canonical Skill ID:** `session-handoff`
- **Layer:** Universal Base (`MANIFEST.yaml` -> `components.core_skills` -> `session-handoff`)
- **Invocation Mode:** Explicit user invocation (`disable-model-invocation: true`) reading `.agents/MANIFEST.yaml` -> `.agents/project/profile.yaml` (`handoff_policy`, `git_governance`, `decision_gate`, `verification_entrypoints`).

## 2. Purpose and Invocation Conditions
Preserve accurate cross-session and cross-developer state without leaving transient Markdown handoff clutter in the repository.
Invoke explicitly whenever:
- Pausing an active implementation/audit session mid-task or handing off a partially verified branch to a peer developer,
- Recording verified blockers, observed command outputs, and exact next actions into an external tracker comment or ephemeral artifact.

## 3. Required Inputs
- Active task/issue reference, current branch, `HEAD` commit hash, and `git status` scope.
- List of modified/created files, observed post-final-edit verification outputs, known blockers (`<decision_gate.stop_token>: <ID>` or environment gaps), and pending next steps.
- `profile.yaml:handoff_policy` (`storage_mechanism`, `commit_handoff_files`).

## 4. Preconditions
- Must check live repository state (`git branch --show-current`, `git rev-parse --short HEAD`, `git status --short`) before summarizing; never rely on memory alone.
- Must read `profile.yaml:handoff_policy` to enforce approved storage channel and non-commit rules.

## 5. Execution Procedure
1. **Inspect Policy & Git State:** Read `profile.yaml:handoff_policy` and inspect current branch, `HEAD`, modified/untracked files, and recent commits via read-only Git commands.
2. **Collect Verified Evidence Only:** Gather only directly observed test, build, lint, or audit command outputs run after the latest edit. Clearly tag anything unrun, stale, or deferred (`verification_entrypoints.<key>: null`) as `UNVERIFIED` or `STALE (pre-edit)`.
3. **Document Decision & Scope State:** Record locked `Allowed-Files`, remaining unresolved decisions (`<decision_gate.stop_token>: <ID>`), and any open failure states without guessing resolutions.
4. **Publish Strictly per `handoff_policy`:** Format the structured handoff note for the configured `handoff_policy.storage_mechanism` (such as an issue/PR comment or ephemeral session artifact). If `handoff_policy.commit_handoff_files` is `false`, confirm zero `HANDOFF*.md` or transient session notes exist inside the repository working tree.

## 6. Expected Outputs
- Structured handoff summary containing:
  - Branch, `HEAD` commit, Task/Issue ref, and exact changed/untracked paths,
  - Completed work vs. remaining open items,
  - Decision/blocker states and exact failing/deferred checks,
  - Observed post-final-edit command table (status, exit code, scope),
  - Immediate actionable next step for resuming session/peer owner.

## 7. Stop and Escalation Conditions
- If a requested destination requires committing a transient handoff file when `handoff_policy.commit_handoff_files: false`, refuse and route output cleanly to an ephemeral artifact or issue/PR comment instead.
- If `git status` or active file paths reveal leaked secrets or unintended out-of-scope edits, flag `DATA_RISK` / `SCOPE_VIOLATION` prominently at the top of the handoff for human remediation.

## 8. Security Boundaries
- Never include `.env` contents, tokens, private keys, database passwords, or un-sanitized PII in handoff notes or comments.
- Never fabricate test passes, erase failing diagnostics, or claim unreviewed code is merge-ready.
- Never modify application source files or commit/push changes solely to save a handoff note.

## 9. Verification Requirements
- `git status --short` confirms zero tracked or untracked `HANDOFF*.md` files created inside the repository when `commit_handoff_files: false`.
- Every file path, commit SHA, and command exit status cited in the handoff matches live observed outputs from this session.
