---
name: design-to-ui-lifecycle
description: >-
  Runtime adapter for the canonical Design-to-UI Foundation Lifecycle workflow. Loads .agents/base/workflow-specs/design-to-ui-lifecycle.md and .agents/project/profile.yaml to govern UI implementation under strict API/CSRF isolation until layer-2 gates close.
---

# Runtime Workflow Adapter: Design-to-UI Lifecycle (`design-to-ui-lifecycle`)

This Antigravity Skill adapter exposes the canonical portable workflow without duplicating its specification:
- **Canonical Workflow Spec:** [design-to-ui-lifecycle.md](../../../../base/workflow-specs/design-to-ui-lifecycle.md)
- **Project Profile:** [profile.yaml](../../../../project/profile.yaml)

## Runtime Execution Pointer
1. Read `.agents/base/workflow-specs/design-to-ui-lifecycle.md` and `.agents/project/profile.yaml` in full before building UI components.
2. Execute design-grounded UI shell work via `frontend-implementer` strictly inside `frontend/` `Allowed-Files`, keeping `UI-Foundation Mode` (`UI-ONLY / NO-API-WIRING`) isolated from unapproved endpoints, CSRF headers, CORS, or Vite proxy edits while `DEC-14, 15, 28, 31, 32, 33` remain `OPEN`.
3. Verify via `frontend-verify`, `contract-auditor`, and `pr-preflight` before human design and peer review.
