# Sprint 3 — Direct Transactions and Auction Participation

**Duration:** 2 Weeks (Weeks 5–6 of 8)
**Sprint Goal:** Direct Transactions and Auction Participation — deliver atomic concurrency-safe Direct Purchase (`PB10`), atomic `Product+Auction` setup & status (`PB11`), row-locked Bid Submission (`PB12`), and role-scoped Bid History (`PB13`).
**Approved PB Scope (Immutable):** `PB10`, `PB11`, `PB12`, `PB13`
**Total Workload:** 12 Tasks | **39 Provisional Story Points** *(`16` pts Backend on `Sana Salimi` [`sanichi`] + `23` pts Frontend/Integration/PG-Testing on `Abolfazl Rahmati` [`rhmti01`])*
**Pre-Sprint Contract Readiness:** **`BLOCKED`** — Requires `S3-PB10-INT-01` (`DEC-11, 35`), `S3-PB11-INT-01` (`DEC-09, 10, 16, 23, 25`), + Sprint 2 completion.

---

## 1. Included Product Backlog Items

| PB ID | Title & Approved Scope | IEEE 830 / Spec Links | Contract Ops (`api-contract-register.md`) | Baseline Implementation State |
|---|---|---|---|---|
| **PB10** | **Direct Purchase** — Allow authenticated buyers to purchase available `DIRECT` products (excluding own), with concurrency protection. | `FR-11`, `FR-12`, `FR-20` *(partial)*, `ORD-01`–`ORD-03`, `ORD-P01`, `C2`, `BR-16`–`BR-21`, `AC-10`–`AC-12` | `OP-ORD-01` | `orders.Order` + constraints (`check_order_type_and_winning_bid`, `OneToOne product`) + `Order.clean()` exist; no service/View/UI. |
| **PB11** | **Auction Creation and Configuration** — Allow sellers to configure starting price (`Product.price`) and valid start/end times. | `FR-10`, `AUC-01`, `AUC-02`, `AUC-P01`, `C1`, `BR-22`–`BR-23`, `AC-07`, `AC-08` | `OP-AUC-01` *(inside `OP-CAT-03/05/06`, `C1`/`INT-04`)* | `auctions.Auction` + constraint `check_auction_dates` (`start_at < end_at`) + `Asia/Tehran` TZ exist; no atomic Form/Service/UI. |
| **PB12** | **Bid Submission** — Accept authenticated bids during active auctions (`start_at <= now < end_at`), reject seller bids, enforce min bid rules, prevent invalid concurrent bids. | `FR-13`–`FR-16`, `AUC-03`–`AUC-05`, `AUC-P02`, `C3`, `BR-24`–`BR-31`, `AC-13`–`AC-19` | `OP-AUC-02` | `auctions.Bid` + `check_positive_bid_amount` exist; no row-locked service/Form/View/UI or `DB-G08` concurrency test. |
| **PB13** | **Bid History** — Display authorized users submitted & received bids with amounts and timestamps. | `PB13` (G09-T03 p.18), `CON-03`, `FR-16` *(partial)*, `AUC-06`, `AUC-07`, `AUC-P03/04`, `BR-05`, `INT-09` | `OP-AUC-03`, `OP-AUC-04` | Zero JSON Bid History / My Auctions endpoint or UI (`DEC-10`, `DEC-25` OPEN). |

---

## 2. Task Summary by Single-DRI Owner & Workstream

### Abolfazl Rahmati *(Confirmed Frontend & Contract DRI — 15 Provisional Pts)*
- **Integration (2 tasks, 4 pts — Mandatory Peer Co-Review: `Sana Salimi`):** `S3-PB10-INT-01`, `S3-PB11-INT-01`
- **Frontend (4 tasks, 11 pts):** `S3-PB10-FE-01`, `S3-PB11-FE-01`, `S3-PB12-FE-01`, `S3-PB13-FE-01`

### Sana Salimi *(Confirmed Backend DRI — 16 Provisional Pts)*
- **Backend (4 tasks, 16 pts):** `S3-PB10-BE-01`, `S3-PB11-BE-01`, `S3-PB12-BE-01`, `S3-PB13-BE-01`

