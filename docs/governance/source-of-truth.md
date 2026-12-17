# Source of Truth (SSoT) & Change-Control Governance

- **Status:** APPROVED (Stage 1 — `G2`, Owner Approval Date: `2026-12-06`)
- **Project Lead & Approver:** Abolfazl Rahmati (`rhmti01`)
- **Backend DRI & Reciprocal Reviewer:** Sana Salimi (`sanichi`)
- **Baseline Commit:** `3896faa43b9e7447f0475c580bcf857a2d5be287` (`main`)

> **Governance Rule:** Every project domain has **exactly one Canonical Source of Truth (SSoT)**. Derived documents summarize or operationalize the SSoT and must never override it. When a derived document conflicts with the canonical source, the canonical source prevails and the derived document must be reconciled via PR.

---

## 1. Mandatory Team & Reciprocal Cross-Testing Governance

The project is executed by **exactly two human team members**. There are **no external testers, external reviewers, or `TBD` assignments**.

| Team Member | GitHub Handle | Primary Ownership | Reciprocal Testing & PR Review Role |
|---|---|---|---|
| **Abolfazl Rahmati** | `rhmti01` | Project Lead, Final Product & Architecture Decision Authority, Frontend DRI, Documentation Owner, GitHub Issues & Milestone Creator | Independent Tester & GitHub PR Reviewer for all tasks implemented by `sanichi` |
| **Sana Salimi** | `sanichi` | Backend DRI, Backend Implementation (`backend/`), Database Engineering, Backend Technical Review | Independent Tester & GitHub PR Reviewer for all tasks implemented by `rhmti01` |

### Core Assignment Invariant (`IMPLEMENTER != INDEPENDENT TESTER`)

| Implementer (GitHub Issue Assignee) | Independent Tester (Issue Body + Verification) | GitHub PR Reviewer |
|---|---|---|
| Abolfazl Rahmati (`rhmti01`) | Sana Salimi (`sanichi`) | `sanichi` |
| Sana Salimi (`sanichi`) | Abolfazl Rahmati (`rhmti01`) | `rhmti01` |

- **Single-DRI Rule:** Every task has one Implementer (assigned as the GitHub Issue Assignee) and one Independent Tester (explicitly named in the GitHub Issue body and assigned as the GitHub PR Reviewer upon PR creation).
- **No Self-Approval:** Self-testing by the Implementer does not replace independent verification.
- **GitHub Issues Authority:** Only the Project Lead (`rhmti01`) creates GitHub Issues and Milestones.
- **Co-Signoff Evidence Rule:** Approvals recorded on `2026-12-06` carry explicit Project Lead (`rhmti01`) sign-off. No decision or contract may be marked as co-signed by Sana Salimi (`sanichi`) without explicit recorded evidence of her approval.

---

## 2. Canonical Source of Truth Matrix (13 Domains)

