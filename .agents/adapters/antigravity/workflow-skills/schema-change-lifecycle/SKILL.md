---
name: schema-change-lifecycle
description: >-
  Runtime adapter for the canonical Schema & Migration Change Lifecycle workflow. Loads .agents/base/workflow-specs/schema-change-lifecycle.md and .agents/project/profile.yaml to enforce Model Change Request approval, forward-only migrations, and model-change-check.
---

# Runtime Workflow Adapter: Schema Change Lifecycle (`schema-change-lifecycle`)

This Antigravity Skill adapter exposes the canonical portable workflow without duplicating its specification:
- **Canonical Workflow Spec:** [schema-change-lifecycle.md](../../../../base/workflow-specs/schema-change-lifecycle.md)
- **Project Profile:** [profile.yaml](../../../../project/profile.yaml)

## Runtime Execution Pointer
1. Read `.agents/base/workflow-specs/schema-change-lifecycle.md` and `.agents/project/profile.yaml` in full before inspecting or touching models/migrations.
2. Enforce `model-change-check` (`docs/phase2/05-database-contract.md` §6 `Model Change Request`, dual human approval, `34` baseline migrations untouched, `29` constraints preserved), inspect generated DDL via `sqlmigrate`, and verify with `django-verify`, `backend-reviewer`, `contract-auditor`, and `pr-preflight`.
3. Halt immediately with `SCOPE_VIOLATION`, `BLOCKED_BY_DECISION: <DEC-ID>`, or `DATA_RISK` on any unapproved schema edit or historical migration alteration.
