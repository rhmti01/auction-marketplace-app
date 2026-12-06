# Seven-Stage Governance Roadmap & Ten-Gate Alignment

- **Authority:** Owner-approved (`rhmti01`) governance roadmap for pre-implementation readiness; subordinate to [source-of-truth.md](source-of-truth.md) and [04-open-decisions.md](../phase2/04-open-decisions.md).
- **Non-Competition Rule:** This document tracks the **seven pre-implementation readiness stages (G1–G10)** and does not replace [15-implementation-roadmap.md](../phase2/15-implementation-roadmap.md) (Phase 2 vertical app delivery) or [task-register.csv](../project-management/task-register.csv).

---

## 1. Seven-Stage Readiness Roadmap

| Stage | Name | Gate(s) | Status (at `40ccb85`) | Key Evidence & Outstanding Obligations |
|---|---|---|---|---|
| **Stage 0** | Baseline Audit | `G1` | **COMPLETED** | Verified `main` baseline, PostgreSQL 17, 34 migrations, 47 baseline tests, `gentle-orchid` & `phase-2-demo` isolation. |
| **Stage 1** | Decision & Architecture Lock | `G2` | **COMPLETED** (`PR #14`, `4a5d399`) | Locked Sprint 1 `DEC-*`, `DEC-PWD-01`, `MCR-001` Strategy A, `OQ-TEAM-01A/B/C`, and [source-of-truth.md](source-of-truth.md). |
| **Stage 2** | Documentation Baseline & OpenAPI 3.1 | `G3`, `G4`, `G5` | **COMPLETED WITH NON-BLOCKING FINDINGS** (`PR #15`, `6b72dc2`) | Synchronized root/Phase 2/PM/Agent docs, [MCR-001-user-identity.md](../phase2/change-requests/MCR-001-user-identity.md), and [openapi.yaml](../contracts/openapi.yaml). **Outstanding:** `G5` academic document alignment (`G09-T03.pdf` / `CON-05`) remains unverified; full OpenAPI 3.1 JSON Schema validation pending Stage 4. |
| **Stage 3** | Project Management & GitHub Governance | `G6` | **IN PROGRESS** (`PR #16` `40ccb85` + `docs/p2-10-backlog-and-github-rollout`) | `Tested By` governance, `validate_pm_dag.py`, `product-backlog.yml`, `feature-task.yml`, historical evidence registry, and full 60-Issue rollout package (`4` Milestones, `16` PBs, `44` Sub-issues). **Awaits:** manual GitHub rollout by `rhmti01` & reciprocal human verification by `sanichi`. |
| **Stage 4** | Engineering Infrastructure & CI/CD | `G7` | **PENDING** | Frontend CI workflow (`frontend-ci.yml`), automated OpenAPI 3.1 schema validation CI, Agent Kit CI, and hygiene cleanup (`tatus --short --branch` removal PR). |
| **Stage 5** | Agent System Completion | `G8` | **PENDING** | `M3` lifecycle hooks & CI static validation (`DEC-AG-05`, `DEC-AG-07`, `DEC-AG-09` remain `PROPOSED`; historical `M2` closeout limitations preserved). |
| **Stage 6** | Data Model (`MCR-001`) & Final Readiness | `G9`, `G10` | **PENDING** | Controlled **`MCR-001` identity infrastructure implementation** (`accounts.User`, `CustomUserManager`, `EmailOrPhoneBackend`, `CustomUserAdmin`, existing-data remediation & migration preflight, forward-only migration `0003`, PostgreSQL constraint & regression verification) + final `G1–G10 GO/NO-GO` audit. |

---

## 2. Implementation Authorization Gate

- **Mandatory Rule:** Product implementation of `PB01`–`PB04` (Sprint 1) may begin **ONLY** after the post-Stage-6 **`G1–G10 GO/NO-GO`** audit returns explicit **`GO`** authorization from the Project Lead (`rhmti01`).
- Stage 3 (`G6`) prepares governance, templates, and GitHub Issue drafts; it is **not** authorization to begin Sprint 1 feature coding.