| # | Domain | Domain Owner | Mandatory Reviewer | Canonical Source (SSoT) | Derived / Supporting Documents | Change-Control Requirements |
|---|---|---|---|---|---|---|
| **1** | **Academic Baseline (SE2)** | `rhmti01` | `sanichi` *(technical alignment)*; SE2 Instructor/TA *(academic grading)* | SE2 Academic SRS `G09-T03` *(IEEE 830, UML, `PB01`–`PB16`, Sprints 1–4)* + [course-tracks.md](course-tracks.md) + [04-open-decisions.md](../phase2/04-open-decisions.md) | [README.md](../../README.md), [00-master-spec.md](../phase2/00-master-spec.md), [open-questions.md](../project-management/open-questions.md) | `main` follows SE2 (`ADR-001` React SPA + Scrum); Web Programming `Django Templates` and 4-phase terms belong exclusively to `phase-2-demo` (`CON-05` resolved by track separation). |
| **2** | **Product Requirements & Backlog** | `rhmti01` | `sanichi` | [01-feature-inventory.md](../phase2/01-feature-inventory.md) & [02-business-rules.md](../phase2/02-business-rules.md) (`PB01`–`PB16`, `FR`, `BR`, `NFR`) | [03-roles-permissions.md](../phase2/03-roles-permissions.md), [sprints/](../project-management/sprints/) | Changes require Project Lead approval and PR review by `sanichi`; trace affected `PB*`/`FR*` and acceptance criteria. |
| **3** | **Architecture & ADRs** | `rhmti01` | `sanichi` | [ADR-001-monorepo-react-django-architecture.md](../adr/ADR-001-monorepo-react-django-architecture.md) | [README.md](../../README.md), [15-implementation-roadmap.md](../phase2/15-implementation-roadmap.md), [16-agent-execution-rules.md](../phase2/16-agent-execution-rules.md) | Stack exclusions (no DRF, SQLite, Next.js, Redux/Zustand, TanStack Query) are enforced by CI and Agent rules; changes require a new/amended ADR via PR. |
| **4** | **Decision Register** | `rhmti01` | `sanichi` *(dual signoff for cross-stack)* | [04-open-decisions.md](../phase2/04-open-decisions.md) (`DEC-*`, `MCR-*`, `AUD-06`, `CON-*`) & [decision-register.md](../engineering/agent-system/decision-register.md) (`DEC-AG-*`) | [open-questions.md](../project-management/open-questions.md), [sprint-01-decision-brief.md](../project-management/sprint-01-decision-brief.md) | Only Project Lead (`rhmti01`) may transition `OPEN` -> `APPROVED`; agents must halt with `BLOCKED_BY_DECISION: DEC-ID` on `OPEN` gates. |
| **5** | **Database Schema & Migrations** | `sanichi` | `rhmti01` | [05-database-contract.md](../phase2/05-database-contract.md) + `backend/apps/*/models.py` + `backend/apps/*/migrations/` | [data-model.md](../data-model.md), PostgreSQL constraint inventory | Model/schema edits require an approved **Model Change Request** (`05-database-contract.md` §6, e.g., `MCR-001`), forward-only migrations, preservation of the 34 baseline migrations & 29 PG constraints, and `model-change-check` + `django-verify`. |
| **6** | **Backend Source Code** | `sanichi` | `rhmti01` | `backend/` *(Django Views, Forms/`ModelForms`, Services, `JsonResponse`, Admin, Tests)* | [06-accounts-spec.md](../phase2/06-accounts-spec.md)–[14-acceptance-criteria.md](../phase2/14-acceptance-criteria.md) | Feature branch from `main`, PR reviewed by `rhmti01`, PostgreSQL-only `django-verify` CI pass, zero DRF/SQLite. |
| **7** | **Frontend Source Code** | `rhmti01` | `sanichi` | `frontend/` *(React, Vite, TypeScript, Tailwind CSS, shadcn/ui, Native Fetch, Vitest, Playwright)* | [frontend-verify](../../.agents/project/skills/frontend-verify/SKILL.md) | Feature branch from `main`, PR reviewed by `sanichi`, `frontend-verify` checks pass, no invented API/CSRF contracts outside approved Layer 2 contracts. |
| **8** | **HTTP / OpenAPI Contracts** | `rhmti01` *(Contract DRI)* | `sanichi` *(Mandatory Backend Co-Signoff)* | `docs/contracts/openapi.yaml` *(Stage 2 Layer 2 SSoT)* + [10-cross-app-contracts.md](../phase2/10-cross-app-contracts.md) (`DEC-36`) | [06-accounts-spec.md](../phase2/06-accounts-spec.md)–[09-auctions-spec.md](../phase2/09-auctions-spec.md) | Dual signoff (`rhmti01` + `sanichi`) required before modifying shared HTTP DTOs, error envelopes, URL paths, or CSRF/session flows. |
| **9** | **Project Management & Sprint Planning** | `rhmti01` | `sanichi` | [docs/project-management/README.md](../project-management/README.md), [task-register.csv](../project-management/task-register.csv), [team-responsibility.md](../project-management/team-responsibility.md) | [sprints/](../project-management/sprints/), [sprint-01-decision-brief.md](../project-management/sprint-01-decision-brief.md) | Planning baseline only; reciprocal `rhmti01` <-> `sanichi` ownership must hold across all tasks (existing `TBD` testing rows in `task-register.csv` and `sprints/` are flagged for Stage 3 remediation). |
| **10** | **GitHub Issues & PR Execution** | `rhmti01` *(Issues/Milestones)* | `sanichi` *(reciprocal PR review)* | Live GitHub Repository (`Issues`, `Milestones`, `Pull Requests`, Ruleset `protect-main` `28402872`) | [github-workflow-governance.md](../project-management/github-workflow-governance.md), [.github/ISSUE_TEMPLATE/](../../.github/ISSUE_TEMPLATE/), [.github/pull_request_template.md](../../.github/pull_request_template.md) | Only `rhmti01` creates GitHub Issues/Milestones; direct pushes to `main` are prohibited; every PR requires independent peer review. |
| **11** | **CI/CD Workflows** | `rhmti01` | `sanichi` | [.github/workflows/](../../.github/workflows/) *(e.g., `backend-ci.yml`)* | [django-verify](../../.agents/project/skills/django-verify/SKILL.md), [frontend-verify](../../.agents/project/skills/frontend-verify/SKILL.md) | Any CI workflow change requires PR review and green execution against PostgreSQL / Node environments. |
| **12** | **Agent System Architecture & Runtime Config** | `rhmti01` | `sanichi` | Operational: [AGENTS.md](../../AGENTS.md), [.agents/MANIFEST.yaml](../../.agents/MANIFEST.yaml), [.agents/project/profile.yaml](../../.agents/project/profile.yaml), `.agents/{base,project,adapters}/` | Design docs: [architecture.md](../engineering/agent-system/architecture.md), [roadmap.md](../engineering/agent-system/roadmap.md), [decision-register.md](../engineering/agent-system/decision-register.md) | Operational rules in `.agents/` and `AGENTS.md` govern runtime behavior; `DEC-AG-01`–`DEC-AG-12` are `ACCEPTED` (`PR #82`). |
| **13** | **Web Programming Track (`phase-2-demo`)** | `rhmti01` | `sanichi` | Git branch `phase-2-demo` *(pure Django + Django Templates, 4 Course Phases)* + [course-tracks.md](course-tracks.md) | Separate docs on `phase-2-demo` *(none on `main`)* | Strictly isolated from `main` (SE2 React SPA + Scrum); never use SE2 `PB`/`Sprint` terms on `phase-2-demo`, never use Web Phases/Django Templates to block `main`, and never merge `phase-2-demo` into `main` or vice versa. |

