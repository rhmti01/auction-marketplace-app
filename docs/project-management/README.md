# Project Management & Sprint Execution Index

**Repository:** `auction-marketplace-app`
**Authoritative Architecture:** [ADR-001](../adr/ADR-001-monorepo-react-django-architecture.md)
**Planning Baseline Commit:** `4a5d399` (`main` — Stage 1 Decision Lock merged; Stage 2 OpenAPI 3.1 & PM remediation)
**Schedule Structure:** 4 Fixed Sprints × 2 Weeks (8 Weeks Total) | **16 Product Backlog Items (`PB01`–`PB16`)** | **44 Engineering Tasks** | **130 Provisional Story Points**
**Contract-First Readiness Verdict:** **Sprint 1 (`PB01`–`PB04`): `READY / CONTRACT LOCKED`** (`DEC-01..04, 14, 15, 21, 22, 28, 31..33, 36, 37, DEC-PWD-01, MCR-001` `APPROVED`, `OQ-TEAM-01A/B/C` `CLOSED`, and `OP-ACC-01..07` locked in [openapi.yaml](../contracts/openapi.yaml)) | **Sprint 2–4 (`PB05`–`PB16`): `BLOCKED` on remaining `OPEN` domain decisions**.

---

## 1. Document Directory

| Document | Purpose |
|---|---|
| [README.md](README.md) | Index, execution protocol, PB ↔ Sprint ↔ Task model, baseline reality, and operational status SSoT rule |
| [api-contract-register.md](api-contract-register.md) | **Canonical HTTP Readiness & Contract Register:** Approved OpenAPI 3.1 contract architecture ([docs/contracts/openapi.yaml](../contracts/openapi.yaml)), 16-PB API matrix, full `OP-*` specs, and Frontend page contracts |
| [sprint-01-decision-brief.md](sprint-01-decision-brief.md) | **Sprint 1 Project Lead Approval Brief:** Executive decision options, evidence, impact, and edit plan for the 12 Sprint 1 `OPEN` `DEC-*` gates |
| [github-workflow-governance.md](github-workflow-governance.md) | **GitHub Execution Governance:** Definition of Ready (DoR), Definition of Done (DoD), 16-Parent/44-Child Issues architecture, template audit, and PR/`protect-main` policy |
| [backlog-traceability.md](backlog-traceability.md) | Complete IEEE 830 (`FR-01`–`FR-21`, `NFR-01`–`NFR-12`) → `PB01`–`PB16` → `OP-*` → `Page-ID` → Tasks → `AC-01`–`AC-25` matrix, plus gaps |
| [team-responsibility.md](team-responsibility.md) | Single-DRI ownership & two-person reciprocal testing matrix (`rhmti01` <-> `sanichi`), Scrum Master boundaries, and governance rules |
| [dependency-map.md](dependency-map.md) | Cross-sprint DAG, critical path, contract-first decoupling sequence, Sprint 1–4 capacity overload & risk assessment |
| [open-questions.md](open-questions.md) | Consolidated `OPEN` `DEC-*`, `AUD-06`, `CON-05`, ownership/PM blockers, and new architectural proposals (`DEC-36`, `DEC-37`) |
| [sprints/sprint-01.md](sprints/sprint-01.md) | **Sprint 1:** Identity and Account Management (`PB01`–`PB04`) |
| [sprints/sprint-02.md](sprints/sprint-02.md) | **Sprint 2:** Product Catalog and Product Management (`PB05`–`PB09`) |
| [sprints/sprint-03.md](sprints/sprint-03.md) | **Sprint 3:** Direct Transactions and Auction Participation (`PB10`–`PB13`) |
| [sprints/sprint-04.md](sprints/sprint-04.md) | **Sprint 4:** Auction Settlement, Order History, and Administration (`PB14`–`PB16`) |
| [task-register.csv](task-register.csv) | UTF-8 pre-import master task seed matching all 44 Markdown tasks 1:1 with single-DRI ownership |

---

## 2. Repository Baseline vs. Target Reality (`4a5d399` / Stage 2)

