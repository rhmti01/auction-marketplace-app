# Sprint 2 — Product Catalog and Product Management

**Duration:** 2 Weeks (Weeks 3–4 of 8)
**Sprint Goal:** Product Catalog and Product Management — deliver public category listing, seller product creation/management (`DIRECT` end-to-end + `AUCTION` hooks for Sprint 3 `PB11`), catalog listing/search/filtering, and product detail views (`PB05`–`PB09`).
**Approved PB Scope (Immutable):** `PB05`, `PB06`, `PB07`, `PB08`, `PB09`
**Total Workload:** 11 Tasks | **31 Provisional Story Points** *(OVERLOAD RISK — 5 PBs in 2 weeks; provisional Fibonacci estimates)*
**Pre-Sprint Contract Readiness:** **`BLOCKED`** — Awaiting `S2-PB06-INT-01` closure of `DEC-05..09, 13, 20, 24, 27` + `OQ-PM-01` (`PB06`/`PB11` split). *(Team ownership `OQ-TEAM-01A/B/C` is resolved: `rhmti01` <-> `sanichi` reciprocal cross-testing).*

---

## 1. Included Product Backlog Items

| PB ID | Title & Approved Scope | IEEE 830 / Spec Links | Contract Ops (`api-contract-register.md`) | Baseline Implementation State |
|---|---|---|---|---|
| **PB05** | **Category Management** — Admins create, view, edit, and delete product categories. | `FR-07`, `CAT-01`, `CAT-P06`, `BR-06`, `BR-10`, `AC-24` | `NO-HTTP-API` *(Admin CRUD)* + `OP-CAT-01` *(Public GET list)* | `Category` model + `CategoryAdmin` (`/admin/`) **already implemented**; missing public read JSON endpoint & CRUD/permission tests. |
| **PB06** | **Product Creation** — Sellers register products with title, description, price, optional image, optional category, and `DIRECT` or `AUCTION` method. | `FR-04`–`FR-06`, `CAT-02`, `CAT-P03`, `BR-03`, `BR-07`–`BR-10`, `AC-06` *(w/ `AC-07,08` in S3)* | `OP-CAT-03` *(shares `C1` hook w/ `OP-AUC-01`)* | `Product` model + constraints + `ProductAdmin` exist; zero Form/JSON View/`multipart`/UI. |
| **PB07** | **Product Management** — Sellers view and edit own products while preventing changes violating finalized trade/auction rules. | `PB07` (G09-T03 p.18), `CAT-07`, `CAT-08`, `CAT-P04/05`, `BR-11`, `BR-12`, `BR-15` | `OP-CAT-04`, `OP-CAT-06` | `Product.clean()` locks `sale_type` with `Order`/`Auction` and locks `seller`/`price` with `Order`/`Bid`; no Form/View/UI. |
| **PB08** | **Product Listing and Search** — Display available products with title search and category filtering. | `FR-08`, `CAT-03`–`CAT-05`, `CAT-P01/07`, `AC-09` | `OP-CAT-02` *(consumes `OP-CAT-01`)* | Zero search/filter View, pagination policy (`DEC-27`), or React catalog UI. |
| **PB09** | **Product Details** — Display full product details, pricing, sale method, availability, and auction details when applicable. | `FR-09`, `CAT-06`, `CAT-P02`, `BR-09`, `BR-14` | `OP-CAT-05` *(w/ nullable `INT-04` slot)* | Zero detail JSON View or React `CAT-P02` page. |

> [!IMPORTANT]
> **Cross-Sprint `PB06`/`PB07`/`PB09` ↔ `PB11` Coordination (`OQ-PM-01`):** `Product(AUCTION)` requires atomic `Auction` creation (`BR-22`, `AC-07/08`), whose configuration (`PB11`, `FR-10`) lives in **Sprint 3**. Sprint 2 delivers full `DIRECT` creation/edit/list/detail plus explicit Auction UI/API hooks (`rejecting orphan AUCTION saves`), while Sprint 3 `S3-PB11-*` activates `C1` atomic `Product+Auction` persistence and live `AUC-P01` widgets.

---

## 2. Task Summary by Single-DRI Owner & Workstream

