# Sprint 4 — Auction Settlement, Order History, and Administration

**Duration:** 2 Weeks (Weeks 7–8 of 8)
**Sprint Goal:** Auction Settlement, Order History, and Administration — deliver atomic/idempotent server-side Auction Finalization & Scheduler (`PB14`), role-scoped Order History & Outcomes (`PB15`), hardened Admin permissions + `SEED-01..15` data + `GATE-PHASE2` Playwright E2E (`PB16`).
**Approved PB Scope (Immutable):** `PB14`, `PB15`, `PB16`
**Total Workload:** 9 Tasks | **30 Provisional Story Points** *(`15` pts Backend on `Sana Salimi` [`sanichi`] + `15` pts Integration/FE/Testing on `Abolfazl Rahmati` [`rhmti01`])*
**Pre-Sprint Contract Readiness:** **`BLOCKED`** — Requires `S4-PB14-INT-01` (`DEC-12, 17..19, 26, 29, 30`, `AUD-06`) + Sprint 3 completion (`S3-PB10-BE-01`, `S3-PB12-BE-01`).

---

## 1. Included Product Backlog Items

| PB ID | Title & Approved Scope | IEEE 830 / Spec Links | Contract Ops (`api-contract-register.md`) | Baseline Implementation State |
|---|---|---|---|---|
| **PB14** | **Automatic Auction Finalization** — Auto-finalize expired auctions; create `Order(AUCTION)` for highest valid bid or finish with no winner; prevent duplicates & races. | `FR-17`–`FR-20`, `ORD-07`, `AUC-08`–`AUC-10`, `C4`, `BR-32`–`BR-39`, `AC-20`–`AC-22` | **`NO-HTTP-API`** *(Server-only `C4` + `ORD-07` + Scheduler `AUC-10`)* | `Auction.finalized_at`, `Order.winning_bid` `OneToOne`, `check_order_type_and_winning_bid` exist; zero service/command/scheduler (`DEC-18`). |
| **PB15** | **Order History and Results** — Allow buyers & sellers to view relevant orders and auction outcomes. | `FR-21`, `ORD-03`–`ORD-06`, `AUC-11`, `ORD-P02`–`ORD-P04`, `AUC-P05`, `BR-05`, `BR-14`, `BR-20`, `AC-23`, `AC-25` | `OP-ORD-02`, `OP-ORD-03`, `OP-ORD-04`, `OP-AUC-05` | `orders.Order` model + 10 tests exist; zero read APIs or React order/outcome pages. |
| **PB16** | **Comprehensive Admin Management** — Admins manage users, products, categories, auctions, bids, and orders according to permissions. | `PB16` (G09-T03 + instructor spec), `SEED-01`–`SEED-15`, `BR-06`, `AC-24`, `GATE-PHASE2` | **`NO-HTTP-API`** *(Django Admin `/admin/` `/DjangoTemplates`)* | **All 6 ModelAdmins exist** (`CustomUserAdmin`, `CategoryAdmin`, `ProductAdmin`, `AuctionAdmin`, `BidAdmin`, `OrderAdmin`); missing permission guardrails (`DEC-17/19`), `SEED-01..15`, and `AC-24` / E2E checks. |

---

## 2. Task Summary by Single-DRI Owner & Workstream

### Abolfazl Rahmati *(Confirmed Frontend, Contract & E2E DRI — 10 Provisional Pts)*
- **Integration (1 task, 2 pts — Mandatory Peer Co-Review: `Sana Salimi`):** `S4-PB14-INT-01`
- **Frontend (1 task, 5 pts):** `S4-PB15-FE-01`
- **Testing — Playwright Browser E2E (`GATE-PHASE2`) (1 task, 3 pts — Independent Tester & PR Reviewer: `Sana Salimi` [`sanichi`]):** `S4-PB16-TEST-01`
- **Testing — Independent PG Finalize Concurrency (1 task, 5 pts — PR Reviewer: `Sana Salimi` [`sanichi`]):** `S4-PB14-TEST-01`

