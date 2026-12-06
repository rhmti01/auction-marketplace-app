# Seven-Stage Governance Roadmap & Ten-Gate Alignment

- **Authority:** Owner-approved (`rhmti01`) governance roadmap for pre-implementation readiness; subordinate to [source-of-truth.md](source-of-truth.md) and [04-open-decisions.md](../phase2/04-open-decisions.md).
- **Non-Competition Rule:** This document tracks the **governance readiness stages (G1–G10)** and does not replace [15-implementation-roadmap.md](../phase2/15-implementation-roadmap.md) (Phase 2 vertical app delivery) or [task-register.csv](../project-management/task-register.csv).

---

## 1. Seven-Stage Readiness Roadmap

| Stage | Name | Gate(s) | Status (at `56ed63c` + Fast-Track Decision) | Key Evidence & Outstanding Obligations |
|---|---|---|---|---|
| **Stage 0** | Baseline Audit | `G1` | **COMPLETED** | Verified `main` baseline, PostgreSQL 17, 34 migrations, 47 baseline tests, `gentle-orchid` & `phase-2-demo` isolation. |
| **Stage 1** | Decision & Architecture Lock | `G2` | **COMPLETED** (`PR #14`, `4a5d399`) | Locked Sprint 1 `DEC-*`, `DEC-PWD-01`, `MCR-001` Strategy A, `OQ-TEAM-01A/B/C`, and [source-of-truth.md](source-of-truth.md). |
| **Stage 2** | Documentation Baseline & OpenAPI 3.1 | `G3`, `G4`, `G5` | **COMPLETED WITH NON-BLOCKING FINDINGS** (`PR #15`, `6b72dc2`) | Synchronized root/Phase 2/PM/Agent docs, [MCR-001-user-identity.md](../phase2/change-requests/MCR-001-user-identity.md), and [openapi.yaml](../contracts/openapi.yaml). `G5` academic PDF (`G09-T03.pdf` / `CON-05`) is **outside Stage 3**. |
| **Stage 3** | Project Management & GitHub Governance | `G6` | **IN PROGRESS** (`PR #16`, `PR #17`, `docs/p2-11-sprint1-backlog-baseline`) | `Tested By` governance, `validate_pm_dag.py` (`52` tasks / `141` pts), `20`-task Sprint 1 baseline, historical evidence registry, and Sprint 1 rollout package (`4` Milestones, `4` Parent PBs, `20` Sprint 1 Sub-issues). |
| **Stage 4** | Engineering Infrastructure & CI/CD | `G7` | **DEFERRED TO LATER SPRINT** *(Fast-Track Policy)* | Frontend CI workflow (`frontend-ci.yml`), automated OpenAPI 3.1 schema validation CI, Agent Kit CI, and hygiene cleanup (`tatus --short --branch`) are **deferred** and must **not** be marked completed. Local validation, independent review, and `protect-main` remain mandatory. |
| **Stage 5** | Agent System Completion | `G8` | **DEFERRED TO LATER SPRINT** *(Fast-Track Policy)* | `M3` lifecycle hooks & CI static validation (`DEC-AG-05`, `DEC-AG-07`, `DEC-AG-09` `PROPOSED`) are **deferred** and must **not** be marked completed. |
| **Stage 6** | Data Model (`MCR-001`) & Final Readiness | `G9`, `G10` | **SCOPED INTO SPRINT 1 FOUNDATION** | Controlled **`MCR-001` identity infrastructure** (`S1-PB01-MODEL-01`, `S1-PB01-DB-01`, `S1-PB01-ADM-01`, `S1-PB02-BE-01`) executes as the mandatory initial foundation of Sprint 1 before dependent product APIs. |

---

## 2. Implementation Authorization Policy (Controlled Fast-Track)

1. **`G6` — Project Management Governance Closure:** Completion of Stage 3 documentation alignment, GitHub Sprint 1 registration (`4` Parent PBs + `20` Sub-issues), and independent verification (`Stage 3.8`). **`G6` closure alone does not imply `G7`/`G8`/`G9`/`G10` have passed.**
2. **Limited Sprint 1 Authorization:** By Project Lead (`rhmti01`) fast-track decision, Sprint 1 execution is authorized to start immediately after **Stage 3.8 / `G6`** without claiming that `G7`, `G8`, `G9`, or `G10` have passed.
3. **Technical Readiness (Per-Task Gate):** Every Sprint 1 task must still satisfy its own upstream dependencies, security requirements, and acceptance criteria:
   - Mandatory initial Backend foundation tasks: `S1-PB01-MODEL-01`, `S1-PB01-DB-01`, `S1-PB01-ADM-01`, and `S1-PB02-BE-01`.
   - Dependent production APIs (`S1-PB01-BE-01`, `S1-PB02-BE-02`, `S1-PB02-BE-03`, `S1-PB03-BE-01`, `S1-PB04-BE-01`, `S1-PB04-BE-02`) must **not** start until their required identity, database, CSRF, and API-contract prerequisites are satisfied.
   - Frontend development (`S1-PB02-FE-01`, `S1-PB01-FE-01`, `S1-PB02-FE-02`, `S1-PB03-FE-01`, `S1-PB04-FE-01`, `S1-PB04-FE-02`) may proceed in parallel using the approved `openapi.yaml` contract and isolated mocks; live integration (`S1-PB04-INT-02`) must wait for the corresponding Backend endpoints.