### Abolfazl Rahmati *(Confirmed Frontend & Contract DRI — 15 Provisional Pts)*
- **Integration (1 task, 3 pts — Mandatory Peer Co-Review: `Sana Salimi`):** `S2-PB06-INT-01`
- **Frontend (4 tasks, 12 pts):** `S2-PB06-FE-01`, `S2-PB07-FE-01`, `S2-PB08-FE-01`, `S2-PB09-FE-01`

### Sana Salimi *(Confirmed Backend DRI — 13 Provisional Pts)*
- **Backend (5 tasks, 13 pts):** `S2-PB05-BE-01`, `S2-PB06-BE-01`, `S2-PB07-BE-01`, `S2-PB08-BE-01`, `S2-PB09-BE-01`

### Independent Testing Assignment (`rhmti01` <-> `sanichi`)
- **Testing (1 task, 3 pts — Independent Tester: `Abolfazl Rahmati` [`rhmti01`], PR Reviewer: `Sana Salimi` [`sanichi`]):** `S2-PB09-TEST-01`

*(Note: No Frontend Admin Category CRUD task is created for `PB05` because `CAT-P06` uses Django Admin `/admin/` outside React SPA.)*

---

## 3. Detailed Task Specifications

### Group A — Abolfazl Rahmati *(Integration & Frontend DRI)*

#### `S2-PB06-INT-01` — Finalize Layer 2 Catalog API, Multipart Image Policy & Sprint 3 Auction Hook
- **Unique Task ID:** `S2-PB06-INT-01`
- **Task Title:** Finalize Layer 2 Catalog API, Multipart Image Policy & Sprint 3 Auction Hook
- **Parent Product Backlog ID:** `PB06`
- **Assigned Sprint:** Sprint 2
- **Workstream:** Integration
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi` *(Mandatory Co-Signoff per `contract-change.yml`)*
- **Contract / Operation Refs:** `OP-CAT-01`–`OP-CAT-06`, OpenAPI 3.1 Catalog schemas
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S1-PB01-INT-01`
- **Technical Description:** Close Sprint 2 Catalog `OPEN` decisions (`DEC-05..09, 13, 20, 24, 27`) and `OQ-PM-01`, and publish canonical `OP-CAT-01`–`OP-CAT-06` OpenAPI schemas, `multipart/form-data` rules, and nullable `INT-04` detail slot enabling parallel FE/BE execution.
- **Exact Scope of Work:**
  - Close `DEC-05`, `DEC-06`, `DEC-07`, `DEC-08`, `DEC-09`, `DEC-13`, `DEC-20`, `DEC-24`, `DEC-27`, and `OQ-PM-01` with Project Lead sign-off.
  - Lock OpenAPI 3.1 schemas for Categories `GET`, Product search/filter/pagination query params, `multipart/form-data` vs JSON payloads, seller DTO privacy (`DEC-26` minimal public alias), editability flags, and React mocks.
  - **Exclusions:** No Direct Purchase (`C2`), Bid (`C3`), or Finalize (`C4`) schemas yet; zero code edits in `backend/apps/`.
- **Expected Deliverable:** Approved `04-open-decisions.md` updates + canonical OpenAPI 3.1 `OP-CAT-*` contracts & React mocks.
- **Test Plan & Acceptance Criteria:**
  1. All 8 Catalog `DEC-*` gates + `DEC-09` + `OQ-PM-01` resolved with explicit Project Lead decision.
  2. OpenAPI schema validation passes and specifies `OP-CAT-01`–`OP-CAT-06` DTOs and nullable `auction` (`INT-04`) cleanly.
- **Definition of Ready Gate:** Blocked until `S1-PB01-INT-01` sets global envelope/HTTP/routing baseline (`DEC-14,28,31,32`; `DEC-36` `APPROVED`).
- **Definition of Done:** Dual peer review approved (`Abolfazl Rahmati` + `Sana Salimi`), `contract-change.yml` complete, merged to `main`.

