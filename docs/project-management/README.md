# Project Management & Sprint Execution Index

**Repository:** `auction-marketplace-app`
**Authoritative Architecture:** [ADR-001](../adr/ADR-001-monorepo-react-django-architecture.md)
**Planning Baseline Commit:** `56ed63c` / `71f867b` (`main` — Stage 3 PM/GitHub Governance closed; Sprint 1 `PR #59–#78` merged)
**Schedule Structure:** 4 Fixed Sprints × 2 Weeks (8 Weeks Total) | **16 Product Backlog Items (`PB01`–`PB16`)** | **52 Engineering Tasks** | **141 Full Scope Provisional Story Points** *(pre-Stage 3 initial draft had `44` tasks / `130` pts with `12` tasks / `30` pts in Sprint 1; Stage 3 `PR #16`–`#17` decomposed Sprint 1 into `20` target-based tasks / `41` Full Scope pts covering `4` Existing + `2` Stage 4 Deferred + `7` Stage 6 `MCR-001` + `28` Product Delivery pts, validated by `validate_pm_dag.py`)*
**Contract-First Readiness Verdict:** **Sprint 1 (`PB01`–`PB04`): `READY / CONTRACT LOCKED`** (`DEC-01..04, 14, 15, 21, 22, 28, 31..33, 36, 37, DEC-PWD-01, MCR-001` `APPROVED`, `OQ-TEAM-01A/B/C` `CLOSED`, and `OP-ACC-01..07` locked in [openapi.yaml](../contracts/openapi.yaml)) | **Sprint 2–4 (`PB05`–`PB16`): `BLOCKED` on remaining `OPEN` domain decisions**.

---

## 1. Document Directory

| Document | Purpose |
|---|---|
| [README.md](README.md) | Index, execution protocol, PB ↔ Sprint ↔ Task model, baseline reality, and operational status SSoT rule |
| [api-contract-register.md](api-contract-register.md) | **Canonical HTTP Readiness & Contract Register:** Approved OpenAPI 3.1 contract architecture ([docs/contracts/openapi.yaml](../contracts/openapi.yaml)), 16-PB API matrix, full `OP-*` specs, and Frontend page contracts |
| [sprint-01-decision-brief.md](sprint-01-decision-brief.md) | **Sprint 1 Project Lead Approval Brief:** Executive decision options, evidence, impact, and edit plan for the 12 Sprint 1 `OPEN` `DEC-*` gates |
| [github-workflow-governance.md](github-workflow-governance.md) | **GitHub Execution Governance:** Definition of Ready (DoR), Definition of Done (DoD), 16-Parent/52-Child Issues architecture (originally 44 before Stage 3 Sprint 1 decomposition), template audit, and PR/`protect-main` policy |
| [backlog-traceability.md](backlog-traceability.md) | Complete IEEE 830 (`FR-01`–`FR-21`, `NFR-01`–`NFR-12`) → `PB01`–`PB16` → `OP-*` → `Page-ID` → Tasks → `AC-01`–`AC-25` matrix, plus gaps |
| [team-responsibility.md](team-responsibility.md) | Single-DRI ownership & two-person reciprocal testing matrix (`rhmti01` <-> `sanichi`), Scrum Master boundaries, and governance rules |
| [dependency-map.md](dependency-map.md) | Cross-sprint DAG, critical path, contract-first decoupling sequence, Sprint 1–4 capacity overload & risk assessment |
| [open-questions.md](open-questions.md) | Consolidated `OPEN` `DEC-*`, `AUD-06`, `CON-05`, ownership/PM blockers, and new architectural proposals (`DEC-36`, `DEC-37`) |
| [sprints/sprint-01.md](sprints/sprint-01.md) | **Sprint 1:** Identity and Account Management (`PB01`–`PB04`) |
| [sprints/sprint-02.md](sprints/sprint-02.md) | **Sprint 2:** Product Catalog and Product Management (`PB05`–`PB09`) |
| [sprints/sprint-03.md](sprints/sprint-03.md) | **Sprint 3:** Direct Transactions and Auction Participation (`PB10`–`PB13`) |
| [sprints/sprint-04.md](sprints/sprint-04.md) | **Sprint 4:** Auction Settlement, Order History, and Administration (`PB14`–`PB16`) |
| [task-register.csv](task-register.csv) | UTF-8 pre-import master task seed matching all 52 Markdown tasks 1:1 (`20` Sprint 1 + `11` Sprint 2 + `12` Sprint 3 + `9` Sprint 4) with single-DRI ownership |

