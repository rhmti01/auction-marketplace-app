---
name: feature-lifecycle
description: >-
  Runtime adapter for the canonical Feature Development Lifecycle workflow. Loads .agents/base/workflow-specs/feature-lifecycle.md and .agents/project/profile.yaml to orchestrate pre-task-gate, scoped implementation, code-reviewer, contract-auditor, and pr-preflight.
---

# Runtime Workflow Adapter: Feature Lifecycle (`feature-lifecycle`)

This Antigravity Skill adapter exposes the canonical portable workflow without duplicating its specification:
- **Canonical Workflow Spec:** [feature-lifecycle.md](../../../../base/workflow-specs/feature-lifecycle.md)
- **Project Profile:** [profile.yaml](../../../../project/profile.yaml)

## Runtime Execution Pointer
1. Read `.agents/base/workflow-specs/feature-lifecycle.md` and `.agents/project/profile.yaml` in full before executing Stage 1.
2. Enforce Stage 1–6 separation of duties cleanly using `pre-task-gate`, domain verification skills (`django-verify`, `frontend-verify`, and `model-change-check` when authorized), read-only `contract-auditor`, `backend-reviewer` / `frontend-implementer`, and `pr-preflight`.
3. Halt immediately with `BLOCKED_BY_DECISION: <DEC-ID>` on any unresolved gate in `docs/phase2/04-open-decisions.md` or `DRAFT`-only spec dependency, and preserve mandatory human PR approval targeting `main`.