#### `S2-PB06-FE-01` — Build Create Product Page (CAT-P03) with Image Upload & Sale-Type Switch
- **Unique Task ID:** `S2-PB06-FE-01`
- **Task Title:** Build Create Product Page (CAT-P03) with Image Upload & Sale-Type Switch
- **Parent Product Backlog ID:** `PB06`
- **Assigned Sprint:** Sprint 2
- **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi`
- **Contract / Operation Refs:** `OP-CAT-01`, `OP-CAT-03` (`CAT-P03`)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S1-PB02-FE-01`, `S2-PB06-INT-01`
- **Technical Description:** Implement protected product creation page (`CAT-P03`) with RHF, Native Fetch `FormData` upload + CSRF, category select (`OP-CAT-01`), and `sale_type` slot ready for Sprint 3 `PB11` time inputs.
- **Exact Scope of Work:**
  - Protected `CAT-P03` UI with RHF validation (`title <= 200`, `description`, `price > 0` per `DEC-20`, optional `category`, optional `image` preview + file hints per `DEC-13`, `sale_type` switch).
  - Never expose/submit `seller` or `is_available`; guard double-submit; map Django `FIELD_INVALID` errors cleanly; mobile/desktop responsive layout.
  - **Exclusions:** Live Sprint 3 `start_at`/`end_at` submission (`S3-PB11-FE-01` activates `AUCTION` submit); zero Redux/Zustand.
- **Expected Deliverable:** `CAT-P03` page, `multipart/form-data` Fetch adapter, and Vitest + RTL tests.
- **Test Plan & Acceptance Criteria:**
  1. Unauthenticated access redirects to `ACC-P02`; optional category/image omit or attach properly in `FormData` with CSRF.
  2. Server field errors render on inputs; RTL tests cover `multipart` upload, omitted optionals, and validation failures.
- **Definition of Ready Gate:** Blocked on `S2-PB06-INT-01` (`DEC-13,20,28,31..33`) & `S1-PB02-FE-01`.
- **Definition of Done:** `tsc`, `vitest`, `vite build` pass; matches Figma tokens; peer reviewed & merged.

#### `S2-PB07-FE-01` — Build My Products (CAT-P05) & Seller Product Edit (CAT-P04) Pages
- **Unique Task ID:** `S2-PB07-FE-01`
- **Task Title:** Build My Products (CAT-P05) & Seller Product Edit (CAT-P04) Pages
- **Parent Product Backlog ID:** `PB07`
- **Assigned Sprint:** Sprint 2
- **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi`
- **Contract / Operation Refs:** `OP-CAT-04`, `OP-CAT-05`, `OP-CAT-06` (`CAT-P05`, `CAT-P04`)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S2-PB06-FE-01`
- **Technical Description:** Build seller "My Products" list (`CAT-P05`) and owner edit form (`CAT-P04`) honoring server-driven field lock indicators (`BR-11`, `BR-12`, `DEC-06..08`).
- **Exact Scope of Work:**
  - Protected `CAT-P05` list (`OP-CAT-04`: empty CTA to `CAT-P03`, availability/sale-type badges, links to `CAT-P02`/`CAT-P04`) and `CAT-P04` edit form (`OP-CAT-05` load -> `OP-CAT-06` save).
  - Visually lock immutable fields per server flags (`sale_type`, `price`, etc.); render `PERMISSION_DENIED` / `RESOURCE_NOT_FOUND` cleanly; optional delete only per `DEC-06`.
  - **Exclusions:** Zero admin moderation tools (stays `/admin/`), zero analytics dashboard (`project-scope.md`).
- **Expected Deliverable:** `CAT-P05` & `CAT-P04` React pages and RTL test suite.
- **Test Plan & Acceptance Criteria:**
  1. `CAT-P05` renders owner items or clean empty state; locked fields disable properly in `CAT-P04` and server lock errors render accurately.
  2. Non-owner / missing item routes render safe errors; Vitest + RTL tests pass.
- **Definition of Ready Gate:** Blocked on `S2-PB06-INT-01` (`DEC-06..08,27,28,31,32`) & `S2-PB06-FE-01`.
- **Definition of Done:** `tsc`, `vitest`, `vite build` pass; peer reviewed & merged.