- **Implemented & Verified in `backend/`:**
  - Domain models (`accounts.User`, `catalog.Category`, `catalog.Product`, `auctions.Auction`, `auctions.Bid`, `orders.Order`, `core.TimeStampedModel`), 34 applied migrations (16 domain app migrations across `backend/apps/` + 18 Django built-ins), PostgreSQL-only engine (`django.db.backends.postgresql`, `TIME_ZONE = 'Asia/Tehran'`, `USE_TZ = True`), `CheckConstraint`s, and `Model.clean()` guards.
  - 47 passing baseline automated tests (`accounts`: 5, `catalog`: 7, `auctions`: 7, `orders`: 10, `core`: 18).
  - Baseline Django Admin registrations (`CustomUserAdmin`, `CategoryAdmin`, `ProductAdmin`, `AuctionAdmin`, `BidAdmin` read-only, `OrderAdmin` read-only) using internal `DjangoTemplates`.
  - GitHub governance & CI (`.github/workflows/backend-ci.yml`, `.github/ISSUE_TEMPLATE/*.yml`, `.github/pull_request_template.md`, live external `protect-main` ruleset `28402872`, no `.github/CODEOWNERS`).
  - Agent System architecture docs committed through PR #8 (`5d1003f`); uncommitted M2.02 files (`AGENTS.md`, `.agents/`) remain untouched and now **PASS** real `PyYAML 6.0.4` (`yaml.safe_load()`, duplicate-key, type, and path/SSoT) validation (live host tool introspection `init.tools` remains `NOT VERIFIED` and deferred to M2.06 Runtime Adapter gate).
- **Not Yet Implemented:**
  - `frontend/` workspace does not exist (`Test-Path frontend` = `False`).
  - Zero user-facing Backend `views.py` (`placeholders` only), `forms.py`, `services.py`, app `urls.py` (`backend/config/urls.py` exposes `/admin/` only), JSON envelopes, auth/CSRF JSON error boundaries, periodic finalization command/scheduler, or `SEED-01..15` command.
  - Canonical OpenAPI 3.1 contract populated at [docs/contracts/openapi.yaml](../contracts/openapi.yaml) (`DEC-36` **`APPROVED`**, `OP-ACC-01`..`OP-ACC-07` locked); Sprint 2–4 decisions, `AUD-06`, and `CON-05` remain `OPEN`.
  - Frontend CI, Contract CI, PostgreSQL concurrency tests (`DB-G08`), and Playwright E2E tests.

---

## 3. Product Backlog ↔ Sprint ↔ Task Model & Single Status SSoT

1. **Fixed Sprint Allocation (Unchanged from Approved Plan):**
   - **Sprint 1 (Weeks 1–2) — Identity and Account Management:** `PB01`, `PB02`, `PB03`, `PB04` (12 tasks, 30 pts provisional).
   - **Sprint 2 (Weeks 3–4) — Product Catalog and Product Management:** `PB05`, `PB06`, `PB07`, `PB08`, `PB09` (11 tasks, 31 pts provisional).
   - **Sprint 3 (Weeks 5–6) — Direct Transactions and Auction Participation:** `PB10`, `PB11`, `PB12`, `PB13` (12 tasks, 39 pts provisional).
   - **Sprint 4 (Weeks 7–8) — Auction Settlement, Order History, and Administration:** `PB14`, `PB15`, `PB16` (9 tasks, 30 pts provisional).
2. **Single-DRI & Reciprocal Testing Rule:** Every task carries **exactly one Directly Responsible Assignee** (`Abolfazl Rahmati` [`rhmti01`: `26` tasks / `78` pts] or `Sana Salimi` [`sanichi`: `18` Backend tasks / `52` pts]), with `IMPLEMENTER != INDEPENDENT TESTER` and zero `TBD` assignments ([team-responsibility.md](team-responsibility.md)).
3. **No Competing Status Sources Rule:** `task-register.csv` and `sprints/sprint-01..04.md` record pre-import baseline statuses (`Ready` vs `Blocked (...)`) strictly for review and GitHub import. **Once the 16 Parent PB Issues, 44 Child Task Issues, and 4 Sprint Milestones are created on GitHub, GitHub Issues / GitHub Projects becomes the sole operational status source of truth.**
4. **Provisional Estimates:** Fibonacci scale `{1, 2, 3, 5, 8}` is **strictly provisional** (zero historical sprint velocity exists).
5. **Cross-Sprint `PB06` / `PB11` Coupling (`OQ-PM-01`):** Sprint 2 `PB06` delivers end-to-end `DIRECT` product flows with an explicit auction hook; Sprint 3 `PB11` activates atomic `Product+Auction` (`C1`) persistence and live `AUC-P01` widgets so zero orphan `Product(AUCTION)` records exist in PostgreSQL (`BR-22`).

---

## 4. Team Execution & Governance Summary

- Follow **Definition of Ready** before starting any implementation issue and **Definition of Done** before PR merge ([github-workflow-governance.md](github-workflow-governance.md)).
- Work strictly on single feature branches off `main` targeting `main` via PR (`protect-main`: 1 approving review + `PostgreSQL Backend Checks`). Never create stacked phase branches or commit directly to `main` or mirror tasks in Linear.
- Keep `AGENTS.md`, `.agents/`, 34 migrations, 47 baseline tests, `ADR-001` forbidden-dependency bans (no DRF, SQLite, Next.js, Redux, Zustand, TanStack Query), and Phase 2 scope exclusions (no online payments, banking/refunds, shipping, warehouses, disputes, official ID checks, email/SMS verify `CON-02`, or native mobile apps) intact.