### Sana Salimi (`sanichi`) *(Confirmed Backend DRI — 15 Provisional Pts; Independent Tester & PR Reviewer: `rhmti01`)*
- **Backend (5 tasks, 15 pts):** `S4-PB14-BE-01`, `S4-PB14-BE-02`, `S4-PB15-BE-01`, `S4-PB16-BE-01`, `S4-PB16-BE-02`

*(Zero React Admin UI or manual React Finalize trigger tasks are created per `ADR-001` & `10-cross-app-contracts.md` `C4`.)*

---

## 3. Detailed Task Specifications

### Group A — Abolfazl Rahmati *(Contract Integration, Frontend & Browser E2E DRI)*

#### `S4-PB14-INT-01` — Finalize Finalization Scheduler, Winner Privacy & Order Read Contracts
- **Unique Task ID:** `S4-PB14-INT-01`
- **Task Title:** Finalize Finalization Scheduler, Winner Privacy & Order Read Contracts
- **Parent Product Backlog ID:** `PB14`
- **Assigned Sprint:** Sprint 4
- **Workstream:** Integration
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi` *(Mandatory Co-Signoff per `contract-change.yml`)*
- **Contract / Operation Refs:** `OP-ORD-02`–`OP-ORD-04`, `OP-AUC-05` + `NO-HTTP-API` Confirmation for `C4`/`ORD-07`
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `2` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S3-PB10-INT-01`, `S3-PB11-INT-01`
- **Technical Description:** Close Sprint 4 Settlement, Order, and Admin `OPEN` decisions (`DEC-12, 17, 18, 19, 26, 29, 30`, `AUD-06`), and publish OpenAPI 3.1 read contracts (`OP-ORD-02..04`, `OP-AUC-05`) while explicitly prohibiting public finalize triggers (`C4`).
- **Exact Scope of Work:**
  - Close `DEC-12` (winner anonymity in `AUC-P05`), `DEC-17` (Admin intervention bounds), `DEC-18` (`manage.py` scheduler runner + cadence), `DEC-19` (user deactivation vs delete), `DEC-26` (buyer/seller attributes in `Order` DTOs), `DEC-29` (isolated anomalous fixture), `DEC-30` & `AUD-06` (legacy inconsistency logging).
  - Lock OpenAPI 3.1 `OP-ORD-02`–`OP-ORD-04` and `OP-AUC-05` schemas + React mock fixtures.
  - **Exclusions:** Zero payment/delivery status enums, zero public HTTP finalize route (`C4`).
- **Expected Deliverable:** Closed decision registry (`04-open-decisions.md`) + OpenAPI 3.1 `OP-ORD-02..04` & `OP-AUC-05` specs & mocks.
- **Test Plan & Acceptance Criteria:**
  1. All Sprint 4 `DEC-*` + `AUD-06` gates closed explicitly; OpenAPI verifies zero finalize write endpoints exist (`C4`).
  2. Enables parallel `S4-PB14-BE-01` and `S4-PB15-FE-01` execution.
- **Definition of Ready Gate:** Blocked on `S3-PB10-INT-01` & `S3-PB11-INT-01`.
- **Definition of Done:** Dual peer review approved (`Abolfazl Rahmati` + `Sana Salimi`), merged to `main`.