#### `S2-PB08-FE-01` — Build Catalog Listing, Search & Category Filter Pages (CAT-P01, CAT-P07)
- **Unique Task ID:** `S2-PB08-FE-01`
- **Task Title:** Build Catalog Listing, Search & Category Filter Pages (CAT-P01, CAT-P07)
- **Parent Product Backlog ID:** `PB08`
- **Assigned Sprint:** Sprint 2
- **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi`
- **Contract / Operation Refs:** `OP-CAT-01`, `OP-CAT-02` (`CAT-P01`, `CAT-P07`)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S1-PB01-INFRA-01`, `S2-PB06-INT-01`
- **Technical Description:** Build public storefront catalog (`CAT-P01`/`CAT-P07`), reusable `ProductCard` ("Fixed Price" vs "Starting Price"), URL-synced title search & category filter bar, and pagination (`DEC-27`).
- **Exact Scope of Work:**
  - Sync search + category dropdown (`OP-CAT-01`) + page query via React Router `useSearchParams` calling `OP-CAT-02`; render `ProductCard`, skeletons, `EmptyState` w/ reset, error retry, responsive grid (`NFR-12`).
  - **Exclusions:** Zero description full-text/price-range/similar-product widgets (`07-catalog-spec` §5, `project-scope.md`).
- **Expected Deliverable:** Catalog listing/search pages, `ProductCard`, and Vitest + RTL tests.
- **Test Plan & Acceptance Criteria:**
  1. Combined title search + category filter updates URL params and displays intersecting results (`AC-09`).
  2. Cards distinguish `DIRECT` ("Fixed Price") vs `AUCTION` ("Starting Price") and `DEC-05` closed badge; RTL tests pass.
- **Definition of Ready Gate:** Blocked on `S2-PB06-INT-01` (`DEC-05,15,16,20,24,27,28,31,32`) & `S1-PB01-INFRA-01`.
- **Definition of Done:** Responsive layout checked; `tsc`, `vitest`, `vite build` green; PR merged.

#### `S2-PB09-FE-01` — Build Product Detail Page (CAT-P02) with Price Labels & Transaction Action Slots
- **Unique Task ID:** `S2-PB09-FE-01`
- **Task Title:** Build Product Detail Page (CAT-P02) with Price Labels & Transaction Action Slots
- **Parent Product Backlog ID:** `PB09`
- **Assigned Sprint:** Sprint 2
- **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi`
- **Contract / Operation Refs:** `OP-CAT-05` (`CAT-P02`)
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S2-PB08-FE-01`
- **Technical Description:** Build `CAT-P02` / `ProductDetailSection` rendering product details, safe seller info (`DEC-26`), server capability CTAs (`Guest`/`Owner`/`Buyer`/`Unavailable` without false `"Sold"` labels per `BR-14`), and Sprint 3 `AUC-P01`/`AUC-P02` slot.
- **Exact Scope of Work:**
  - Consume `OP-CAT-05`: render fallback image, description, price label (`Fixed` vs `Starting`), category, safe seller summary, unavailable distinction (`BR-14`), Guest login CTA (`ACC-P02` zero auto-buy), Owner Manage link, Buyer Purchase slot (`S3-PB10-FE-01`), and Auction slot (`S3-PB11-FE-01`).
  - **Exclusions:** No live `OP-ORD-01` buy or `OP-AUC-02` bid submission yet (Sprint 3); zero live countdown timers (`project-scope.md`).
- **Expected Deliverable:** `CAT-P02` / `ProductDetailSection` + Vitest + RTL tests.
- **Test Plan & Acceptance Criteria:**
  1. Guest, Owner, Buyer, Closed, and 404 states render accurate labels & CTAs without implying online payment or false sale (`BR-14`, `11` §4).
  2. Vitest + RTL tests cover all 5 states cleanly.
- **Definition of Ready Gate:** Blocked on `S2-PB06-INT-01` (`DEC-05,14,16,20,26,28,31,32`) & `S2-PB08-FE-01`.
- **Definition of Done:** `tsc`, `vitest`, `vite build` pass; matches Figma tokens; PR merged.

---

### Group B — Sana Salimi (`sanichi`) *(Backend DRI)* & Independent Testing (`rhmti01`)

