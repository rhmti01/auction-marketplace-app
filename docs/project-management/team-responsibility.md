# Team Responsibility & Single-DRI Ownership Matrix

**Authoritative Sources Audited:**
- `README.md`, `AGENTS.md`, `docs/adr/ADR-001-monorepo-react-django-architecture.md`
- `docs/engineering/agent-system/architecture.md`, `docs/phase2/10-cross-app-contracts.md`, `docs/phase2/15-implementation-roadmap.md`, `docs/phase2/16-agent-execution-rules.md`
- `.github/ISSUE_TEMPLATE/*.yml`, `.github/pull_request_template.md`, `.github/workflows/backend-ci.yml`
- Live GitHub Ruleset `protect-main` (`ruleset_id: 28402872`) & Git history (`git log --all`)

---

## 1. Evidence-Based Team Roster

| Team Member | Verified Evidence in Repository | Confirmed Scope & Ownership | Unconfirmed / Open Gaps |
|---|---|---|---|
| **Abolfazl Rahmati** (`rhmti01`) | Named in `ADR-001`, `15-implementation-roadmap.md`, `16-agent-execution-rules.md` §8, `agent-system/architecture.md`, `.github/ISSUE_TEMPLATE/contract-change.yml`, and PRs #1–#17 as Project Lead, Frontend/UI & Design System owner + initial contract/monorepo lead. | 1. **Project Lead & Approver:** Closes `DEC-*` / `AUD-06` gates, drives `CON-05` academic resolution, reviews PRs to `main`.<br>2. **Scrum Master / Parent PB Coordinator:** Sprint cadence, DoR/DoD governance, dependency/blocker tracking.<br>3. **Frontend Owner (`frontend/`):** React, Vite, TypeScript, React Router, Tailwind CSS, shadcn/ui, Figwright MCP, RHF, Native Fetch client, Vitest/RTL, Playwright E2E.<br>4. **Contract & E2E Gate DRI:** Single DRI for authoring/coordinating Layer 2 Integration contracts (`16` §8) and Playwright E2E suites. | Sprint 1: `10` tasks / `24` Full Scope pts (`4` Existing, `2` Stage 4, **`18` Post-GO**). |
| **Sana Salimi** (`sanichi`) | `sanichi <sanichi2003@gmail.com>` authored Phase 1 domain docs & models (`a0bfd1b`..`caaecc6`). **Confirmed by Project Lead (`rhmti01`) on `2026-12-06` as Backend DRI (`OQ-TEAM-01A/B/C` CLOSED).** | 1. **Backend DRI (`backend/`):** Backend Implementation, Database Engineering (`MCR-001`), Backend Technical Review.<br>2. **Reciprocal Independent Tester & PR Reviewer:** Independent Tester & GitHub PR Reviewer for all tasks implemented by `rhmti01` (`IMPLEMENTER != INDEPENDENT TESTER`). | Sprint 1: `10` tasks / `17` Full Scope pts (`7` Stage 6 `MCR-001`, **`10` Post-GO**). |

---

## 2. Reciprocal Cross-Testing & Review Governance (`Single-DRI Rule`)

Per GitHub Issues governance and the **Approved Two-Person Reciprocal Cross-Testing Governance (`OQ-TEAM-01C` CLOSED)**, the project has **exactly two human members (`rhmti01` and `sanichi`)** and **zero external, fictional, or `TBD` reviewers/testers**:

- **No Self-Testing / No Self-Approval:** An Implementer cannot independently test their own work and cannot approve their own PR.
- **Separate Evidence & Checklists:** With two team members, the Independent Tester and PR Reviewer may be the same person, but **testing evidence and code review checklists must remain separate**.
- **`S1-PB04-TEST-01` (Independent API Testing):** `Abolfazl Rahmati` (`rhmti01`) authors the independent PostgreSQL API/CSRF test suite for Sana's backend implementation; `Sana Salimi` (`sanichi`) reviews the test-suite deliverable itself (she does **not** act as independent tester of her own backend).
- **Contract & Model-Change Dual Sign-Off:** All `Integration` / Contract PRs require explicit Co-Signoff by both `rhmti01` and `sanichi`.
- **Parent Issue Ownership:** In GitHub Parent PB Issues (`PB01`–`PB04`), `rhmti01` is assigned strictly as **Product Owner / Parent Backlog Coordinator**, distinct from Child Task Implementers.

