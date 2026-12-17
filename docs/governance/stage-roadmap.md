# Seven-Stage Governance Roadmap & Ten-Gate Alignment

- **Authority:** Owner-approved (`rhmti01`) governance roadmap for pre-implementation readiness; subordinate to [source-of-truth.md](source-of-truth.md) and [04-open-decisions.md](../phase2/04-open-decisions.md).
- **Non-Competition Rule:** This document tracks the **governance readiness stages (G1–G10)** and does not replace [15-implementation-roadmap.md](../phase2/15-implementation-roadmap.md) (Phase 2 vertical app delivery) or [task-register.csv](../project-management/task-register.csv).

---

## 1. Seven-Stage Readiness Roadmap

| Stage | Name | Gate(s) | Current Status (verified against GitHub on `2026-12-17`) | Key Evidence & Outstanding Obligations |
|---|---|---|---|---|
| **Stage 0** | Baseline Audit | `G1` | **COMPLETED** | Verified historical `main` baseline (`71f4d3f` / `P2-02`), PostgreSQL 17, `34` historical baseline migrations (`16` domain + `18` built-in), `29` constraints, `47` baseline tests, `gentle-orchid` & `phase-2-demo` isolation. *(Post-Sprint 1 codebase contains `36` migrations and `84` backend tests; see Stage 6.)* |
| **Stage 1** | Decision & Architecture Lock | `G2` | **COMPLETED** (`PR #14`, `4a5d399`) | Locked Sprint 1 `DEC-*`, `DEC-PWD-01`, `MCR-001` Strategy A, `OQ-TEAM-01A/B/C`, and [source-of-truth.md](source-of-truth.md). |
| **Stage 2** | Documentation Baseline & OpenAPI 3.1 | `G3`, `G4`, `G5` | **COMPLETED WITH NON-BLOCKING FINDINGS** (`PR #15`, `6b72dc2`) | Synchronized root/Phase 2/PM/Agent docs, [MCR-001-user-identity.md](../phase2/change-requests/MCR-001-user-identity.md), and [openapi.yaml](../contracts/openapi.yaml). `G5` academic PDF (`G09-T03.pdf` / `CON-05`) is **outside Stage 3**. |
| **Stage 3** | Project Management & GitHub Governance | `G6` | **COMPLETED** (`PR #16`, `PR #17`, `PR #34`; independently reviewed by `sanichii`) | PM DAG validator passes (`52` tasks / `141` pts); four Sprint Milestones exist; Sprint 1 Milestone #1 contains `24/24` closed issues (`4` Parent PBs #35–38 + `20` Child Tasks #39–58) and was **closed on `2026-12-17`**; independent approval and required `PostgreSQL Backend Checks` passed on PR #34. G6 is complete; this does not pass deferred G7/G8 or assert G9/G10. |
| **Stage 4** | Engineering Infrastructure & CI/CD | `G7` | **DEFERRED TO LATER SPRINT** *(Fast-Track Policy)* | Frontend CI workflow (`frontend-ci.yml`), automated OpenAPI 3.1 schema validation CI, Agent Kit CI, and hygiene cleanup (`tatus --short --branch`) are **deferred** and must **not** be marked completed. Local validation, independent review, and `protect-main` remain mandatory. |
| **Stage 5** | Agent System Completion | `G8` | **DEFERRED TO LATER SPRINT** *(Fast-Track Policy)* | `M3` lifecycle hooks & CI static validation (`DEC-AG-05`, `DEC-AG-07`, `DEC-AG-09` `PROPOSED`) are **deferred** and must **not** be marked completed. |
| **Stage 6** | Data Model (`MCR-001`) & Final Readiness | `G9`, `G10` | **MCR-001 FOUNDATION & SPRINT 1 VERIFIED ON TEST DB; FINAL READINESS NOT ASSERTED** | Delivered in `PR #60` (`accounts/0003_alter_user_managers.py`), `PR #62` (`accounts/0004_user_check_user_phone_number_format_and_more.py`), `PR #63`, and `PR #66` (`36` codebase migrations, `31` domain constraints). On `2026-12-17`, `django-verify` passed (`84` tests on `test_auction_marketplace_db`) and local Playwright `GATE-ACC` (`PR #78`) passed (`2/2` E2E specs on isolated `test_auction_marketplace_db` via local `chrome` channel; CI bundled Chromium remains deferred to `G7`). Local dev DB `auction_marketplace_db` still has `accounts.0003`/`0004` unapplied (`[ ]`), `DB-G08` concurrency tests wait for Sprints 3–4, and `CON-05` remains `OPEN`. |

---

## 2. Implementation Authorization Policy (Controlled Fast-Track)

1. **`G6` — Project Management Governance Closure:** Completion of Stage 3 documentation alignment, GitHub Sprint 1 registration (`4` Parent PBs + `20` Sub-issues), and independent verification (`Stage 3.8`). **`G6` closure alone does not imply `G7`/`G8`/`G9`/`G10` have passed.**
2. **Limited Sprint 1 Authorization:** By Project Lead (`rhmti01`) fast-track decision, Sprint 1 execution is authorized to start immediately after **Stage 3.8 / `G6`** without claiming that `G7`, `G8`, `G9`, or `G10` have passed.
3. **Technical Readiness (Per-Task Gate):** Every Sprint 1 task must still satisfy its own upstream dependencies, security requirements, and acceptance criteria:
   - Mandatory initial Backend foundation tasks: `S1-PB01-MODEL-01`, `S1-PB01-DB-01`, `S1-PB01-ADM-01`, and `S1-PB02-BE-01`.
   - Dependent production APIs (`S1-PB01-BE-01`, `S1-PB02-BE-02`, `S1-PB02-BE-03`, `S1-PB03-BE-01`, `S1-PB04-BE-01`, `S1-PB04-BE-02`) must **not** start until their required identity, database, CSRF, and API-contract prerequisites are satisfied.
   - Frontend development (`S1-PB02-FE-01`, `S1-PB01-FE-01`, `S1-PB02-FE-02`, `S1-PB03-FE-01`, `S1-PB04-FE-01`, `S1-PB04-FE-02`) may proceed in parallel using the approved `openapi.yaml` contract and isolated mocks; live integration (`S1-PB04-INT-02`) must wait for the corresponding Backend endpoints.