#### `S2-PB05-BE-01` — Harden CategoryAdmin Permissions, Public Categories Read Endpoint & Tests
- **Unique Task ID:** `S2-PB05-BE-01`
- **Task Title:** Harden CategoryAdmin Permissions, Public Categories Read Endpoint & Tests
- **Parent Product Backlog ID:** `PB05`
- **Assigned Sprint:** Sprint 2
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** `OP-CAT-01` *(GET Public)* + `/admin/` `NO-HTTP-API` *(Admin CRUD)*
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `2` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S1-PB01-INT-01`
- **Technical Description:** Audit existing `CategoryAdmin` without duplicating it, add public read-only `GET` Categories endpoint (`OP-CAT-01`), and test Admin CRUD permissions + `SET_NULL` product preservation (`BR-10`).
- **Exact Scope of Work:**
  - Verify `CategoryAdmin` (`backend/apps/catalog/admin.py`) enforces staff permission (`BR-06`), unicode `slug` uniqueness & `DEC-24` rules preserving `/admin/` `DjangoTemplates`.
  - Implement public `GET` JSON View (`OP-CAT-01`) ordered by `Category.name`.
  - **Exclusions:** Zero public POST/PUT/DELETE category endpoints (`FR-07`); zero duplicate `CategoryAdmin`.
- **Expected Deliverable:** `OP-CAT-01` View + route + Admin permission/integrity tests.
- **Test Plan & Acceptance Criteria:**
  1. Staff Admin CRUD works and non-staff users are denied (`AC-24`); deleting a `Category` leaves `Product` rows intact with `category=None` (`BR-10`).
  2. `OP-CAT-01` returns deterministic ordered JSON cleanly without auth.
- **Definition of Ready Gate:** Blocked on `S1-PB01-INT-01` & `DEC-17,24,28,31,32`.
- **Definition of Done:** `PostgreSQL Backend Checks` CI green; `34` Phase 1 baseline + `2` `MCR-001` (`36` total) migrations unchanged; PR merged.

#### `S2-PB06-BE-01` — Implement Product Creation Form, Multipart Image Upload & Seller Auth View
- **Unique Task ID:** `S2-PB06-BE-01`
- **Task Title:** Implement Product Creation Form, Multipart Image Upload & Seller Auth View
- **Parent Product Backlog ID:** `PB06`
- **Assigned Sprint:** Sprint 2
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** `OP-CAT-03` *(DIRECT + `C1` AUCTION guard)*
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S1-PB02-BE-02`, `S1-PB02-BE-03`, `S2-PB05-BE-01`, `S2-PB06-INT-01`
- **Technical Description:** Build `catalog` `ProductCreateForm` (`ModelForm`) and CSRF-protected `POST` View (`OP-CAT-03`) handling `multipart/form-data` images, server `seller = request.user` (`BR-03`), and `BR-22` guard until Sprint 3 `PB11` activates atomic `AUCTION` creation.
- **Exact Scope of Work:**
  - Validate `title`, `description`, `price > 0` (`DEC-20`), optional `category` FK, optional `image` (Pillow/`DEC-13` under `backend/media/products/%Y/%m/`), and `sale_type`.
  - Always set `seller = request.user` & `is_available = True` server-side; block orphan `Product(AUCTION)` without `Auction` (`OQ-PM-01` / `BR-22`).
  - **Exclusions:** Zero full `C1` Auction time persistence until `S3-PB11-BE-01` (`PB11`).
- **Expected Deliverable:** `ProductCreateForm`, `OP-CAT-03` View, media helper, and unit tests.
- **Test Plan & Acceptance Criteria:**
  1. Authenticated seller creates valid `DIRECT` product w/ or w/o image/category (`AC-06`); zero `Auction` row created.
  2. Unauth, bad CSRF, injected `seller`, bad image, or `price <= 0` rejects safely with zero partial DB state.
- **Definition of Ready Gate:** Blocked on `S2-PB06-INT-01` (`DEC-13,20,28,31..33`, `OQ-PM-01`), `S1-PB02-BE-02`, and `S1-PB02-BE-03`.
- **Definition of Done:** Backend PostgreSQL CI green; zero `models.py` changes; PR merged.