#### `S4-PB15-FE-01` — Build Order History (ORD-P02,P03), Order Detail (ORD-P04) & Auction Outcome (AUC-P05)
- **Unique Task ID:** `S4-PB15-FE-01`
- **Task Title:** Build Order History (ORD-P02,P03), Order Detail (ORD-P04) & Auction Outcome (AUC-P05)
- **Parent Product Backlog ID:** `PB15`
- **Assigned Sprint:** Sprint 4
- **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi`
- **Contract / Operation Refs:** `OP-ORD-02`, `OP-ORD-03`, `OP-ORD-04`, `OP-AUC-05` (`ORD-P02..04`, `AUC-P05`)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `5` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S3-PB10-FE-01`, `S3-PB13-FE-01`, `S4-PB14-INT-01`
- **Technical Description:** Build buyer/seller Order views (`ORD-P02`, `ORD-P03`, `ORD-P04`) and read-only Auction Outcome panel (`AUC-P05`), enforcing non-payment `"REGISTERED"` notice (`BR-20`), no-winner vs sold distinction (`BR-14`), and unauthorized detail denial UI (`AC-23`).
- **Exact Scope of Work:**
  - Protected `ORD-P02` My Purchases (`OP-ORD-02`), `ORD-P03` My Sales (`OP-ORD-03`, permitted buyer info `DEC-26`, pagination `DEC-27`), and `ORD-P04` Order Detail (`OP-ORD-04`, showing `winning_bid` on `AUCTION` orders `AC-25`, explicit non-payment notice `BR-20`, safe `PERMISSION_DENIED`/`RESOURCE_NOT_FOUND` screen `AC-23`).
  - `AUC-P05` panel inside `CAT-P02`/`AUC-P04` (`OP-AUC-05`: `ENDED_PENDING`, `FINISHED_WITH_WINNER` w/ winner rules `DEC-12` + `ORD-P04` link for buyer/seller, `FINISHED_NO_WINNER` never claiming `"Sold"` `BR-14`).
  - **Exclusions:** Zero payment/shipping/refund/dispute widgets; zero manual "Finalize" trigger button.
- **Expected Deliverable:** `ORD-P02`, `ORD-P03`, `ORD-P04`, `AUC-P05` components and Vitest + RTL tests.
- **Test Plan & Acceptance Criteria:**
  1. Purchases vs Sales remain segregated; unauthorized `ORD-P04` visits expose zero order data (`AC-23`); `AUCTION` order fields match `winning_bid` (`AC-25`).
  2. `FINISHED_NO_WINNER` renders cleanly without claiming sale (`BR-14`); RTL tests pass across all loading/empty/error/permission states.
- **Definition of Ready Gate:** Blocked on `S4-PB14-INT-01` (`DEC-12,14,16,20,26..28,31,32`), `S3-PB10-FE-01`, and `S3-PB13-FE-01`.
- **Definition of Done:** `tsc`, `vitest`, `vite build` green; responsive layout checked (`NFR-12`); peer reviewed & merged.

#### `S4-PB16-TEST-01` — Execute GATE-PHASE2 Playwright E2E, AC-01..25 & CI Regression Verification
- **Unique Task ID:** `S4-PB16-TEST-01`
- **Task Title:** Execute GATE-PHASE2 Playwright E2E, AC-01..25 & CI Regression Verification
- **Parent Product Backlog ID:** `PB16`
- **Assigned Sprint:** Sprint 4
- **Workstream:** Testing
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi` (`sanichi`) *(Independent Tester & PR Reviewer; PostgreSQL seed execution, Admin `AC-24`, Backend CI verification)*
- **Contract / Operation Refs:** End-to-End validation across all `OP-*` + `/admin/` + `SEED-01..15`
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S1-PB04-INT-02`, `S2-PB09-TEST-01`, `S3-PB10-TEST-01`, `S3-PB12-TEST-01`, `S4-PB14-TEST-01`, `S4-PB15-FE-01`, `S4-PB16-BE-01`, `S4-PB16-BE-02`
- **Technical Description:** Run final cross-role Playwright E2E journeys against PostgreSQL 17 seeded via `SEED-01..15` + finalization scheduler, verify full `AC-01`–`AC-25` matrix, confirm `47` baseline + Phase 2 tests stay green, and record `CON-05` status transparently (`GATE-PHASE2`).
- **Exact Scope of Work:**
  - Playwright E2E across roles: Guest catalog/search (`CAT-P01/02`), Buyer B purchase (`ORD-P01`), Seller A create/edit (`CAT-P03/04`), Buyers B & C incremental bids (`AUC-P02/03`), scheduler run on expired seeded auctions -> winner `ORD-P02/03/04` & no-winner `AUC-P05`, third-party `ORD-P04` denial (`AC-23`), `/admin/` access & permission smoke (`AC-24`).
  - Confirm full CI pass (`PostgreSQL Backend Checks` + FE `tsc`, `vitest`, `vite build`, Playwright), zero DRF/SQLite/out-of-scope features, and document honest `CON-05` academic status (`14` §7).
  - **Exclusions:** Zero Phase 4 NFR load tests (`NFR-01` 50-user load, `CON-02` email verify belong to Phase 4).
