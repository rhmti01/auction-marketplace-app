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
| **Abolfazl Rahmati** (`rhmti01`) | Named in `ADR-001`, `15-implementation-roadmap.md`, `16-agent-execution-rules.md` §8, `agent-system/architecture.md`, `.github/ISSUE_TEMPLATE/contract-change.yml`, and PRs #1–#8 as Project Lead, Frontend/UI & Design System owner + initial contract/monorepo lead. Confirmed in prompt as **Project Lead, Scrum Master, and Frontend development responsibility**. | 1. **Project Lead & Approver:** Closes `DEC-*` / `AUD-06` gates, drives `CON-05` academic resolution, reviews PRs to `main`.<br>2. **Scrum Master:** Sprint cadence, DoR/DoD governance, dependency/blocker tracking (distinct from Backend coding).<br>3. **Frontend Owner (`frontend/`):** React, Vite, TypeScript, React Router, Tailwind CSS, shadcn/ui, Figwright MCP, RHF, Native Fetch client, Vitest/RTL, Playwright E2E.<br>4. **Contract & E2E Gate DRI:** Single DRI for authoring/coordinating Layer 2 Integration contracts (`16` §8) and Playwright E2E suites (`subject to mandatory Sana Salimi Backend peer review`). | Workload risk in Sprint 1 (`19` pts DRI + Scrum Master + DEC reviews). |
| **Sana Salimi** (`sanichi`) | `sanichi <sanichi2003@gmail.com>` authored Phase 1 domain docs & models (`a0bfd1b`..`caaecc6`). **Explicitly confirmed by Project Lead (`rhmti01`) on `2026-12-06` as Backend DRI with GitHub handle `sanichi` (`OQ-TEAM-01A/B/C` CLOSED).** | 1. **Backend DRI (`backend/`):** Backend Implementation, Database Engineering, Backend Technical Review.<br>2. **Reciprocal Independent Tester & PR Reviewer:** Independent Tester & GitHub PR Reviewer for all tasks implemented by `rhmti01` (`IMPLEMENTER != INDEPENDENT TESTER`). | **Resolved (`2026-12-06`):** `OQ-TEAM-01A/B/C` closed. *(Legacy `TBD` testing rows in `task-register.csv` and `sprints/sprint-01..04.md` are flagged for Stage 3 Sprint Planning remediation).* |

---

## 2. Documented Correction: Eliminating Ambiguous Joint Ownership (`Single-DRI Rule`)

Per GitHub Issues governance requirements (*"Every task must have one directly responsible assignee; do not assign joint ownership ambiguously"*), and the **Approved Two-Person Reciprocal Cross-Testing Governance (`2026-12-06`, `OQ-TEAM-01C` CLOSED)**, the project has **exactly two human members (`rhmti01` and `sanichi`)** and **zero external or `TBD` testers**:
- **`S1-PB01-INT-01`, `S2-PB06-INT-01`, `S3-PB10-INT-01`, `S3-PB11-INT-01`, `S4-PB14-INT-01` (5 Contract-Gate Integration Tasks):** Directly assigned (`DRI`) to **`Abolfazl Rahmati`** (consistent with `ADR-001` §2.6 and `16-agent-execution-rules.md` §8 placing initial shared contract/monorepo prep on `rhmti01`) with **Mandatory Co-Reviewer / Co-Signoff: `Sana Salimi` (`Backend DRI`)** on every Contract PR per `.github/ISSUE_TEMPLATE/contract-change.yml`.
- **`S1-PB04-INT-02` (Live Session/CSRF Wiring & GATE-ACC Playwright) & `S4-PB16-TEST-01` (`GATE-PHASE2` Playwright E2E):** Directly assigned (`DRI`) to **`Abolfazl Rahmati` (`rhmti01`)** with **Mandatory Independent Tester & PR Reviewer: `Sana Salimi` (`sanichi`)** for PostgreSQL fixtures, `SEED-01..15`, and server logs.
- All **18 `Backend` tasks (`52` pts)** are assigned to **`Sana Salimi` (`sanichi`)** with **Independent Tester & PR Reviewer: `Abolfazl Rahmati` (`rhmti01`)**.<br>- **Reciprocal Cross-Testing Rule (`IMPLEMENTER != INDEPENDENT TESTER`):** Every task implemented by `rhmti01` has `sanichi` as Independent Tester & PR Reviewer; every task implemented by `sanichi` has `rhmti01` as Independent Tester & PR Reviewer. The 5 dedicated `Testing` workstream tasks currently marked `TBD` in `task-register.csv` and `sprints/sprint-01..04.md` are flagged as governance inconsistencies to be reassigned under this reciprocal rule during **Stage 3 Sprint Planning remediation**.