#### `S2-PB07-BE-01` — Implement Seller My-Products List & Immutability-Enforced Edit API (CAT-07,08)
- **Unique Task ID:** `S2-PB07-BE-01`
- **Task Title:** Implement Seller My-Products List & Immutability-Enforced Edit API (CAT-07,08)
- **Parent Product Backlog ID:** `PB07`
- **Assigned Sprint:** Sprint 2
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** `OP-CAT-04`, `OP-CAT-06`
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S2-PB06-BE-01`
- **Technical Description:** Build authenticated `OP-CAT-04` (`My Products`) and ownership/transaction-guarded `OP-CAT-06` (`Edit Product`) Views using `select_for_update()` + `full_clean()` to enforce `BR-11`/`BR-12` and `DEC-06..08`.
- **Exact Scope of Work:**
  - Filter `OP-CAT-04` strictly by `seller_id == request.user.id` (`DEC-27` pagination).
  - Lock `Product` inside `transaction.atomic()` on `OP-CAT-06`, enforce `product.seller_id == request.user.id` (`PERMISSION_DENIED`), bind `ProductUpdateForm` (`DEC-07/08`), run `full_clean()` (`BR-11/12`), and return editability flags (`DEC-06` delete only if approved).
  - **Exclusions:** Zero staff/admin override routes in public API (`DEC-17` stays `/admin/`).
- **Expected Deliverable:** `OP-CAT-04` & `OP-CAT-06` Views, `ProductUpdateForm`, URL patterns, and unit tests.
- **Test Plan & Acceptance Criteria:**
  1. Non-owner gets `PERMISSION_DENIED` without data exposure or write (`CAT-T08`).
  2. Attempting `sale_type`/`price`/`seller` change when `Order`/`Auction`/`Bid` exist returns `FIELD_INVALID` with zero DB mutation (`BR-11`, `BR-12`, `CAT-T09`, `CAT-T10`).
- **Definition of Ready Gate:** Blocked on `S2-PB06-INT-01` (`DEC-06..08,13,14,20,27,31..33`) and `S2-PB06-BE-01`.
- **Definition of Done:** PostgreSQL CI tests green; peer reviewed & merged.

#### `S2-PB08-BE-01` — Implement Public Product Listing, Title Search, Category Filter & Pagination API
- **Unique Task ID:** `S2-PB08-BE-01`
- **Task Title:** Implement Public Product Listing, Title Search, Category Filter & Pagination API
- **Parent Product Backlog ID:** `PB08`
- **Assigned Sprint:** Sprint 2
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** `OP-CAT-02`
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S2-PB05-BE-01`, `S2-PB06-INT-01`
- **Technical Description:** Build public `GET` catalog View (`OP-CAT-02`) with `select_related` query optimization, `DEC-05` availability filtering, combined case-insensitive title search + category filter (`AC-09`), pagination (`DEC-27`), and zero PII leakage (`DEC-26`).
- **Exact Scope of Work:**
  - `Product.objects.select_related('category', 'seller')`, availability filter (`DEC-05`), `title__icontains` + category `slug`/`id` (`DEC-24`), pagination (`DEC-27`), nullable `auction_summary` slot (`INT-04`).
  - **Exclusions:** Zero email/phone leak (`BR-05`), zero description search or similar-item recommendation queries.
- **Expected Deliverable:** `OP-CAT-02` View, public product card DTO serializer, URL route, and query tests.
- **Test Plan & Acceptance Criteria:**
  1. Combined title search & category filter returns exact intersection cleanly (`AC-09`, `CAT-T05`).
  2. Public payload contains zero private user PII (`email`/`phone_number`) and stays constant query count (`assertNumQueries`, `NFR-01`).
- **Definition of Ready Gate:** Blocked on `S2-PB06-INT-01` (`DEC-05,16,20,24,26,27,28,31,32`) and `S2-PB05-BE-01`.
- **Definition of Done:** PostgreSQL CI green; peer reviewed & merged.