- **Expected Deliverable:** Passing Playwright E2E suite + observed `AC-01`–`AC-25` verification report PR (`GATE-PHASE2`).
- **Test Plan & Acceptance Criteria:**
  1. All `AC-01`–`AC-25` scenarios, 47 baseline tests, `DB-G08` concurrency proofs, FE checks, and Playwright E2E pass on PostgreSQL 17 with zero skipped assertions.
  2. Transparently logs `CON-05` Instructor/TA status without false compliance claims.
- **Definition of Ready Gate:** Blocked until all upstream S1–S4 tasks & `SEED-01..15` merge.
- **Definition of Done:** Full CI & E2E outputs verified post-final edit; dual peer review approved (`GATE-PHASE2`).

---

### Group B — Sana Salimi (`sanichi`) *(Backend DRI)* & Independent PG Testing (`rhmti01`)

#### `S4-PB14-BE-01` — Implement Internal ORD-07 Order Factory & Atomic/Idempotent Finalize Service (C4)
- **Unique Task ID:** `S4-PB14-BE-01`
- **Task Title:** Implement Internal ORD-07 Order Factory & Atomic/Idempotent Finalize Service (C4)
- **Parent Product Backlog ID:** `PB14`
- **Assigned Sprint:** Sprint 4
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** **`NO-HTTP-API`** *(Server-only internal `ORD-07` + `C4` service)*
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `5` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S3-PB10-BE-01`, `S3-PB12-BE-01`, `S4-PB14-INT-01`
- **Technical Description:** Build internal `orders` domain factory (`ORD-07` — zero public HTTP routes) and `auctions` atomic, idempotent settlement service (`C4` `finalize_auction`) acquiring the shared `Auction` PostgreSQL row lock (`select_for_update()`, `BR-30`).
- **Exact Scope of Work:**
  - `ORD-07` (`orders/services.py`): server-internal function creating `Order(order_type='AUCTION', product=auction.product, buyer=bid.bidder, amount=bid.amount, winning_bid=bid, status='REGISTERED')` + `full_clean()` (`INT-06/07`).
  - `C4` (`auctions/services.py`): `transaction.atomic()` locking **`Auction` (`select_for_update()`)** (shared with `S3-PB12-BE-01` `place_bid`). Inside lock check `now = timezone.now()`: reject `now < end_at` (`BR-32`); if `finalized_at is not None` return stored state idempotently (`BR-36`, handling anomalies per `DEC-30`/`AUD-06`); pick highest bid (`DEC-23`), call `ORD-07` + `is_available=False` + `finalized_at=now` (`BR-33/35`), or set `is_available=False` + `finalized_at=now` with `0` `Order` (`BR-34`).
  - **Exclusions:** Strictly ZERO HTTP endpoints or Views exposing manual finalization or `ORD-07` (`10` `C4`, `ORD-T11`).
- **Expected Deliverable:** Internal `ORD-07` & `C4` services and comprehensive unit tests.
- **Test Plan & Acceptance Criteria:**
  1. Expired auction with bids emits `1` `Order(AUCTION)` matching `winning_bid`, sets `finalized_at` & closes product (`AC-20`, `AC-25`).
  2. 0-bid expired auction sets `finalized_at` & closes product with `0` `Order` (`AC-21`); retries are idempotent (`AC-22`); zero HTTP URL invokes `ORD-07`/`C4`.
- **Definition of Ready Gate:** Blocked on `S4-PB14-INT-01` (`DEC-23,30`, `AUD-06`), `S3-PB10-BE-01`, and `S3-PB12-BE-01`.
- **Definition of Done:** Backend PostgreSQL CI green; zero schema edits; peer reviewed & merged.

#### `S4-PB14-BE-02` — Implement Periodic Finalization Management Command & Scheduler Runner (AUC-10)
- **Unique Task ID:** `S4-PB14-BE-02`
- **Task Title:** Implement Periodic Finalization Management Command & Scheduler Runner (AUC-10)
- **Parent Product Backlog ID:** `PB14`
- **Assigned Sprint:** Sprint 4
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** **`NO-HTTP-API`** *(Django management command + `DEC-18` server runner)*
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `2` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S4-PB14-BE-01`
- **Technical Description:** Build Django management command + `DEC-18` scheduler runner (`AUC-10`) sweeping expired unfinalized auctions (`end_at <= timezone.now()`, `finalized_at__isnull=True`) independently of web requests (`BR-37`).
- **Exact Scope of Work:**
  - Create `finalize_auctions` management command in `backend/apps/auctions/management/commands/` invoking `C4` per due auction inside isolated `try/except` error logging so 1 bad row never blocks backlog catchup (`BR-37`); document/configure periodic trigger per `DEC-18`.
  - **Exclusions:** Zero page-hit-dependent pseudo-cron hooks in `views.py` (`BR-37`); zero Phase 3 enterprise logging frameworks.