---

## 3. Single-DRI Workstream & Responsibility Allocation (52 Tasks / 141 Provisional Pts)

| Workstream | Directly Responsible Assignee (DRI) | Independent Tester & PR Reviewer | Tasks & Full Scope Points |
|---|---|---|---|
| **Infrastructure** (`frontend/` + FE CI) | **Abolfazl Rahmati** (`rhmti01`) | **Sana Salimi** (`sanichi`) | 1 task (`5` pts: `3` Existing, `1` Stage 4, `1` Post-GO) |
| **Frontend** (`frontend/` UI, RHF, Fetch, RTL) | **Abolfazl Rahmati** (`rhmti01`) | **Sana Salimi** (`sanichi`) | 15 tasks (`39` pts) |
| **Integration** (Layer 2 `DEC-*`, OpenAPI/DTOs, Live Auth E2E) | **Abolfazl Rahmati** (`rhmti01`) | **Sana Salimi** (`sanichi`) *(Mandatory Co-Signoff)* | 6 tasks (`14` pts) |
| **Testing — Browser E2E** (`GATE-PHASE2` Playwright E2E) | **Abolfazl Rahmati** (`rhmti01`) | **Sana Salimi** (`sanichi`) | 1 task (`3` pts) |
| **Backend** (`backend/` Models, Migrations, Admin, Views, Forms, Services) | **Sana Salimi** (`sanichi`) | **Abolfazl Rahmati** (`rhmti01`) | 24 tasks (`61` pts; incl. `4` Stage 6 `MCR-001` tasks = `7` pts) |
| **Testing — Dedicated BE & PG Concurrency Suites** (`AC-*`, `DB-G08`) | **Abolfazl Rahmati** (`rhmti01`) *(Independent Tester of Sana's BE)* | **Sana Salimi** (`sanichi`) *(PR Reviewer of test suite)* | 5 tasks (`19` pts) |

### Sprint-by-Sprint Single-DRI Distribution

| Directly Responsible Assignee (DRI) | Sprint 1 (`PB01–04`) | Sprint 2 (`PB05–09`) | Sprint 3 (`PB10–13`) | Sprint 4 (`PB14–16`) | Total Tasks | Total Full Scope Pts |
|---|---|---|---|---|---|---|
| **Abolfazl Rahmati (`rhmti01`)** *(Frontend, Infra, Contract, E2E & Independent BE Testing)* | 10 tasks (`24` Full Scope pts / **`18` Post-GO pts**) | 6 tasks (`18` pts) | 8 tasks (`23` pts) | 4 tasks (`15` pts) | **28** | **80 pts** |
| **Sana Salimi (`sanichi`)** *(Backend DRI + Independent FE/INT/E2E Testing & PR Review)* | 10 tasks (`17` Full Scope pts: `7` Stage 6 + **`10` Post-GO pts**) | 5 tasks (`13` pts) | 4 tasks (`16` pts) | 5 tasks (`15` pts) | **24** | **61 pts** |
| **Sprint Totals** | **20 tasks (41 Full Scope / 28 Post-GO pts)** | **11 tasks (31 pts)** | **12 tasks (39 pts)** | **9 tasks (30 pts)** | **52** | **141 pts** |

---

## 4. Scrum Master Governance Overlay (Abolfazl Rahmati)

Visible governance responsibilities executed alongside Frontend/Contract DRI scope:
- Gatekeeper for **Definition of Ready** before any Issue enters `Ready` and **Definition of Done** before merge.
- Facilitates pre-Sprint `DEC-*` / `AUD-06` batch sign-offs and enforces `rhmti01` <-> `sanichi` reciprocal cross-testing.
- Coordinates `CON-05` Instructor/TA approval tracking without overclaiming academic compliance.
- Protects `protect-main` PR review discipline (`1` required approving review enforced reciprocally between `rhmti01` and `sanichi`).