#### `S2-PB09-BE-01` — Implement Product Detail JSON API with Safe Seller DTO & Action Flags
- **Unique Task ID:** `S2-PB09-BE-01`
- **Task Title:** Implement Product Detail JSON API with Safe Seller DTO & Action Flags
- **Parent Product Backlog ID:** `PB09`
- **Assigned Sprint:** Sprint 2
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** `OP-CAT-05`
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `2` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S2-PB06-BE-01`, `S2-PB08-BE-01`
- **Technical Description:** Build `GET` product detail View (`OP-CAT-05`) returning full product info, permitted seller display (`DEC-26`), viewer capability flags (`is_owner`, `can_direct_purchase`, `can_edit`, `can_bid`), and `INT-04` nullable auction slot.
- **Exact Scope of Work:**
  - `select_related('category', 'seller', 'auction')`, `RESOURCE_NOT_FOUND` JSON for missing/disallowed items (`DEC-05`), server-evaluated capability flags, and `auction: null` placeholder wired in `S3-PB11-BE-01`.
  - **Exclusions:** Zero write mutations on `GET`; zero private contact leak (`DEC-26`).
- **Expected Deliverable:** `OP-CAT-05` View, detail DTO serializer, URL route, and unit tests.
- **Test Plan & Acceptance Criteria:**
  1. Missing product returns safe `RESOURCE_NOT_FOUND` JSON envelope.
  2. Owner receives `is_owner=true, can_direct_purchase=false`; non-owner receives accurate flags with zero PII leak.
- **Definition of Ready Gate:** Blocked on `S2-PB06-INT-01`, `S2-PB06-BE-01`, and `S2-PB08-BE-01`.
- **Definition of Done:** PostgreSQL CI green; zero DB edits; PR merged.

#### `S2-PB09-TEST-01` — Implement Backend Catalog API, Multipart Upload & AC-06/09 Verification Suite
- **Unique Task ID:** `S2-PB09-TEST-01`
- **Task Title:** Implement Backend Catalog API, Multipart Upload & AC-06/09 Verification Suite
- **Parent Product Backlog ID:** `PB09`
- **Assigned Sprint:** Sprint 2
- **Workstream:** Testing
- **Responsible Person:** Abolfazl Rahmati (`rhmti01`) *(Independent Tester for Sana's Backend implementation)*
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** `OP-CAT-01`–`OP-CAT-06`
- **Status:** `Blocked (Open DEC)`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S2-PB05-BE-01`, `S2-PB06-BE-01`, `S2-PB07-BE-01`, `S2-PB08-BE-01`, `S2-PB09-BE-01`
- **Technical Description:** Consolidate PostgreSQL `catalog` integration & security tests validating `AC-06`, `AC-09`, `PB07` immutability rules, isolated temp `MEDIA_ROOT` uploads, `OP-CAT-01` Admin controls, and `assertNumQueries`.
- **Exact Scope of Work:**
  - Cover `CAT-T01`, `CAT-T04`–`CAT-T12`, temp `override_settings(MEDIA_ROOT=...)` cleanup, non-owner 403/denial, and `47` baseline preservation (`7` existing `catalog` tests).
  - **Exclusions:** Browser Playwright E2E (`S4-PB16-TEST-01`) and `AUCTION` `C1` creation (`S3-PB12-TEST-01`).
- **Expected Deliverable:** `catalog` PostgreSQL API & multipart test suite running in CI.
- **Test Plan & Acceptance Criteria:**
  1. `AC-06`, `AC-09`, `PB07` edit locks, and `PB05` Admin CRUD assertions 100% pass on PostgreSQL 17.
  2. Temporary uploaded images never pollute tracked repo or `backend/media/`.
- **Definition of Ready Gate:** Blocked on Sprint 2 `DEC-*` gates and upstream `S2-PB05..09-BE-01`.
- **Definition of Done:** `PostgreSQL Backend Checks` CI green (`--verbosity 2`, zero skipped assertions); PR merged.

---

## 4. Sprint 2 Dependencies, Risks & Checkpoints

- **Inbound Dependencies:** Relies on Sprint 1 `S1-PB01-INFRA-01`, `S1-PB01-INT-01`, `S1-PB02-BE-02`, `S1-PB02-BE-03`, and `S1-PB02-FE-01`.
- **Outbound Sprint Dependencies:** `S2-PB06-BE-01/FE-01`, `S2-PB07-FE-01`, and `S2-PB09-BE-01/FE-01` unlock Sprint 3 `PB10` (Direct Purchase) and `PB11` (Auction Config).
- **Sprint 2 Risks:**
  - **OVERLOADED SPRINT (`5` PBs, `31` pts):** Five full catalog PBs (`13` `Sana Salimi` Backend pts + `18` `Abolfazl` Frontend/Integration/Testing pts) leave zero buffer if `S2-PB06-INT-01` slips past Day 2.
  - **Sprint 2 ↔ Sprint 3 Auction Coupling (`OQ-PM-01`):** Rejecting orphan `Product(AUCTION)` creation in Sprint 2 preserves DB integrity until `S3-PB11-BE-01` lands.
- **Review Checkpoints:**
  - *Day 2:* `S2-PB06-INT-01` OpenAPI Catalog schema locked; `S2-PB05-BE-01` reviewed.
  - *Sprint 2 Closeout (`GATE-CAT` Direct baseline):* Category Admin `/admin/`, `DIRECT` Create (w/ & w/o image), Search/Filter, My Products/Edit locks, Detail view, and `AC-06`/`AC-09` CI evidence.