---

## 3. Single-DRI Workstream & Responsibility Allocation (44 Tasks / 130 Provisional Pts)

| Workstream | Directly Responsible Assignee (DRI) | Mandatory Peer Co-Reviewer | Tasks & Provisional Points |
|---|---|---|---|
| **Infrastructure** (`frontend/` + FE CI) | **Abolfazl Rahmati** (`rhmti01`) | **Sana Salimi** (`sanichi`) | 1 task (`5` pts) |
| **Frontend** (`frontend/` UI, RHF, Fetch, RTL) | **Abolfazl Rahmati** | **Sana Salimi** | 13 tasks (`37` pts) |
| **Integration** (Layer 2 `DEC-*`, OpenAPI/DTOs, Live Auth E2E) | **Abolfazl Rahmati** (`rhmti01`) | **Sana Salimi** (`sanichi`) *(Mandatory Co-Signoff & Independent Tester)* | 6 tasks (`14` pts) |
| **Testing — Browser E2E** (`GATE-PHASE2` Playwright E2E) | **Abolfazl Rahmati** (`rhmti01`) | **Sana Salimi** (`sanichi`) | 1 task (`3` pts) |
| **Backend** (`backend/` Django Views, Forms, Services, Admin, Scheduler, Seed + BE unit checks) | **Sana Salimi** | **Abolfazl Rahmati** | 18 tasks (`52` pts) |
| **Testing — Dedicated BE & PG Concurrency Suites** (`AC-*`, `DB-G08` locks) | **Stage 3 Remediation Required** *(currently `TBD` in `task-register.csv`; must follow `IMPLEMENTER != INDEPENDENT TESTER`)* | Reciprocal (`rhmti01` <-> `sanichi`) | 5 tasks (`19` pts) |

### Sprint-by-Sprint Single-DRI Distribution

| Directly Responsible Assignee (DRI) | Sprint 1 (`PB01–04`) | Sprint 2 (`PB05–09`) | Sprint 3 (`PB10–13`) | Sprint 4 (`PB14–16`) | Total Tasks | Total Provisional Pts |
|---|---|---|---|---|---|---|
| **Abolfazl Rahmati** *(Frontend, Infra, Contract-Gate DRI, E2E DRI + Scrum Master/Lead)* | 7 tasks (`19` pts) | 5 tasks (`15` pts) | 6 tasks (`15` pts) | 3 tasks (`10` pts) | **21** | **59 pts** |
| **Sana Salimi** *(Confirmed Backend DRI)* | 4 tasks (`8` pts) | 5 tasks (`13` pts) | 4 tasks (`16` pts) | 5 tasks (`15` pts) | **18** | **52 pts** |
| **Legacy `TBD` Rows** *(Flagged for Stage 3 Reassignment under `rhmti01` <-> `sanichi`)* | 1 task (`3` pts) | 1 task (`3` pts) | 2 tasks (`8` pts) | 1 task (`5` pts) | **5** | **19 pts** |
| **Sprint Totals** | **12 tasks (30 pts)** | **11 tasks (31 pts)** | **12 tasks (39 pts)** | **9 tasks (30 pts)** | **44** | **130 pts** |

---

## 4. Scrum Master Governance Overlay (Abolfazl Rahmati)

Visible governance responsibilities executed alongside Frontend/Contract DRI scope (not folded into unestimated engineering tasks):
- Gatekeeper for **Definition of Ready** before any Issue enters `Ready` and **Definition of Done** before merge.
- Facilitates pre-Sprint `DEC-*` / `AUD-06` batch sign-offs (`sprint-01-decision-brief.md`) and enforces `OQ-TEAM-01A/B/C` (`rhmti01` <-> `sanichi` reciprocal cross-testing; Project Lead exclusively creates GitHub Issues/Milestones).
- Coordinates `CON-05` Instructor/TA approval tracking without overclaiming academic compliance.
- Protects `protect-main` PR review discipline (`1` required approving review enforced reciprocally between `rhmti01` and `sanichi`).
