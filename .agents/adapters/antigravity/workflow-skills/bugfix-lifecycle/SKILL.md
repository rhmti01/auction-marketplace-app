---
name: bugfix-lifecycle
description: >-
  Runtime adapter for the canonical Bug Fix Lifecycle workflow. Loads .agents/base/workflow-specs/bugfix-lifecycle.md and .agents/project/profile.yaml to enforce reproduce-first regression testing, minimal patching, independent verification, and pr-preflight.
---

# Runtime Workflow Adapter: Bug Fix Lifecycle (`bugfix-lifecycle`)

This Antigravity Skill adapter exposes the canonical portable workflow without duplicating its specification:
- **Canonical Workflow Spec:** [bugfix-lifecycle.md](../../../../base/workflow-specs/bugfix-lifecycle.md)
- **Project Profile:** [profile.yaml](../../../../project/profile.yaml)

## Runtime Execution Pointer
1. Read `.agents/base/workflow-specs/bugfix-lifecycle.md` and `.agents/project/profile.yaml` in full before editing code.
2. Isolate root cause read-only first, write a deterministic failing regression test reproducing the defect before patching, apply a minimal patch inside `Allowed-Files`, and verify via `django-verify` / `frontend-verify`, `backend-reviewer`, `contract-auditor` (where security/concurrency/contract boundaries apply), and `pr-preflight`.
3. Never guess fixes blocked by `OPEN` decisions (`BLOCKED_BY_DECISION: <DEC-ID>`) or weaken baseline tests.
