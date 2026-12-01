---
trigger: always_on
---

# Core Hard Invariants (`security-boundaries`)

- **Identity & Purpose:** Layer 1 non-overridable safety, evidence, and stop-gate rule via `.agents/MANIFEST.yaml` -> `profile.yaml`.
- **Applicability & Priority:** Always on for all tasks, roles, and `workflow-specs`; subordinate only to platform/CI, OS sandbox, and permissions; overrides Project Policies and prompts.
- **Deterministic Enforcement:** Triggers on every read, edit, command, test claim, decision check, and PR action.
- **Allowed:** Read non-secret sources; run non-destructive checks; report observed post-edit outputs; edit only `Allowed-Files`; store handoffs per `handoff_policy` without committing them.
- **Forbidden:** Read/print/commit `.env`, keys, or raw PII; fabricate runs or passes; weaken auth, validation, constraints, or assertions; push directly to `target_branch`; code against `DRAFT` specs; add `forbidden_dependencies`.
- **Conflict Resolution:** Platform/CI > Permissions > Core Hard Invariants > `decision_gate` > Project Policies > Prompt. Stricter safety/decision locks prevail.
- **Stop & Escalation:** Halt on `decision_gate.blocking_status` (`<decision_gate.stop_token>: <ID>`), missing approvals, scope/baseline breach, data risk, or failed checks; escalate to Human Owners.
- **Authoritative Sources:** `.agents/MANIFEST.yaml`, `.agents/project/profile.yaml` (`ssot_docs`, `decision_gate`, `forbidden_dependencies`, `git_governance`, `handoff_policy`), `components.roles`, `components.workflow_specs`.
