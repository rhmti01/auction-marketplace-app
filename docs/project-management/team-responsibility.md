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
| **Sana Salimi** | Not named in earlier repository docs (`ADR-001` referenced an unnamed `"Second Developer"`; `sanichi <sanichi2003@gmail.com>` authored Phase 1 domain docs & models `a0bfd1b`..`caaecc6`). **Explicitly confirmed by Project Lead (`rhmti01`) as Backend DRI.** | 1. **Backend DRI (`backend/`):** Directly Responsible Assignee across all **`18` `Backend` tasks (`52` pts)** (`S1`–`S4`: Django Views, Forms/`ModelForms`, Services, `transaction.atomic()`/`select_for_update()` locks, Admin hardening, `manage.py` scheduler/seed, and backend unit/Form/validation tests inside those BE deliverables).<br>2. **Peer Co-Reviewer:** Reviews Frontend & Infra PRs and provides mandatory dual co-signoff on all Integration Contract PRs (`S1-PB01-INT-01`..`S4-PB14-INT-01`) + Backend fixture co-verification on `S1-PB04-INT-02` and `S4-PB16-TEST-01`. | **Remaining Open Gaps (`OQ-TEAM-01B` & `OQ-TEAM-01C`):**<br>1. Exact **GitHub username** and repository collaborator status remain unverified prior to GitHub Issue assignment (`never invent GitHub handle from git author sanichi`).<br>2. Ownership of the **5 dedicated `Testing` workstream tasks (`19` pts)** (`S1-PB04-TEST-01`, `S2-PB09-TEST-01`, `S3-PB10-TEST-01`, `S3-PB12-TEST-01`, `S4-PB14-TEST-01`) remains **`TBD`**. |

---

## 2. Documented Correction: Eliminating Ambiguous Joint Ownership (`Single-DRI Rule`)

Per GitHub Issues governance requirements (*"Every task must have one directly responsible assignee; do not assign joint ownership ambiguously"*), the **7 cross-stack tasks** previously marked `Abolfazl Rahmati + TBD` remain cleanly assigned to one DRI while incorporating the confirmed Backend DRI (`Sana Salimi`):
- **`S1-PB01-INT-01`, `S2-PB06-INT-01`, `S3-PB10-INT-01`, `S3-PB11-INT-01`, `S4-PB14-INT-01` (5 Contract-Gate Integration Tasks):** Directly assigned (`DRI`) to **`Abolfazl Rahmati`** (consistent with `ADR-001` §2.6 and `16-agent-execution-rules.md` §8 placing initial shared contract/monorepo prep on `rhmti01`) with **Mandatory Co-Reviewer / Co-Signoff: `Sana Salimi` (`Backend DRI`)** on every Contract PR per `.github/ISSUE_TEMPLATE/contract-change.yml`.
- **`S1-PB04-INT-02` (Live Session/CSRF Wiring & GATE-ACC Playwright) & `S4-PB16-TEST-01` (`GATE-PHASE2` Playwright E2E):** Directly assigned (`DRI`) to **`Abolfazl Rahmati`** (consistent with `ADR-001` & `agent-system/architecture.md` §2.4 placing Playwright & `frontend/` under `rhmti01`) with **Mandatory Co-Verification & Backend Support: `Sana Salimi` (`Backend DRI`) + `TBD` (`Testing DRI`)** for PostgreSQL fixtures, `SEED-01..15`, and server logs.
- All **18 `Backend` tasks (`52` pts)** are now directly assigned to **`Sana Salimi`** (explicit Project Lead confirmation). All **5 dedicated `Testing` workstream tasks (`19` pts)** remain explicitly **`TBD`** pending `OQ-TEAM-01C` — never auto-assigned without explicit authorization and never shifted onto the Scrum Master.

---

## 3. Single-DRI Workstream & Responsibility Allocation (44 Tasks / 130 Provisional Pts)

| Workstream | Directly Responsible Assignee (DRI) | Mandatory Peer Co-Reviewer | Tasks & Provisional Points |
|---|---|---|---|
| **Infrastructure** (`frontend/` + FE CI) | **Abolfazl Rahmati** | **Sana Salimi** *(pending `OQ-TEAM-01B` GitHub handle)* | 1 task (`5` pts) |
| **Frontend** (`frontend/` UI, RHF, Fetch, RTL) | **Abolfazl Rahmati** | **Sana Salimi** | 13 tasks (`37` pts) |
| **Integration** (Layer 2 `DEC-*`, OpenAPI/DTOs, Live Auth E2E) | **Abolfazl Rahmati** *(DRI)* | **Sana Salimi** *(Mandatory Dual Sign-off; + `TBD` on `S1-PB04-INT-02`)* | 6 tasks (`14` pts) |
| **Testing — Browser E2E** (`GATE-PHASE2` Playwright E2E) | **Abolfazl Rahmati** *(DRI)* | **Sana Salimi (`Backend`) / `TBD` (`Testing`)** | 1 task (`3` pts) |
| **Backend** (`backend/` Django Views, Forms, Services, Admin, Scheduler, Seed + BE unit checks) | **Sana Salimi** | **Abolfazl Rahmati** | 18 tasks (`52` pts) |
| **Testing — Dedicated BE & PG Concurrency Suites** (`AC-*`, `DB-G08` locks) | **`TBD`** *(pending `OQ-TEAM-01C`)* | **Abolfazl Rahmati & Sana Salimi** | 5 tasks (`19` pts) |

### Sprint-by-Sprint Single-DRI Distribution

| Directly Responsible Assignee (DRI) | Sprint 1 (`PB01–04`) | Sprint 2 (`PB05–09`) | Sprint 3 (`PB10–13`) | Sprint 4 (`PB14–16`) | Total Tasks | Total Provisional Pts |
|---|---|---|---|---|---|---|
| **Abolfazl Rahmati** *(Frontend, Infra, Contract-Gate DRI, E2E DRI + Scrum Master/Lead)* | 7 tasks (`19` pts) | 5 tasks (`15` pts) | 6 tasks (`15` pts) | 3 tasks (`10` pts) | **21** | **59 pts** |
| **Sana Salimi** *(Confirmed Backend DRI)* | 4 tasks (`8` pts) | 5 tasks (`13` pts) | 4 tasks (`16` pts) | 5 tasks (`15` pts) | **18** | **52 pts** |
| **`TBD`** *(Unconfirmed Dedicated Testing DRI — `OQ-TEAM-01C`)* | 1 task (`3` pts) | 1 task (`3` pts) | 2 tasks (`8` pts) | 1 task (`5` pts) | **5** | **19 pts** |
| **Sprint Totals** | **12 tasks (30 pts)** | **11 tasks (31 pts)** | **12 tasks (39 pts)** | **9 tasks (30 pts)** | **44** | **130 pts** |

---

## 4. Scrum Master Governance Overlay (Abolfazl Rahmati)

Visible governance responsibilities executed alongside Frontend/Contract DRI scope (not folded into unestimated engineering tasks):
- Gatekeeper for **Definition of Ready** before any Issue enters `Ready` and **Definition of Done** before merge.
- Facilitates pre-Sprint `DEC-*` / `AUD-06` batch sign-offs (`sprint-01-decision-brief.md`) and closes `OQ-TEAM-01B` (`Sana Salimi` GitHub handle) / `OQ-TEAM-01C` (`Testing` ownership).
- Coordinates `CON-05` Instructor/TA approval tracking without overclaiming academic compliance.
- Protects `protect-main` PR review discipline (`1` required approving review becomes mutual once Sana Salimi's GitHub collaborator handle is verified under `OQ-TEAM-01B`).