### Independent PG Concurrency Testing (`rhmti01` <-> `sanichi`)
- **Testing (2 tasks, 8 pts — Independent Tester: `Abolfazl Rahmati` [`rhmti01`], PR Reviewer: `Sana Salimi` [`sanichi`]):** `S3-PB10-TEST-01`, `S3-PB12-TEST-01`

---

## 3. Detailed Task Specifications

### Group A — Abolfazl Rahmati *(Contract Integration & Frontend DRI)*

#### `S3-PB10-INT-01` — Finalize Layer 2 Direct Purchase Confirmation & Duplicate Policy Contract
- **Unique Task ID:** `S3-PB10-INT-01`
- **Task Title:** Finalize Layer 2 Direct Purchase Confirmation & Duplicate Policy Contract
- **Parent Product Backlog ID:** `PB10`
- **Assigned Sprint:** Sprint 3
- **Workstream:** Integration
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi` *(Mandatory Co-Signoff per `contract-change.yml`)*
- **Contract / Operation Refs:** `OP-ORD-01` (`C2`)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `2` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S2-PB06-INT-01`
- **Technical Description:** Close Direct Purchase open decisions (`DEC-11`, `DEC-35`) and lock the `OP-ORD-01` OpenAPI 3.1 schema (`C2`, conflict/error payloads, `REGISTERED` status without payments) independently from Auction contracts.
- **Exact Scope of Work:**
  - Close `DEC-11` (`ORD-P01` confirmation route vs modal) and `DEC-35` (duplicate purchase reject vs return same buyer's existing order).
  - Publish `OP-ORD-01` OpenAPI schema (`product_id` input only, never client `amount`/`buyer`), conflict HTTP status (`DEC-14`), and React mocks.
  - **Exclusions:** Zero payment/delivery fields (`BR-20`), zero auction order triggers (`ORD-07`).
- **Expected Deliverable:** Approved `04-open-decisions.md` updates (`DEC-11,35`) + locked OpenAPI 3.1 `OP-ORD-01` spec & mocks.
- **Test Plan & Acceptance Criteria:**
  1. `DEC-11` and `DEC-35` closed explicitly by Project Lead; `OP-ORD-01` schema rejects client price/buyer fields.
  2. Enables parallel `S3-PB10-BE-01` & `S3-PB10-FE-01` kickoff on Sprint 3 Day 1.
- **Definition of Ready Gate:** Blocked until `S2-PB06-INT-01` establishes Catalog product schemas.
- **Definition of Done:** Dual peer review approved (`Abolfazl Rahmati` + `Sana Salimi`), merged to `main`.

#### `S3-PB11-INT-01` — Finalize Layer 2 Auction Lifecycle, Asia/Tehran Timezone & Bid Privacy Contracts
- **Unique Task ID:** `S3-PB11-INT-01`
- **Task Title:** Finalize Layer 2 Auction Lifecycle, Asia/Tehran Timezone & Bid Privacy Contracts
- **Parent Product Backlog ID:** `PB11`
- **Assigned Sprint:** Sprint 3
- **Workstream:** Integration
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi` *(Mandatory Co-Signoff per `contract-change.yml`)*
- **Contract / Operation Refs:** `OP-AUC-01`–`OP-AUC-04` (`C1`, `C3`, `INT-04`)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `2` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S2-PB06-INT-01`
- **Technical Description:** Close Auction & Bidding open decisions (`DEC-09, 10, 16, 23, 25`) and publish canonical OpenAPI 3.1 DTOs for `C1` atomic `Product+Auction`, `INT-04` 5-state summary, `OP-AUC-02` `Bid`, and `OP-AUC-03/04` Bid History (`CON-03`).
- **Exact Scope of Work:**
  - Close `DEC-16` (`Asia/Tehran` ISO-8601 JSON timestamps + Jalali/Gregorian UI display), `DEC-09` (non-past `start_at`), `DEC-10` & `DEC-25` (bidder anonymity/visibility scope per `CON-03`), and `DEC-23` (tie-break/ordering).
  - Lock OpenAPI 3.1 schemas and React mock datasets for `OP-AUC-01`–`OP-AUC-04`.
  - **Exclusions:** Zero `Auction.highest_bid` DB column (`05-database-contract.md`), zero live countdown timer or SMS/email notification specs.
- **Expected Deliverable:** Approved `04-open-decisions.md` updates (`DEC-09,10,16,23,25`) + locked OpenAPI 3.1 `OP-AUC-*` specs & mocks.
- **Test Plan & Acceptance Criteria:**
  1. All 5 Auction `DEC-*` gates resolved explicitly; OpenAPI schema encodes 5 logical states, tz-aware timestamps, and `CON-03` privacy rules.
  2. Enables parallel `PB11`–`PB13` implementation cleanly.
- **Definition of Ready Gate:** Blocked on `S2-PB06-INT-01`.
- **Definition of Done:** Dual peer review approved (`Abolfazl Rahmati` + `Sana Salimi`), merged to `main`.

#### `S3-PB10-FE-01` — Build Direct Purchase Confirmation & Outcome Flow (ORD-P01)
- **Unique Task ID:** `S3-PB10-FE-01`
- **Task Title:** Build Direct Purchase Confirmation & Outcome Flow (ORD-P01)
- **Parent Product Backlog ID:** `PB10`
- **Assigned Sprint:** Sprint 3
- **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi`
- **Contract / Operation Refs:** `OP-CAT-05`, `OP-ORD-01` (`ORD-P01`)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S2-PB09-FE-01`, `S3-PB10-INT-01`
- **Technical Description:** Implement auth-guarded Direct Purchase confirmation & result flow (`ORD-P01` / `ConfirmPurchaseFlow`) enforcing single-submit lock, explicit `"REGISTERED — no online payment/delivery"` notice (`BR-20`), and stale-state refetch on `CONCURRENT_CONFLICT`.
- **Exact Scope of Work:**
  - Display verified product summary, fixed price, and explicit confirmation action per `DEC-11`; submit `OP-ORD-01` `POST` + CSRF `{product_id}` only (`BR-17`).
  - Handle loading lock, `CONCURRENT_CONFLICT`/`PRODUCT_UNAVAILABLE` (refetch `OP-CAT-05`), `OWN_PRODUCT`, `AUTH_REQUIRED` redirect without auto-buy, and success view with link to order detail placeholder (`ORD-P04`).
  - **Exclusions:** Zero payment gateway/checkout/shipping UI.
- **Expected Deliverable:** `ORD-P01` / `ConfirmPurchaseFlow` components and Vitest + RTL tests.
- **Test Plan & Acceptance Criteria:**
  1. Confirmation step renders item summary & fixed price before sending `{product_id}` `POST`; double-click blocked; `CONCURRENT_CONFLICT` refreshes availability cleanly.
  2. Vitest + RTL tests cover guest bounce, self-purchase block, conflict refresh, and `REGISTERED` confirmation copy.
- **Definition of Ready Gate:** Blocked on `S3-PB10-INT-01` (`DEC-11,14,20,28,31..33,35`) & `S2-PB09-FE-01`.
- **Definition of Done:** `tsc`, `vitest`, `vite build` green; peer reviewed & merged.

#### `S3-PB11-FE-01` — Activate Auction Time Config in CAT-P03/P04 & Build Auction Status UI (AUC-P01)
- **Unique Task ID:** `S3-PB11-FE-01`
- **Task Title:** Activate Auction Time Config in CAT-P03/P04 & Build Auction Status UI (AUC-P01)
- **Parent Product Backlog ID:** `PB11`
- **Assigned Sprint:** Sprint 3
- **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi`
- **Contract / Operation Refs:** `OP-AUC-01` via `OP-CAT-03`, `OP-CAT-05`, `OP-CAT-06` (`CAT-P03/P04`, `AUC-P01`)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S2-PB06-FE-01`, `S2-PB07-FE-01`, `S2-PB09-FE-01`, `S3-PB11-INT-01`
- **Technical Description:** Enable `start_at`/`end_at` & Starting Price config inputs inside `CAT-P03`/`CAT-P04` honoring `BR-31` edit locks, and implement `AUC-P01` + `AuctionStatusBadge` inside `CAT-P02` displaying server-driven 5 states per `DEC-16`.
- **Exact Scope of Work:**
  - Conditional `AUCTION` datetime fields (`DEC-16`) + `end > start` UX hint in `CAT-P03`/`P04`; disable `start_at`/`end_at` when server locks after bid/finalization (`BR-31`).
  - `AUC-P01` panel inside `CAT-P02` displaying logical state (`NOT_STARTED`, `ACTIVE`, `ENDED_PENDING`, `FINISHED_WITH_WINNER`, `FINISHED_NO_WINNER`), timestamps, base price, and `MAX(Bid)` / `"No bids submitted yet"` (`BR-29`).
  - **Exclusions:** Zero live countdown timer (`project-scope.md` bonus excluded).
- **Expected Deliverable:** Updated `CAT-P03/P04`, `AUC-P01` + `AuctionStatusBadge` in `CAT-P02`, and RTL tests.
- **Test Plan & Acceptance Criteria:**
  1. Selecting `AUCTION` collects/submits valid ISO-8601 `start_at`/`end_at` via `OP-CAT-03` and maps date/field errors (`AC-07`, `AC-08`).
  2. All 5 server states render accurately with clear no-bid vs highest-bid text; RTL tests pass.
- **Definition of Ready Gate:** Blocked on `S3-PB11-INT-01` (`DEC-08,09,16,20,28,31..33`) & `S2-PB06/07/09-FE-01`.
- **Definition of Done:** `tsc`, `vitest`, `vite build` pass; peer reviewed & merged.

#### `S3-PB12-FE-01` — Build Bid Submission Form (AUC-P02) & Concurrent Conflict Refresh in CAT-P02
- **Unique Task ID:** `S3-PB12-FE-01`
- **Task Title:** Build Bid Submission Form (AUC-P02) & Concurrent Conflict Refresh in CAT-P02
- **Parent Product Backlog ID:** `PB12`
- **Assigned Sprint:** Sprint 3
- **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi`
- **Contract / Operation Refs:** `OP-AUC-02`, `OP-CAT-05` (`AUC-P02`)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S3-PB11-FE-01`
- **Technical Description:** Implement `AUC-P02` Bid Form inside `CAT-P02` when `state == ACTIVE` and viewer is non-owner, wiring `OP-AUC-02` `POST` + CSRF with `BID_TOO_LOW` / `CONCURRENT_CONFLICT` state refetch.
- **Exact Scope of Work:**
  - Hide/disable form for Sellers (`BR-28`) and non-`ACTIVE` states; show Login prompt for Guests (zero auto-bid after login).
  - RHF positive `Decimal(12,2)` hint (`DEC-20`), submit lock, `OP-AUC-02` `{amount}` POST; refetch `OP-CAT-05` automatically upon `BID_TOO_LOW` / `CONCURRENT_CONFLICT` / `AUCTION_ENDED` errors.
  - **Exclusions:** Zero client-calculated winner/end-time authority (`BR-23`).
- **Expected Deliverable:** `AUC-P02` Bid Form component + Fetch handler + Vitest + RTL tests.
- **Test Plan & Acceptance Criteria:**
  1. Valid bid updates highest bid & bid count cleanly; outdated concurrent bids refetch updated highest bid alongside error message.
  2. Seller viewing own auction never sees active bid submit; RTL tests pass.
- **Definition of Ready Gate:** Blocked on `S3-PB11-INT-01` & `S3-PB11-FE-01`.
- **Definition of Done:** `tsc`, `vitest`, `vite build` green; peer reviewed & merged.

#### `S3-PB13-FE-01` — Build Bid History Table (AUC-P03) & Seller My-Auctions Page (AUC-P04)
- **Unique Task ID:** `S3-PB13-FE-01`
- **Task Title:** Build Bid History Table (AUC-P03) & Seller My-Auctions Page (AUC-P04)
- **Parent Product Backlog ID:** `PB13`
- **Assigned Sprint:** Sprint 3
- **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi`
- **Contract / Operation Refs:** `OP-AUC-03`, `OP-AUC-04` (`AUC-P03`, `AUC-P04`)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `2` *(Provisional)*
- **Priority:** `Medium`
- **Dependencies:** `S3-PB12-FE-01`
- **Technical Description:** Build `BidHistoryTable` (`AUC-P03` inside `CAT-P02`) and seller "My Auctions" dashboard (`AUC-P04`) honoring server identity masking (`DEC-10`, `DEC-25`, `CON-03`).
- **Exact Scope of Work:**
  - Render `OP-AUC-03` rows (`amount`, `DEC-16` formatted timestamp, server-masked bidder label, empty/denied notice); build protected `AUC-P04` page consuming `OP-AUC-04` (bid count, max bid, logical status, link to `CAT-P02`). Responsive table/card mobile layout.
  - **Exclusions:** Zero client-side un-masking or analytics charts (`project-scope.md`).
- **Expected Deliverable:** `BidHistoryTable`, `AUC-P04` page, and Vitest + RTL tests.
- **Test Plan & Acceptance Criteria:**
  1. UI renders strictly server-scoped bid records without PII leakage (`BR-05`) and handles empty/`PERMISSION_DENIED` states cleanly.
  2. Seller sees accurate auction counts/states on desktop & mobile; RTL tests pass.
- **Definition of Ready Gate:** Blocked on `S3-PB11-INT-01` (`DEC-10,16,25,27,28,31,32`) & `S3-PB12-FE-01`.
- **Definition of Done:** `tsc`, `vitest`, `vite build` green; peer reviewed & merged.

---

### Group B — Sana Salimi (`sanichi`) *(Backend DRI)* & Independent PG Testing (`rhmti01`)

#### `S3-PB10-BE-01` — Implement Row-Locked Atomic Direct Purchase Service & JSON API (C2)
- **Unique Task ID:** `S3-PB10-BE-01`
- **Task Title:** Implement Row-Locked Atomic Direct Purchase Service & JSON API (C2)
- **Parent Product Backlog ID:** `PB10`
- **Assigned Sprint:** Sprint 3
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** `OP-ORD-01` (`C2`)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `5` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S2-PB09-BE-01`, `S3-PB10-INT-01`
- **Technical Description:** Implement transactional Direct Purchase service & CSRF-protected `POST` View (`OP-ORD-01`) inside `backend/apps/orders/` using `transaction.atomic()` + PostgreSQL `Product.objects.select_for_update()`.
- **Exact Scope of Work:**
  - Lock `Product` row on PostgreSQL; re-verify `request.user` (`BR-01`), `buyer != product.seller` (`OWN_PRODUCT`), `sale_type == DIRECT` (`SALE_TYPE_MISMATCH`), `is_available == True`, and `not hasattr(product, 'order')` (`DEC-35` duplicate rule).
  - Derive `Order.amount = product.price` (`BR-17`), set `order_type='DIRECT'`, `status='REGISTERED'` (`BR-20`), `winning_bid=None`, `product.is_available = False` (`INT-05`), call `order.full_clean()`, commit, and distinguish real conflict vs `DATABASE_FAILURE` without swallowing arbitrary DB errors (`12` §6).
  - **Exclusions:** Zero payment/shipping fields, zero public `Order(AUCTION)` route (`ORD-07`).
- **Expected Deliverable:** `orders` `C2` purchase service, `OP-ORD-01` View + URL route, and unit tests.
- **Test Plan & Acceptance Criteria:**
  1. Valid buyer creates exact 1 `Order(DIRECT, REGISTERED, amount=product.price)` & closes `Product` (`AC-10`).
  2. Seller buy (`AC-11`), `AUCTION` item buy, invalid/unauth request, and forged payload price/buyer reject cleanly with zero side effects.
- **Definition of Ready Gate:** Blocked on `S3-PB10-INT-01` (`DEC-11,14,20,28,31..33,35`) and `S2-PB09-BE-01`.
- **Definition of Done:** Backend PostgreSQL CI green; zero model/migration edits; peer reviewed & merged.

#### `S3-PB10-TEST-01` — Implement PostgreSQL Concurrent Direct Purchase & Rollback Tests (AC-10..12)
- **Unique Task ID:** `S3-PB10-TEST-01`
- **Task Title:** Implement PostgreSQL Concurrent Direct Purchase & Rollback Tests (AC-10..12)
- **Parent Product Backlog ID:** `PB10`
- **Assigned Sprint:** Sprint 3
- **Workstream:** Testing
- **Responsible Person:** Abolfazl Rahmati (`rhmti01`) *(Independent Tester for Sana's Backend implementation)*
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** `OP-ORD-01` (`DB-G08` PostgreSQL Proof)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S3-PB10-BE-01`
- **Technical Description:** Build real multi-threaded PostgreSQL `TransactionTestCase` (`DB-G08`) proving `C2` concurrency serialization (`AC-12`), self-purchase rejection (`AC-11`), mid-transaction rollback (`BR-21`), and `DEC-35` duplicate safety.
- **Exact Scope of Work:**
  - Execute concurrent threads targeting identical `Product(DIRECT)` on PostgreSQL 17 verifying `Order.objects.count() == 1`, zero `is_available` leaks on mocked mid-transaction failure, `DEC-35` isolation, and preservation of all 10 baseline `orders` tests (`ORD-T01`–`ORD-T08`).
  - **Exclusions:** No SQLite runs (`14-acceptance-criteria` §2).
- **Expected Deliverable:** PostgreSQL `TransactionTestCase` suite for Direct Purchase running in CI.
- **Test Plan & Acceptance Criteria:**
  1. Parallel buyers on PostgreSQL 17 produce deterministically `<= 1` `Order` across repeated race iterations (`AC-12`).
  2. Forced DB exception between `Order` save and `is_available=False` leaves `0` `Order` and `is_available=True`.
- **Definition of Ready Gate:** Blocked on Sprint 3 `DEC-*` gates and `S3-PB10-BE-01`.
- **Definition of Done:** Passes reliably on PostgreSQL 17 CI (`--verbosity 2`, zero skips); PR merged.

#### `S3-PB11-BE-01` — Implement Atomic Product-Auction Creation (C1) & Auction State Engine (INT-04)
- **Unique Task ID:** `S3-PB11-BE-01`
- **Task Title:** Implement Atomic Product-Auction Creation (C1) & Auction State Engine (INT-04)
- **Parent Product Backlog ID:** `PB11`
- **Assigned Sprint:** Sprint 3
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** `OP-AUC-01` *(wired into `OP-CAT-03`, `OP-CAT-05`, `OP-CAT-06`)*
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S2-PB06-BE-01`, `S2-PB09-BE-01`, `S3-PB11-INT-01`
- **Technical Description:** Implement shared `C1` atomic `Product(AUCTION)+Auction` creation/edit service (`catalog` + `auctions`), `Asia/Tehran` timezone-aware date validation (`DEC-09`, `DEC-16`), and dynamic `INT-04` 5-state & `MAX(Bid)` summary wired into `OP-CAT-02/05`.
- **Exact Scope of Work:**
  - `AuctionForm` + atomic `C1` service saving `Product` + `Auction` inside single `transaction.atomic()` w/ `full_clean()` on both models so failed second step rolls back `Product` completely (`AC-07`, `AC-08`).
  - Wire `BR-31` & `DEC-08` lock checks into `OP-CAT-06`; compute `MAX(Bid.amount)` dynamically (`BR-29`, NO `Auction.highest_bid` column) and all 5 server states against `timezone.now()`.
  - **Exclusions:** Zero `models.py` schema edits.
- **Expected Deliverable:** `C1` atomic creation service, `AuctionForm`, `INT-04` summary engine wired to Catalog APIs, and unit tests.
- **Test Plan & Acceptance Criteria:**
  1. Valid `AUCTION` submit saves `Product+Auction` atomically (`AC-07`); invalid dates or failed secondary validation rolls back `Product` (`0` orphans, `AC-08`).
  2. All 5 server logical states (`NOT_STARTED`, `ACTIVE`, `ENDED_PENDING`, `FINISHED_*`) compute accurately around `Asia/Tehran` `start_at`/`end_at`.
- **Definition of Ready Gate:** Blocked on `S3-PB11-INT-01` and `S2-PB06/09-BE-01`.
- **Definition of Done:** Backend PostgreSQL CI green; peer reviewed & merged.

#### `S3-PB12-BE-01` — Implement Row-Locked Concurrent Bid Validation & Placement API (C3)
- **Unique Task ID:** `S3-PB12-BE-01`
- **Task Title:** Implement Row-Locked Concurrent Bid Validation & Placement API (C3)
- **Parent Product Backlog ID:** `PB12`
- **Assigned Sprint:** Sprint 3
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** `OP-AUC-02` (`C3`)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `5` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S3-PB11-BE-01`
- **Technical Description:** Implement CSRF-protected `POST` Bid View (`OP-AUC-02`), `BidForm`, and PostgreSQL row-locked placement service (`C3`) locking **`Auction`** (`select_for_update()`, shared with `PB14` Finalize per `BR-30`).
- **Exact Scope of Work:**
  - Parse `{amount}` only (`bidder = request.user`), validate finite positive `Decimal(12,2)` (`DEC-20`, `BR-27`).
  - Inside `transaction.atomic()`, acquire `Auction.objects.select_related('product').select_for_update()`; evaluate `now = timezone.now()`, enforce `finalized_at IS NULL`, `is_available=True`, `sale_type == AUCTION`, `start_at <= now < end_at` (**strictly rejecting `now == end_at`**, `BR-25`), `bidder != seller` (`BR-28`), and `amount >= price` (first bid) else `amount > MAX(Bid.amount)` (`BR-26`). Return `OP-AUC-02` response or error code (`BID_TOO_LOW`, `CONCURRENT_CONFLICT`, `AUCTION_ENDED`, etc.).
  - **Exclusions:** Zero client clock trust (`BR-23`), zero `highest_bid` column writes.
- **Expected Deliverable:** `BidForm`, `place_bid` service (`C3`), `OP-AUC-02` View + route, and unit tests.
- **Test Plan & Acceptance Criteria:**
  1. First bid `>= price` and subsequent bids `> highest` persist cleanly; `now < start_at`, `now == end_at`, `now > end_at`, seller self-bid, `<= highest`, and finalized auction attempts insert `0` rows.
  2. Exact `Auction` lock target serializes cleanly with `S4-PB14-BE-01` finalize.
- **Definition of Ready Gate:** Blocked on `S3-PB11-INT-01` (`DEC-14,16,20,23,28,31..33`) and `S3-PB11-BE-01`.
- **Definition of Done:** Backend PostgreSQL CI green; PR merged.

#### `S3-PB12-TEST-01` — Implement C1 Rollback, Server Time Boundary & PG Concurrent Bid Tests (AC-07,08,13..19)
- **Unique Task ID:** `S3-PB12-TEST-01`
- **Task Title:** Implement C1 Rollback, Server Time Boundary & PG Concurrent Bid Tests (AC-07,08,13..19)
- **Parent Product Backlog ID:** `PB12`
- **Assigned Sprint:** Sprint 3
- **Workstream:** Testing
- **Responsible Person:** Abolfazl Rahmati (`rhmti01`) *(Independent Tester for Sana's Backend implementation)*
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** `OP-AUC-01`, `OP-AUC-02` (`DB-G08` PostgreSQL Proof)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `5` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S3-PB11-BE-01`, `S3-PB12-BE-01`
- **Technical Description:** Build deterministic time-boundary, `C1` rollback, and multi-threaded PostgreSQL concurrency test suite (`DB-G08`) verifying `AC-07`, `AC-08`, and `AC-13`–`AC-19`.
- **Exact Scope of Work:**
  - Verify `AC-07`/`AC-08` (`C1` zero orphan `Product`), `AC-13` (`now < start_at`), `AC-14` (exact `now == end_at` & `now > end_at`), `AC-15` (seller denied), `AC-16` (`< price`), `AC-17` (`== max`), `AC-18` (`> max`), `AC-19` (concurrent equal competing bids on PostgreSQL 17 admit exact `1` winner cleanly), and preserve `7` baseline `auctions` tests.
  - **Exclusions:** Finalization tests (`S4-PB14-TEST-01`).
- **Expected Deliverable:** `auctions` clock-boundary + PostgreSQL `TransactionTestCase` suite.
- **Test Plan & Acceptance Criteria:**
  1. All `AC-07`, `AC-08`, `AC-13`–`AC-19` assertions pass on PostgreSQL 17 across repeated runs.
  2. Concurrent competing bid test proves `<= 1` bid succeeds per price increment.
- **Definition of Ready Gate:** Blocked on Sprint 3 `DEC-*` gates and `S3-PB11/12-BE-01`.
- **Definition of Done:** Runs in `PostgreSQL Backend Checks` CI (`--verbosity 2`, zero skips); PR merged.

#### `S3-PB13-BE-01` — Implement Role-Scoped Bid History & Seller My-Auctions JSON APIs (AUC-06,07)
- **Unique Task ID:** `S3-PB13-BE-01`
- **Task Title:** Implement Role-Scoped Bid History & Seller My-Auctions JSON APIs (AUC-06,07)
- **Parent Product Backlog ID:** `PB13`
- **Assigned Sprint:** Sprint 3
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** `OP-AUC-03`, `OP-AUC-04`
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `Medium`
- **Dependencies:** `S3-PB12-BE-01`
- **Technical Description:** Build `GET` endpoints for role-scoped Bid History (`OP-AUC-03`) and Seller My Auctions (`OP-AUC-04`) enforcing `DEC-10/25` (`CON-03`) privacy masking, `DEC-23` ordering, and N+1-free annotation queries.
- **Exact Scope of Work:**
  - `OP-AUC-03`: verify caller authorization & mask bidder identity strictly per approved `DEC-10`/`DEC-25`/`CON-03` (zero raw email/phone PII `BR-05`), ordered `-amount, -created_at, -id` (`DEC-23`).
  - `OP-AUC-04`: filter `product__seller_id == request.user.id` (`+ submitted bids` if `DEC-25`), annotate `Count('bids')` & `Max('bids__amount')` + logical state, paginate (`DEC-27`).
  - **Exclusions:** Zero finalized-winner settlement logic (`S4-PB14-BE-01`).
- **Expected Deliverable:** `OP-AUC-03` & `OP-AUC-04` Views, DTO serializers, URL routes, and permission/privacy tests.
- **Test Plan & Acceptance Criteria:**
  1. Unauthorized viewers receive role-appropriate denial or masked DTO without private bidder PII (`AUC-T12`).
  2. Seller My Auctions excludes other sellers and matches live DB counts/max amounts.
- **Definition of Ready Gate:** Blocked on `S3-PB11-INT-01` (`DEC-10,16,23,25,27,28,31,32`) and `S3-PB12-BE-01`.
- **Definition of Done:** PostgreSQL CI green; peer reviewed & merged.

---

## 4. Sprint 3 Dependencies, Risks & Checkpoints

- **Inbound Dependencies:** Relies on Sprint 2 `S2-PB06-INT-01`, `S2-PB06-BE-01/FE-01`, `S2-PB07-FE-01`, and `S2-PB09-BE-01/FE-01`.
- **Outbound Sprint Dependencies:** `S3-PB10-BE-01`, `S3-PB12-BE-01`, `S3-PB10-INT-01`, `S3-PB11-INT-01`, `S3-PB10-FE-01`, and `S3-PB13-FE-01` gate Sprint 4 Finalization (`PB14`), Order History (`PB15`), and Seed/E2E (`PB16`).
- **Sprint 3 Risks:**
  - **CRITICAL BACKEND & CONCURRENCY OVERLOAD (`39` pts total; `16` pts Backend on `Sana Salimi` + `8` pts PG Concurrency Testing on `Abolfazl Rahmati` = `24` backend-domain pts):** Packing `C2` Direct Purchase (`5`), `C1` Product+Auction (`3`), `C3` Concurrent Bid (`5`), Bid History (`3`), and TWO `DB-G08` PostgreSQL concurrency suites (`3` + `5`) into 10 working days on 1 Backend developer creates the highest bottleneck of the project.
  - *Mitigations:* Close `S3-PB10-INT-01` & `S3-PB11-INT-01` during late Sprint 2; keep `PB10` (`orders`) decoupled in Week 1; offload read-serializer fixture authoring or FE E2E scaffolding cleanly to Abolfazl if his FE queue finishes early.
- **Review Checkpoints:**
  - *Day 2:* `S3-PB10-INT-01` and `S3-PB11-INT-01` OpenAPI schemas merged; `C2` & `C1` started.
  - *Mid-Sprint (Day 5):* `C2` (`AC-10..12`) & `C1` (`AC-07..08`) passing on PostgreSQL 17.
  - *Sprint 3 Closeout:* Direct Purchase `ORD-P01` & Concurrent Bid `AUC-P02` + `AC-07,08,10..19` verified on PostgreSQL 17.