---

## 2. Repository Baseline vs. Target Reality (`71f867b` / Post-Sprint 1)

- **Implemented & Verified in `backend/`:**
  - Domain models (`accounts.User`, `catalog.Category`, `catalog.Product`, `auctions.Auction`, `auctions.Bid`, `orders.Order`, `core.TimeStampedModel`) and `MCR-001` Strategy A identity (`USERNAME_FIELD = "email"`, `CustomUserManager`, `EmailOrPhoneBackend`), **`34` historical Phase 1 migrations** (`16` domain + `18` Django built-in) plus `MCR-001` forward migrations `accounts/0003_alter_user_managers.py` (`PR #60`) and `accounts/0004_user_check_user_phone_number_format_and_more.py` (`PR #62`) = **`36` total migrations in codebase** (`18` domain + `18` built-in) and **`31` domain PostgreSQL constraints** (`29` Phase 1 + `2` `accounts_user` constraints); local dev DB `auction_marketplace_db` still has `accounts.0003`/`0004` unapplied (`[ ]`) while `test_auction_marketplace_db` applies all `36`.
  - `47` historical Phase 1 baseline tests (`accounts`: 5, `catalog`: 7, `auctions`: 7, `orders`: 10, `core`: 18) plus Sprint 1 `MCR-001` / `OP-ACC-01..07` unit and independent CSRF/API integration tests (`PR #77`) = **`84` passing backend tests** on PostgreSQL `test_auction_marketplace_db`.
  - Baseline Django Admin registrations (`CustomUserAdmin`, `CategoryAdmin`, `ProductAdmin`, `AuctionAdmin`, `BidAdmin` read-only, `OrderAdmin` read-only) using internal `DjangoTemplates`.
  - GitHub governance & CI (`.github/workflows/backend-ci.yml`, `.github/ISSUE_TEMPLATE/*.yml`, `.github/pull_request_template.md`, live external `protect-main` ruleset `28402872`, no `.github/CODEOWNERS`).
  - Agent System operational kit (`AGENTS.md`, `.agents/` runtime kit) merged via `PR #11` / `PR #13`; `M3` lifecycle hooks & CI static validation (`DEC-AG-05`, `DEC-AG-07`, `DEC-AG-09` `PROPOSED`) remain deferred to Stage 5 (`G8`).
- **Not Yet Implemented:**
  - `frontend/` React/Vite/TS workspace (`PR #10`) and Sprint 1 auth UI (`AppShell`, Vite `/api/v1` proxy, `AuthProvider`/route guards, `/register`, `/login`, `/profile`, `PasswordChangeForm`, logout action, `35` Vitest tests, and live `GATE-ACC` Playwright E2E suite in `PR #78` — `2/2` E2E specs verified locally on isolated `test_auction_marketplace_db` via local `chrome` channel) are merged; Sprint 2–4 UI pages remain unimplemented.
  - Sprint 2–4 Backend `views.py`, `forms.py`, `services.py`, and app `urls.py` for `catalog`, `orders`, and `auctions`, periodic finalization command/scheduler, and `SEED-01..15` command remain unimplemented (Sprint 1 `accounts` APIs `OP-ACC-01..07` and `apps/core` JSON auth/CSRF boundaries are implemented and merged).
  - Canonical OpenAPI 3.1 contract populated at [docs/contracts/openapi.yaml](../contracts/openapi.yaml) (`DEC-36` **`APPROVED`**, `OP-ACC-01`..`OP-ACC-07` locked); Sprint 2–4 decisions, `AUD-06`, and `CON-05` remain `OPEN`.
  - Frontend CI (`frontend-ci.yml`), OpenAPI 3.1 CI, Agent Kit CI (`G7` — deferred), and PostgreSQL concurrency tests (`DB-G08` — Sprints 3–4).