- **Expected Deliverable:** Management command, `DEC-18` scheduler configuration/guide, and command tests.
- **Test Plan & Acceptance Criteria:**
  1. Command sweeps and finalizes all overdue unfinalized auctions while skipping active/settled rows (`AUC-T17`).
  2. Simulated single-auction exception logs cleanly without aborting remaining due auctions.
- **Definition of Ready Gate:** Blocked on `S4-PB14-INT-01` (`DEC-18`) and `S4-PB14-BE-01`.
- **Definition of Done:** Runs cleanly from `backend/manage.py`; PostgreSQL CI tests green; PR merged.

#### `S4-PB14-TEST-01` — Implement PG Finalization Winner/No-Winner, Idempotency & Bid-Race Tests (AC-20..22)
- **Unique Task ID:** `S4-PB14-TEST-01`
- **Task Title:** Implement PG Finalization Winner/No-Winner, Idempotency & Bid-Race Tests (AC-20..22)
- **Parent Product Backlog ID:** `PB14`
- **Assigned Sprint:** Sprint 4
- **Workstream:** Testing
- **Responsible Person:** Abolfazl Rahmati (`rhmti01`) *(Independent Tester for Sana's Backend implementation)*
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** **`NO-HTTP-API`** *(Internal `C4` / `ORD-07` / `C3` Lock Parity — `DB-G08` Proof)*
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `5` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S4-PB14-BE-01`, `S4-PB14-BE-02`
- **Technical Description:** Build PostgreSQL `TransactionTestCase` suite (`DB-G08`) proving settlement correctness (`AC-20`, `AC-21`, `AC-22`), `ORD-07` rollback atomicity, and multi-threaded `place_bid` vs `finalize_auction` boundary races (`BR-39`, `AUC-T13`–`T19`).
- **Exact Scope of Work:**
  - Verify `AC-20`–`AC-22`, early `now < end_at` no-op, forced `ORD-07` failure rolling back `finalized_at`/`is_available`, parallel finalization workers yielding exact `1` `Order`, and concurrent `C3` (`place_bid`) racing `C4` (`finalize_auction`) on PostgreSQL 17 via shared `Auction` lock (`BR-39`).
  - **Exclusions:** Browser UI checks (`S4-PB16-TEST-01`).
- **Expected Deliverable:** PostgreSQL `TransactionTestCase` concurrency & idempotency suite for Settlement.
- **Test Plan & Acceptance Criteria:**
  1. Concurrent finalizations and boundary bid-vs-finalize threads on PostgreSQL 17 produce `<= 1` consistent `Order` deterministically (`AC-20..22`, `BR-39`).
  2. Rollback check proves zero partial `finalized_at` without `Order`.
- **Definition of Ready Gate:** Blocked on Sprint 4 `DEC-*` gates and `S4-PB14-BE-01/02`.
- **Definition of Done:** Runs in `PostgreSQL Backend Checks` CI (`--verbosity 2`, zero skips); PR merged.

#### `S4-PB15-BE-01` — Implement Buyer Purchases, Seller Sales, Order Detail & Outcome APIs (AC-23,25)
- **Unique Task ID:** `S4-PB15-BE-01`
- **Task Title:** Implement Buyer Purchases, Seller Sales, Order Detail & Outcome APIs (AC-23,25)
- **Parent Product Backlog ID:** `PB15`
- **Assigned Sprint:** Sprint 4
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** `OP-ORD-02`, `OP-ORD-03`, `OP-ORD-04`, `OP-AUC-05`
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S3-PB10-BE-01`, `S4-PB14-BE-01`
- **Technical Description:** Implement authenticated `GET` endpoints for Buyer Purchases (`OP-ORD-02`), Seller Sales (`OP-ORD-03`), protected Order Detail (`OP-ORD-04` enforcing `AC-23`), and Settled Auction Outcome (`OP-AUC-05`).
- **Exact Scope of Work:**
  - Filter `OP-ORD-02` by `buyer_id == user.id` and `OP-ORD-03` by `product__seller_id == user.id` (`select_related`, paginated `DEC-27`, counterparts filtered by `DEC-26`).
  - Enforce `buyer_id == user.id or product.seller_id == user.id` on `OP-ORD-04`, denying outsiders with zero data leakage (`AC-23`); verify `AC-25` (`AUCTION` order links exact `product`, `buyer`, `amount`, `winning_bid`); implement `OP-AUC-05` respecting `DEC-12` winner privacy & never allowing write/finalize action.
  - **Exclusions:** Zero payment/shipping/invoice generation fields.
- **Expected Deliverable:** `OP-ORD-02..04` & `OP-AUC-05` Views, DTO serializers, URL routes, and authorization tests.
- **Test Plan & Acceptance Criteria:**
  1. Unauthorized user hitting `OP-ORD-04` cannot read any foreign order attribute (`AC-23`).
  2. Winner & seller observe exact settled `Order(AUCTION)` matching `winning_bid` (`AC-25`), and no-winner auctions report `0` orders.
- **Definition of Ready Gate:** Blocked on `S4-PB14-INT-01` (`DEC-12,14,16,20,26..28,31,32`), `S3-PB10-BE-01`, and `S4-PB14-BE-01`.
- **Definition of Done:** PostgreSQL CI green; peer reviewed & merged.

#### `S4-PB16-BE-01` — Harden Django Admin Permissions, Intervention Guardrails & AC-24 Tests
- **Unique Task ID:** `S4-PB16-BE-01`
- **Task Title:** Harden Django Admin Permissions, Intervention Guardrails & AC-24 Tests
- **Parent Product Backlog ID:** `PB16`
- **Assigned Sprint:** Sprint 4
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** **`NO-HTTP-API`** *(Django Admin `/admin/` `/DjangoTemplates`)*
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `2` *(Provisional)*
- **Priority:** `Medium`
- **Dependencies:** `S4-PB14-BE-01`, `S4-PB15-BE-01`
- **Technical Description:** Audit existing 6 `ModelAdmin` registrations without duplicating them, enforce staff/superuser & `DEC-17`/`DEC-19` intervention/deactivation guardrails preserving `/admin/` `DjangoTemplates`, and add `AC-24` Admin test coverage.
- **Exact Scope of Work:**
  - Verify existing readonly guards (`is_available`, `finalized_at`, `BidAdmin`/`OrderAdmin` add/change/delete=False), enforce `DEC-17` admin override bounds and `DEC-19` `is_active=False` safety respecting `PROTECT` constraints, ensure `ProductAdmin`/`AuctionAdmin` prevent inconsistent `Auction` edits.
  - **Exclusions:** Zero custom React Admin dashboard (`03` §8, `ADR-001`), zero removal of `DjangoTemplates`.
- **Expected Deliverable:** Hardened `admin.py` rules (`DEC-17/19`) and automated `AC-24` Admin test suite.
- **Test Plan & Acceptance Criteria:**
  1. Non-staff users cannot access `/admin/`; staff permissions work per `BR-06`; `BidAdmin`/`OrderAdmin` remain strictly read-only (`AC-24`).
  2. Existing `/admin/` `DjangoTemplates` rendering remains healthy in CI.
- **Definition of Ready Gate:** Blocked on `S4-PB14-INT-01` (`DEC-17,19`) and `S4-PB14/15-BE-01`.
- **Definition of Done:** `PostgreSQL Backend Checks` CI green; PR merged.

#### `S4-PB16-BE-02` — Implement Idempotent SEED-01..15 PostgreSQL Demo Data Command
- **Unique Task ID:** `S4-PB16-BE-02`
- **Task Title:** Implement Idempotent SEED-01..15 PostgreSQL Demo Data Command
- **Parent Product Backlog ID:** `PB16`
- **Assigned Sprint:** Sprint 4
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** **`NO-HTTP-API`** *(`manage.py` command consuming all domain contracts)*
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S4-PB14-BE-02`, `S4-PB15-BE-01`
- **Technical Description:** Implement an environment-guarded, relative-timestamped, idempotent Django management command in `backend/apps/core/management/commands/` creating all `SEED-01`–`SEED-15` synthetic datasets (`13-test-data.md`).
- **Exact Scope of Work:**
  - Generate `SEED-01`..`SEED-15` (Admin, Seller A, Buyers B/C, Categories, Direct available & ordered items, Not-started/Active/Due w/ & w/o bids/Finalized auctions, optional missing image/category case, mixed Orders) enforcing `full_clean()` & relative `timezone.now()` (`Asia/Tehran`) timestamps without duplicate creation on re-run (`DEC-29` optional isolated fixture separate).
  - **Exclusions:** Zero committed real credentials or production DB writes; refuse unsafe production run.
- **Expected Deliverable:** Idempotent `seed_demo_data` management command + verification test on PostgreSQL 17.
- **Test Plan & Acceptance Criteria:**
  1. Executing twice on fresh PostgreSQL emits deterministic `SEED-01`–`SEED-15` counts honoring all DB/model validations (`D-01`–`D-06`).
  2. Due auctions trigger cleanly with `S4-PB14-BE-02` scheduler without manual DB edits.
- **Definition of Ready Gate:** Blocked on `DEC-29`, `S4-PB14-BE-02`, and `S4-PB15-BE-01`.
- **Definition of Done:** Command & idempotency tests pass in PostgreSQL CI; zero secrets; PR merged.

---

## 4. Sprint 4 Dependencies, Risks & Checkpoints

- **Inbound Dependencies:** Relies on Sprint 3 `S3-PB10-*`, `S3-PB11-*`, `S3-PB12-*`, `S3-PB13-*`.
- **Sprint 4 Risks:**
  - **Backend Crunch (`15` pts on `Sana Salimi` + `5` pts PG Concurrency Testing on `Abolfazl Rahmati`):** `C4` settlement + scheduler + bid-race tests + Order APIs + Admin + `SEED-01..15` compress behind `S3-PB12-BE-01`. Any Sprint 3 slip directly squeezes `S4-PB16-TEST-01`.
  - **Academic Compliance Risk (`CON-05`):** Pursue explicit Instructor/TA approval on React SPA prior to grading submission.
- **Review Checkpoints:**
  - *Day 2:* `S4-PB14-INT-01` OpenAPI order/outcome specs locked; `S4-PB14-BE-01` & `S4-PB15-FE-01` started in parallel.
  - *Mid-Sprint (Day 5):* `C4` (`AC-20..22`) tests passing on PostgreSQL; `S4-PB15-BE-01` ready for FE live wiring.
  - *Sprint 4 Closeout (`GATE-PHASE2`):* Full Playwright E2E (`SEED-01..15` + scheduler + `/admin/`) + `AC-01`–`AC-25` matrix + `CON-05` disclosure review.