---

## 3. Mandatory Conceptual Distinctions

1. **Current Implementation vs. Target Architecture**
   - *Current implementation* is established strictly by actual source code and Git state on `main` (`3896faa`: `backend/` with Phase 1 models, Django Admin, 34 applied migrations, 47 passing tests; scaffolded `frontend/`; empty `docs/contracts/openapi.yaml` with `paths: {}`).
   - *Target architecture* is defined by `ADR-001` and approved `DEC-*` / `MCR-*` specifications. Planning or architecture documents must never be cited as proof that a feature is already implemented in code.

2. **OpenAPI Contract vs. Actual Django Implementation**
   - `docs/contracts/openapi.yaml` (paired with `10-cross-app-contracts.md`) is the **design and integration contract SSoT** for Layer 2 HTTP endpoints (`DEC-36`).
   - Actual runtime endpoints, Django Views, Forms, and `JsonResponse` payloads live in `backend/`. Contract entries do not implement backend behavior, and backend changes must stay synchronized with `openapi.yaml` via dual-reviewed PRs.

3. **Task Register / Sprint Docs vs. GitHub Execution Status**
   - `docs/project-management/task-register.csv` and `docs/project-management/sprints/` record the **planned baseline** (IDs, scope, provisional estimates, dependencies).
   - **Live execution status** (`Ready`, `In Progress`, `In Review`, `Done`, active assignees, blockers, and PR links) lives exclusively in **GitHub Issues and Milestones**.

4. **Agent Documentation vs. Operational Agent Configuration**
   - `docs/engineering/agent-system/*` documents the architectural design, roadmap, and `DEC-AG-*` decisions (`DEC-AG-05`, `DEC-AG-07`, `DEC-AG-09` remain `PROPOSED`).
   - Operational agent behavior is enforced by `AGENTS.md`, `.agents/MANIFEST.yaml`, `.agents/project/profile.yaml`, `.agents/base/`, `.agents/project/`, and `.agents/adapters/antigravity/`.