---

## 3. Product Backlog ↔ Sprint ↔ Task Model & Single Status SSoT

1. **Fixed Sprint Allocation (Unchanged from Approved Plan):**
   - **Sprint 1 (Weeks 1–2) — Identity and Account Management:** `PB01`, `PB02`, `PB03`, `PB04` (`20` tasks, `41` Full Scope pts provisional: `4` Existing + `2` Stage 4 Deferred + `7` Stage 6 `MCR-001` Foundation + `28` Remaining Product Delivery; pre-Stage 3 initial draft had `12` tasks / `30` pts).
   - **Sprint 2 (Weeks 3–4) — Product Catalog and Product Management:** `PB05`, `PB06`, `PB07`, `PB08`, `PB09` (11 tasks, 31 pts provisional).
   - **Sprint 3 (Weeks 5–6) — Direct Transactions and Auction Participation:** `PB10`, `PB11`, `PB12`, `PB13` (12 tasks, 39 pts provisional).
   - **Sprint 4 (Weeks 7–8) — Auction Settlement, Order History, and Administration:** `PB14`, `PB15`, `PB16` (9 tasks, 30 pts provisional).
2. **Single-DRI & Reciprocal Testing Rule:** Every task carries **exactly one Directly Responsible Assignee** (`Abolfazl Rahmati` [`rhmti01`: `28` tasks / `80` Full Scope pts] or `Sana Salimi` [`sanichi`: `24` Backend tasks / `61` Full Scope pts]), with `IMPLEMENTER != INDEPENDENT TESTER` and zero `TBD` assignments ([team-responsibility.md](team-responsibility.md)).
3. **No Competing Status Sources Rule:** `task-register.csv` and `sprints/sprint-01..04.md` record pre-import baseline statuses (`Ready` vs `Blocked (...)`) strictly for review and GitHub import (`52` tasks / `141` pts total). **Once GitHub Issues & Sprint Milestones are created on GitHub (`4` Sprint Milestones, `4` Parent PBs `#35–#38` + `20` Sprint 1 Sub-issues `#39–#58` closed in Milestone #1; Sprint 2–4 Issues created at each Sprint start), GitHub Issues / GitHub Projects becomes the sole operational status source of truth.**
4. **Provisional Estimates:** Fibonacci scale `{1, 2, 3, 5, 8}` is **strictly provisional** (zero historical sprint velocity exists).
5. **Cross-Sprint `PB06` / `PB11` Coupling (`OQ-PM-01`):** Sprint 2 `PB06` delivers end-to-end `DIRECT` product flows with an explicit auction hook; Sprint 3 `PB11` activates atomic `Product+Auction` (`C1`) persistence and live `AUC-P01` widgets so zero orphan `Product(AUCTION)` records exist in PostgreSQL (`BR-22`).

---

## 4. Team Execution & Governance Summary

- Follow **Definition of Ready** before starting any implementation issue and **Definition of Done** before PR merge ([github-workflow-governance.md](github-workflow-governance.md)).
- Work strictly on single feature branches off `main` targeting `main` via PR (`protect-main`: 1 approving review + `PostgreSQL Backend Checks`). Never create stacked phase branches or commit directly to `main` or mirror tasks in Linear.
- Keep `AGENTS.md`, `.agents/`, the `34` historical Phase 1 baseline migrations (`36` total post-`MCR-001` with `accounts/0003` and `0004`), the `47` baseline tests (`84` total backend tests post-Sprint 1), `ADR-001` forbidden-dependency bans (no DRF, SQLite, Next.js, Redux, Zustand, TanStack Query), and Phase 2 scope exclusions (no online payments, banking/refunds, shipping, warehouses, disputes, official ID checks, email/SMS verify `CON-02`, or native mobile apps) intact.
