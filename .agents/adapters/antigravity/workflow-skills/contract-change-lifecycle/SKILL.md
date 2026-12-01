---
name: contract-change-lifecycle
description: >-
  Runtime adapter for the canonical API & Cross-Stack Contract Change Lifecycle workflow. Loads .agents/base/workflow-specs/contract-change-lifecycle.md and .agents/project/profile.yaml to enforce decision locks, dual human co-signoff, and cross-layer contract parity.
---

# Runtime Workflow Adapter: Contract Change Lifecycle (`contract-change-lifecycle`)

This Antigravity Skill adapter exposes the canonical portable workflow without duplicating its specification:
- **Canonical Workflow Spec:** [contract-change-lifecycle.md](../../../../base/workflow-specs/contract-change-lifecycle.md)
- **Project Profile:** [profile.yaml](../../../../project/profile.yaml)

## Runtime Execution Pointer
1. Read `.agents/base/workflow-specs/contract-change-lifecycle.md` and `.agents/project/profile.yaml` in full alongside `.agents/project/rules/api-contracts-and-auth.md`.
2. Halt immediately with `BLOCKED_BY_DECISION: <DEC-ID>` if any task requests runtime endpoint/envelope/auth/CSRF/CORS/proxy implementation while `DEC-14, 16, 27, 28, 31, 32, 33, 35` remain `OPEN` or contract specs remain `DRAFT` (keep untracked `docs/contracts/openapi.yaml` untouched unless explicitly assigned an approved contract task).
3. Require explicit dual human co-owner sign-off, `contract-auditor` audit, `backend-reviewer`/`frontend-verify` checks, and `pr-preflight` prior to PR review.
