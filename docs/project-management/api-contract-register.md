# API Contract Register, OpenAPI 3.1 Architecture & Readiness Matrix

**Authoritative Baseline Specs:** [ADR-001](../adr/ADR-001-monorepo-react-django-architecture.md), [02-business-rules.md](../phase2/02-business-rules.md), [03-roles-permissions.md](../phase2/03-roles-permissions.md), [04-open-decisions.md](../phase2/04-open-decisions.md), [10-cross-app-contracts.md](../phase2/10-cross-app-contracts.md), [11-pages-forms-routes.md](../phase2/11-pages-forms-routes.md), [12-validation-errors.md](../phase2/12-validation-errors.md)
**Audit Baseline Commit:** `5d1003f` (`feat/p2-03b2-core-agent-kit-impl`)
**Overall HTTP Contract Readiness Verdict:** **`BLOCKED`** — Zero HTTP API routes (`backend/config/urls.py` exposes `/admin/` only), Forms, Services, `frontend/` files, or approved Layer 2 JSON contracts exist, and **5 global transport/format decisions (`DEC-14`, `DEC-28`, `DEC-31`, `DEC-32`, `DEC-33`) + 29 domain decisions remain `OPEN`**.

---

## 1. Contract Source of Truth (SSoT) & OpenAPI 3.1 Evaluation

### 1.1. Audit of Existing Phase 2 Docs
- [10-cross-app-contracts.md](../phase2/10-cross-app-contracts.md), [11-pages-forms-routes.md](../phase2/11-pages-forms-routes.md), and [12-validation-errors.md](../phase2/12-validation-errors.md) are **logical `DRAFT` specifications** defining roles, `C1`–`C4` transactions, `INT-01`–`INT-09` boundaries, conceptual error vocabularies (`AUTH_REQUIRED`, `BID_TOO_LOW`, etc.), and server authority invariants.
- They explicitly **forbid** guessing endpoint paths, HTTP status codes, JSON envelopes, pagination formats, datetime string formats, or CORS/CSRF proxy topology until Layer 2 decisions (`DEC-14`, `DEC-16`, `DEC-27`, `DEC-28`, `DEC-31`, `DEC-32`, `DEC-33`, `DEC-35`) are closed.

### 1.2. OpenAPI 3.1 Evaluation & Approval (`DEC-36: APPROVED`)
| Criterion | Evaluation / Status | Compatibility & Constraint Check |
|---|---|---|
| **Pure Django + No DRF (`ADR-001`)** | **COMPATIBLE** | Static specification at [docs/contracts/openapi.yaml](../contracts/openapi.yaml) introduces **zero Django REST Framework (`DRF`), `drf-spectacular`, or runtime schema-generator dependencies** inside `backend/requirements.txt` or `frontend/package.json`. |
| **Native Session + CSRF Support** | **COMPATIBLE** | Once `DEC-33` approves exact cookie/header names and origin topology, OpenAPI 3.1 `components.securitySchemes` models Session + CSRF cleanly without guessing details prematurely. |
| **JSON + `multipart/form-data`** | **COMPATIBLE** | Models JSON payloads alongside multipart image uploads (`OP-CAT-03` / `OP-CAT-06`) once `DEC-13`/`DEC-31` close. |
| **Nullable & Polymorphic Shapes** | **COMPATIBLE** | Native JSON Schema 2020-12 models nullable optional fields (`image?`, `category?`, `phone_number?`, `finalized_at?`, `winning_bid?`) and `DIRECT` vs `AUCTION` shapes (`oneOf`). |
| **No Competing Contract SSoT** | **ENFORCED** | Maintain **exact split ownership**: [10-cross-app-contracts.md](../phase2/10-cross-app-contracts.md) owns **transactional mechanics, locking (`select_for_update`), & internal domain rules (`C1`–`C4`, `ORD-07`)** (zero HTTP schemas duplicated there); [docs/contracts/openapi.yaml](../contracts/openapi.yaml) owns **exact HTTP endpoints, headers, schemas, HTTP status codes, and JSON envelopes** once `DEC-*` gates close. |
| **Decision Gate Status** | **`DEC-36: APPROVED`** | Project Lead approved static OpenAPI 3.1 at [docs/contracts/openapi.yaml](../contracts/openapi.yaml) as canonical HTTP contract SSoT. Initialized minimal valid scaffold (`paths: {}`) with **zero invented endpoints, servers, security schemes, envelopes, DTOs, or status codes**. |

### 1.3. Canonical OpenAPI 3.1 Scaffold (`docs/contracts/openapi.yaml`)
The repository now holds the minimal approved OpenAPI 3.1 scaffold (`openapi: 3.1.0`, `info`, `paths: {}`). Per `DEC-36`, actual `servers`, `components.securitySchemes`, `components.schemas`, and `paths` entries MUST only be populated after their corresponding `DEC-*` gates (`DEC-14, 28, 31, 32, 33` + domain `DEC`s) receive explicit Project Lead approval.

---

## 2. Global HTTP & Auth Contract Readiness (`BLOCKED`)

Before **any** operation in `PB01`–`PB15` can enter `Ready`, these 5 shared HTTP contracts must close under `S1-PB01-INT-01`:
1. **`DEC-32` (URL Routing & Slash Policy):** Root API prefix (e.g., `/api/` vs `/api/v1/`), trailing slash enforcement (`APPEND_SLASH` impact on `POST`/`PATCH` Fetch), zero collision with `/admin/` and `/media/`.
2. **`DEC-31` (JsonResponse Envelopes):** Exact success payload shape, paginated list wrapper (`DEC-27`), and standardized Django Form `errors.get_json_data()` error mapping.
3. **`DEC-14` (HTTP Status Matrix):** Exact HTTP status codes for `AUTH_REQUIRED`, `AUTH_INVALID`, `PERMISSION_DENIED`, `RESOURCE_NOT_FOUND`, `FIELD_INVALID`, `DUPLICATE_VALUE`, `OWN_PRODUCT`, `SALE_TYPE_MISMATCH`, `PRODUCT_UNAVAILABLE`, `AUCTION_*`, `BID_TOO_LOW`, `CONCURRENT_CONFLICT`, and `DATABASE_FAILURE`.
4. **`DEC-33` (Session Cookie, CSRF & Dev Origin Topology):** Vite dev proxy vs CORS/`CSRF_TRUSTED_ORIGINS`, initial CSRF bootstrap, `SameSite`/`HttpOnly` attributes, and post-login CSRF rotation.
5. **`DEC-16` & `DEC-20` (Shared Representation Formats):** Timezone-aware `Asia/Tehran` ISO-8601 datetime strings on the wire (`DEC-16`) + currency `Decimal(12,2)` Toman string vs whole-integer validation (`DEC-20`).

---

## 3. Sixteen-PB API Contract Readiness Matrix

| PB | Sprint | HTTP API Required? | Operation IDs | Contract Status | Primary Blocking Decisions | Frontend Pages (`11-pages`) |
|---|---|---|---|---|---|---|
| `PB01` | Sprint 1 | **Yes** | `OP-ACC-01`, `OP-ACC-02` | `BLOCKED` | `DEC-02, 14, 21, 22, 28, 31, 32, 33` | `ROOT-P01` (`DEC-15`), `ACC-P01` |
| `PB02` | Sprint 1 | **Yes** | `OP-ACC-01`, `OP-ACC-03` | `BLOCKED` | `DEC-01, 14, 28, 31, 32, 33` | `ACC-P02` |
| `PB03` | Sprint 1 | **Yes** | `OP-ACC-04` | `BLOCKED` | `DEC-14, 28, 31, 32, 33` | `ACC-P05` (Header Action) |
| `PB04` | Sprint 1 | **Yes** | `OP-ACC-05`, `OP-ACC-06` | `BLOCKED` | `DEC-03, 04, 14, 21, 22, 28, 31, 32, 33` | `ACC-P03`, `ACC-P04` |
| `PB05` | Sprint 2 | **Partial (`GET` Public Only; Write via `/admin/`)** | `OP-CAT-01` *(Admin CRUD: `NO-HTTP-API`)* | `BLOCKED` | `DEC-17, 24, 28, 31, 32` | `CAT-P06` (`/admin/`), dropdown in `CAT-P01/P03` |
| `PB06` | Sprint 2 | **Yes** | `OP-CAT-03` *(shares `C1` hook w/ `OP-AUC-01`)* | `BLOCKED` | `DEC-09, 13, 14, 16, 20, 28, 31, 32, 33` + `OQ-PM-01` | `CAT-P03` |
| `PB07` | Sprint 2 | **Yes** | `OP-CAT-04`, `OP-CAT-06` | `BLOCKED` | `DEC-06, 07, 08, 13, 14, 16, 20, 27, 28, 31, 32, 33` | `CAT-P05`, `CAT-P04` |
| `PB08` | Sprint 2 | **Yes** | `OP-CAT-02` *(consumes `OP-CAT-01`)* | `BLOCKED` | `DEC-05, 16, 20, 24, 26, 27, 28, 31, 32` | `CAT-P01`, `CAT-P07` |
| `PB09` | Sprint 2 | **Yes** | `OP-CAT-05` *(receives `INT-04` slot)* | `BLOCKED` | `DEC-05, 10, 12, 14, 16, 20, 26, 28, 31, 32` | `CAT-P02` |
| `PB10` | Sprint 3 | **Yes** | `OP-ORD-01` | `BLOCKED` | `DEC-11, 14, 20, 28, 31, 32, 33, 35` | `ORD-P01` |
| `PB11` | Sprint 3 | **Yes (Shared in `OP-CAT-03/05/06`)** | `OP-AUC-01` *(embeds into `C1` / `INT-04`)* | `BLOCKED` | `DEC-08, 09, 14, 16, 20, 28, 31, 32, 33` + `OQ-PM-01` | `CAT-P03/P04`, `AUC-P01` (in `CAT-P02`) |
| `PB12` | Sprint 3 | **Yes** | `OP-AUC-02` | `BLOCKED` | `DEC-14, 16, 20, 23, 28, 31, 32, 33` | `AUC-P02` (in `CAT-P02`) |
| `PB13` | Sprint 3 | **Yes** | `OP-AUC-03`, `OP-AUC-04` | `BLOCKED` | `DEC-10, 14, 16, 20, 23, 25, 27, 28, 31, 32` + `CON-03` | `AUC-P03`, `AUC-P04` |
| `PB14` | Sprint 4 | **`NO-HTTP-API` (Server-Internal Only)** | *Internal `C4` & `ORD-07` (`AUC-10` Scheduler); Read via `OP-AUC-05`* | `BLOCKED` | `DEC-12, 18, 23, 30` + `AUD-06` *(Zero React trigger allowed)* | *None for execution* (`AUC-P05` read via `PB15`) |
| `PB15` | Sprint 4 | **Yes** | `OP-ORD-02`, `OP-ORD-03`, `OP-ORD-04`, `OP-AUC-05` | `BLOCKED` | `DEC-12, 14, 16, 20, 26, 27, 28, 31, 32` | `ORD-P02`, `ORD-P03`, `ORD-P04`, `AUC-P05` |
| `PB16` | Sprint 4 | **`NO-HTTP-API` (Django Admin `/admin/` Only)** | *N/A (`CustomUserAdmin`..`OrderAdmin` in `DjangoTemplates`)* | `BLOCKED` | `DEC-17, 19` + `AC-24` *(ModelAdmins already exist)* | `/admin/` (`DjangoTemplates` — outside React SPA) |

---

## 4. Detailed Backend HTTP API Specifications (`OP-ACC`, `OP-CAT`, `OP-ORD`, `OP-AUC`)

> **Zero-Invention Rule:** Any attribute marked `BLOCKED: DEC-*` MUST NOT be guessed or coded until resolved in `04-open-decisions.md` and locked in `openapi.yaml`. Currency across all financial fields uses `DecimalField(12,2)` (Toman, exact decimal/int policy `DEC-20`). Timestamps use PostgreSQL `TIME_ZONE='Asia/Tehran'`, `USE_TZ=True` (`DEC-16`).

### 4.1. `accounts` Operations (`PB01`–`PB04` — Sprint 1)

| Spec Dimension | `OP-ACC-01` (Bootstrap / Session Status) | `OP-ACC-02` (Register `PB01`) | `OP-ACC-03` (Login `PB02`) | `OP-ACC-04` (Logout `PB03`) | `OP-ACC-05` (Profile Read `PB04`) | `OP-ACC-06` (Profile Update `PB04`) |
|---|---|---|---|---|---|---|
| **Method & Path** | `GET` / `BLOCKED: DEC-28,32` | `POST` / `BLOCKED: DEC-28,32` | `POST` / `BLOCKED: DEC-28,32` | `POST` *(reject `GET`)* / `BLOCKED: DEC-28,32` | `GET` / `BLOCKED: DEC-28,32` | `PATCH` or `POST` / `BLOCKED: DEC-28,32` |
| **Auth & Permissions** | Public (`AllowAny`); reads active `request.user` | Guest only (policy `DEC-02/28`); CSRF required | Guest / Unauthenticated; CSRF required | Authenticated `is_active=True` + CSRF required | Authenticated `request.user` only (`BR-05`) | Authenticated `request.user` only + CSRF (`AC-05`) |
| **Request Headers** | Cookie (`sessionid` if present), `Accept: application/json` | `Content-Type: application/json`, `X-CSRFToken`, Cookie | `Content-Type: application/json`, `X-CSRFToken`, Cookie | `X-CSRFToken`, Cookie (`sessionid`) | Cookie (`sessionid`), `Accept: application/json` | `Content-Type: application/json`, `X-CSRFToken`, Cookie |
| **Request Schema & Nullability** | None | **Req:** `username` (str), `email` (email), `password` (str), `confirm_password` (str)<br>**Opt/Null:** `phone_number` (str `<=15`, `null` per `DEC-22`); `first_name`/`last_name` `BLOCKED: DEC-03` | **Req:** `credential` (`username` vs email: `BLOCKED: DEC-01`), `password` (str) | Empty body `{}` *(never accepts user_id)* | None *(ignores query/URL user_id)* | Allowed editable whitelist **`BLOCKED: DEC-03`** (`first_name`, `last_name`, `phone_number?`); `DEC-04` password change separate |
| **Response Schema (`2xx`)** | `{authenticated: bool, user: SafeUser \| null}` (`BLOCKED: DEC-31`) | Created `SafeUser` (`id`, `username`, `email`, `phone_number?`, `first_name`, `last_name`); `DEC-02` login state | `SafeUser` + active session cookie + rotated CSRF (`DEC-33`) | Logout confirmation (`BLOCKED: DEC-31`) | `SafeUser` (`date_joined` per `06`) — never password hash | Updated `SafeUser` (`BLOCKED: DEC-31`) |
| **HTTP Statuses & App Errors** | `BLOCKED: DEC-14` (`200`) | `BLOCKED: DEC-14`; `FIELD_INVALID`, `DUPLICATE_VALUE`, `PERMISSION_DENIED` (CSRF), `DATABASE_FAILURE` | `BLOCKED: DEC-14`; `AUTH_INVALID` (neutral), `FIELD_INVALID`, `PERMISSION_DENIED` (CSRF) | `BLOCKED: DEC-14`; `AUTH_REQUIRED`, `PERMISSION_DENIED` (CSRF) | `BLOCKED: DEC-14`; `AUTH_REQUIRED` (JSON, never HTTP 302 HTML!) | `BLOCKED: DEC-14`; `AUTH_REQUIRED`, `PERMISSION_DENIED`, `FIELD_INVALID`, `DUPLICATE_VALUE` |
| **Validation Structure** | N/A | Django Form (`AUTH_PASSWORD_VALIDATORS`, email norm `DEC-21`, blank phone `DEC-22`); `errors.get_json_data()` (`DEC-31`) | Django `AuthenticationForm`; never reveals account existence | Method `POST` + CSRF check only | Server checks `request.user.is_authenticated` | Django `ModelForm` strictly blocking `is_staff`, `is_superuser`, `is_active`, `groups`, `user_permissions` |
| **Side Effects, Tx & Concurrency** | Sets/ensures CSRF token cookie (`DEC-33`) | Inserts 1 `accounts.User` with hashed password; atomic catch of unique `IntegrityError` | Calls `login()`, creates DB session, rotates CSRF token (`rotate_token`) | Calls `logout()`, flushes server session; zero impact on User/Order/Bid rows | Read-only | Updates `request.user` atomically; handles unique phone race |
| **Business Rules & Tests** | `10` §4, `DEC-33`; Test CSRF cookie & JSON auth boundary | `FR-01,03`, `CON-02`, `DEC-21,22`; `AC-01`, `AC-02`, `ACC-T01..05,11` | `FR-02`, `BR-01`; `AC-03`, `AC-04`, `ACC-T06,07`, CSRF rotation test | `PB03`, `BR-05`; `ACC-T08`, `GET` reject, post-logout `AUTH_REQUIRED` | `PB04`, `BR-05`; unauth returns JSON `AUTH_REQUIRED` | `PB04`, `BR-05`; `AC-05`, `ACC-T09,10`, privilege-escalation reject |

---

### 4.2. `catalog` Operations (`PB05`–`PB09` — Sprint 2, plus `C1` Hook for Sprint 3 `PB11`)

| Spec Dimension | `OP-CAT-01` (List Categories `PB05`) | `OP-CAT-02` (List/Search/Filter `PB08`) | `OP-CAT-03` (Create Product `PB06` + `C1` `PB11`) | `OP-CAT-04` (My Products `PB07`) | `OP-CAT-05` (Product Detail `PB09` + `INT-04`) | `OP-CAT-06` (Edit/Delete Product `PB07`) |
|---|---|---|---|---|---|---|
| **Method & Path** | `GET` / `BLOCKED: DEC-28,32` *(Admin CRUD = `/admin/` `NO-HTTP-API`)* | `GET` / `BLOCKED: DEC-28,32` | `POST` / `BLOCKED: DEC-28,32` | `GET` / `BLOCKED: DEC-28,32` | `GET` / `BLOCKED: DEC-28,32` | `PATCH`/`POST` (+`DELETE` if `DEC-06`) / `BLOCKED: DEC-28,32` |
| **Auth & Permissions** | Public (`AllowAny`) | Public (`AllowAny`); closed product rule `DEC-05` | Authenticated `request.user` (`seller = request.user` `BR-03`) + CSRF | Authenticated; `seller_id == request.user.id` | Public (or closed gate `DEC-05`); capabilities reflect `request.user` | Authenticated Owner (`product.seller_id == request.user.id`) + CSRF |
| **Request Headers** | `Accept: application/json` | `Accept: application/json` | `multipart/form-data` (if `image`) or `application/json`; `X-CSRFToken`, Cookie | Cookie (`sessionid`) | Cookie (optional) | `multipart/form-data` or `application/json`; `X-CSRFToken`, Cookie |
| **Request Schema & Nullability** | None | Query params: `search` (title str?), `category` (slug/id? `DEC-24`), `page` (`DEC-27`) | **Req:** `title` (`<=200`), `description`, `price` (`Decimal(12,2) > 0`, `DEC-20`), `sale_type` (`DIRECT\|AUCTION`), `start_at`/`end_at` (req if `AUCTION`: `PB11`/`C1`)<br>**Opt/Null:** `category` (`int\|null`), `image` (`file\|null`, `DEC-13`) | Query: `page` (`DEC-27`) | Path ID (`product_id`) | Partial editable fields (`BLOCKED: DEC-06,07,08`) locked against `BR-11,12,31` |
| **Response Schema (`2xx`)** | `[{id, name, slug}]` (`BLOCKED: DEC-24,31`) | Paginated list (`DEC-27`) of public cards (`id, title, price, image_url?, category?, sale_type, is_available, auction_summary?` (`INT-04`)) | Created product DTO + optional `auction` DTO (`C1`, zero `highest_bid` field) | Seller's own product DTO list + edit lock flags | Detail DTO + safe seller (`DEC-26`) + viewer flags (`is_owner`, `can_direct_purchase`, `can_edit`, `can_bid`) + nullable `auction` (`INT-04`) | Updated Product DTO (`BLOCKED: DEC-31`) |
| **Pagination & Filtering** | Ordered by `Category.name` | Combined title `icontains` + Category filter (`FR-08`, `AC-09`) + sort/page (`DEC-27`) | N/A | Filtered strictly by `seller_id == request.user.id`; `-created_at` default | N/A | N/A |
| **Side Effects, Tx & Locks** | Read-only | Read-only (`select_related('category','seller')` for `NFR-01`) | `transaction.atomic()` for `Product` or `Product(AUCTION)+Auction` (`C1`, `BR-22`); writes `backend/media/products/%Y/%m/` | Read-only | Computes `MAX(Bid.amount)` & 5 logical states dynamically (`BR-29`) | `transaction.atomic()` + row `select_for_update()` re-checking `Order`/`Bid`/`Auction` locks + `full_clean()` before `save()` |
| **Business Rules & Tests** | `FR-07`, `BR-06,10`; `AC-24` (Admin), `CAT-T11` | `FR-08`, `DEC-05,24,27`; `AC-09`, `CAT-T05`, zero seller PII leak | `FR-04..06`, `BR-03,07..10,22`; `AC-06,07,08`, `CAT-T01..04`, Pillow check | `PB07`, `BR-05`; `CAT-T07` | `FR-09`, `BR-09,14`; `CAT-T06,12`, never label closed no-winner as Sold | `PB07`, `BR-11,12,15,31`; `CAT-T08..10` (`403` non-owner, lock tests) |

---

### 4.3. `orders` Operations (`PB10` Direct Purchase — Sprint 3 & `PB15` History — Sprint 4)

*(Note: `ORD-07` for `Order(AUCTION)` creation is strictly an **internal backend service contract** consumed by `PB14` Finalize `C4`, with **`NO-HTTP-API`**.)*

| Spec Dimension | `OP-ORD-01` (Direct Purchase `PB10`, `C2`) | `OP-ORD-02` (My Purchases `PB15`) | `OP-ORD-03` (My Sales `PB15`) | `OP-ORD-04` (Order Detail `PB15`) |
|---|---|---|---|---|
| **Method & Path** | `POST` / `BLOCKED: DEC-11,28,32` | `GET` / `BLOCKED: DEC-28,32` | `GET` / `BLOCKED: DEC-28,32` | `GET` / `BLOCKED: DEC-28,32` |
| **Auth & Permissions** | Authenticated active user, `buyer != product.seller` + CSRF required (`BR-01,04,16`) | Authenticated `buyer_id == request.user.id` | Authenticated `product__seller_id == request.user.id` | Authenticated strictly `buyer_id == user.id` OR `product.seller_id == user.id` (`AC-23`) |
| **Request & Headers** | `X-CSRFToken`, Cookie; JSON `{product_id}` ONLY (client `buyer`/`amount`/`status` rejected or ignored) | Cookie; query `page` (`DEC-27`) | Cookie; query `page` (`DEC-27`) | Cookie; path `order_id` |
| **Response Schema** | Created (or duplicate per `DEC-35`) `Order` DTO (`id, product, order_type='DIRECT', amount=Product.price, status='REGISTERED', winning_bid=null, created_at`) | Paginated buyer `Order` DTOs (both `DIRECT` & `AUCTION`, seller info per `DEC-26`) | Paginated seller `Order` DTOs (buyer info per `DEC-26`) | Full authorized `Order` DTO (`winning_bid` amount/details when `AUCTION`, explicitly `status='REGISTERED'` non-payment `BR-20`) |
| **HTTP Statuses & Error Codes** | `BLOCKED: DEC-14,31,35`; `AUTH_REQUIRED`, `PERMISSION_DENIED`, `RESOURCE_NOT_FOUND`, `OWN_PRODUCT`, `SALE_TYPE_MISMATCH`, `PRODUCT_UNAVAILABLE`, `CONCURRENT_CONFLICT`, `DATABASE_FAILURE` | `BLOCKED: DEC-14,27,31`; `AUTH_REQUIRED` | `BLOCKED: DEC-14,27,31`; `AUTH_REQUIRED` | `BLOCKED: DEC-14,31`; `AUTH_REQUIRED`, `PERMISSION_DENIED` / `RESOURCE_NOT_FOUND` (no foreign data leak!) |
| **Tx & Concurrency (`C2`)** | `transaction.atomic()` + `Product.objects.select_for_update()`; re-checks `sale_type`, `is_available`, `not hasattr(product,'order')`; sets `Order.amount = product.price`, `product.is_available = False`, `order.full_clean()` | Read-only (`select_related('product','product__seller','winning_bid')`) | Read-only (`select_related('product','buyer','winning_bid')`) | Read-only ownership gate; zero DB error masked |
| **Business Rules & Tests** | `FR-11,12,20`, `BR-16..21`; `AC-10,11,12`, `DB-G08` PG concurrency, `ORD-T01..08` | `FR-21`, `BR-05,20`; `ORD-T09`, no foreign orders | `FR-21`, `DEC-26`; `ORD-T09` | `FR-21`, `BR-05,20`; `AC-23,25`, `ORD-T10` |

---

### 4.4. `auctions` Operations (`PB11`–`PB14` — Sprint 3 & Sprint 4)

*(Note: `PB14` Finalization `C4` & Scheduler `AUC-10` have **`NO-HTTP-API`**. Zero manual finalize endpoints exist.)*

| Spec Dimension | `OP-AUC-01` (Config/Status Extension `PB11` in `C1`/`INT-04`) | `OP-AUC-02` (Place Bid `PB12`, `C3`) | `OP-AUC-03` (Bid History `PB13`) | `OP-AUC-04` (My Auctions `PB13`) | `OP-AUC-05` (Auction Outcome `PB15`, `AUC-11`) |
|---|---|---|---|---|---|
| **Method & Path** | Embedded in `OP-CAT-03` (`POST`), `OP-CAT-06` (`PATCH`), `OP-CAT-05` (`GET`) — no duplicate `create auction` route | `POST` / `BLOCKED: DEC-28,32` | `GET` / `BLOCKED: DEC-28,32` | `GET` / `BLOCKED: DEC-28,32` | `GET` / embedded in `OP-CAT-05` (`BLOCKED: DEC-28,32`) |
| **Auth & Permissions** | Seller creates/edits (`BR-22,31`, `DEC-08`); status read inherits `OP-CAT-05` | Authenticated `is_active=True`, non-seller `bidder != seller` + CSRF required (`BR-01,04,28`) | Role-scoped (`DEC-10,25`, `CON-03`: seller received bids, bidder submitted bids, public masking TBD) | Authenticated `product__seller_id == request.user.id` (+ submitted bids if `DEC-25`) | Public/Authorized per `DEC-12`; `order_id` link exposed strictly to winning `buyer` or `seller` |
| **Request Schema & Formats** | `start_at`, `end_at` ISO-8601 tz-aware (`Asia/Tehran`, `DEC-16`), `start_at < end_at`, `DEC-09`; starting `price > 0` (`DEC-20`) | `X-CSRFToken`, Cookie; `{amount: Decimal(12,2) > 0}` (`DEC-20`) — `bidder` from `request.user` | Path `auction_id` + query `page` (`DEC-27`) | Query `page` (`DEC-27`) | Path `auction_id` / `product_id` |
| **Response & Error Contracts** | `{start_at, end_at, finalized_at?, state: AuctionStateEnum, highest_bid?, bid_count}` (`BR-29` dynamic calc) | Updated auction summary (`highest_bid`, `bid_count`, `your_bid`); Errors (`DEC-14,31`): `AUTH_REQUIRED`, `PERMISSION_DENIED`, `RESOURCE_NOT_FOUND`, `SALE_TYPE_MISMATCH`, `AUCTION_FINALIZED`, `AUCTION_NOT_STARTED`, `AUCTION_ENDED`, `OWN_PRODUCT`, `PRODUCT_UNAVAILABLE`, `FIELD_INVALID`, `BID_TOO_LOW`, `CONCURRENT_CONFLICT` | List of `{amount, created_at, bidder_display}` (no raw PII `BR-05`, ordered per `DEC-23`) | Seller auctions w/ counts, max bid, 5 states | Settled state (`ENDED_PENDING`, `FINISHED_WITH_WINNER` + winner rules `DEC-12` + `order_id?`, `FINISHED_NO_WINNER` != Sold) |
| **Tx, Clock & Concurrency** | `C1` atomic `Product+Auction` (`AC-07,08`); `timezone.now()` server clock (`BR-23`) | `transaction.atomic()` + **`Auction.objects.select_for_update()`** shared with `PB14` Finalize (`BR-30`); checks `start_at <= now < end_at` (**rejects `now == end_at`**, `BR-25`), `finalized_at IS NULL`, `amount >= price` / `> MAX(Bid)` | Read-only; ordered `-amount, -created_at, -id` (`DEC-23`) | Read-only annotated query | Reads settled `finalized_at` + `Order` strictly (`DEC-30`, `AUD-06`) |
| **Business Rules & Tests** | `FR-10`, `BR-22..25,31`; `AC-07,08`, `AUC-T01..03` | `FR-13..16`, `BR-23..30`; `AC-13..19`, `DB-G08` PG concurrency, `AUC-T04..11` | `PB13`, `CON-03`, `DEC-10,23,25`; `AUC-T12`, zero PII leak | `AUC-07`, `INT-09`; owner isolation test | `FR-17..21`, `BR-14,32..39`; `AC-20..25`, `AUC-T13..19` |

---

## 5. Frontend Page, Form, Validation & Integration Contract (`frontend/`)

| Page ID | Logical UI Route *(BLOCKED: `DEC-28`)* | Auth Gate & Permission UI | Components & Form Fields (`React Hook Form`) | Client Validation UX | API Consumed | States & Navigation / Redirects |
|---|---|---|---|---|---|---|
| `ROOT-P01` | `/` *(`DEC-15`)* | Public | `AppShell / NavigationHeader`, homepage/catalog view | N/A | `OP-ACC-01`, `OP-CAT-01/02` | Redirect/render catalog per `DEC-15` |
| `ACC-P01` | `GuestOnly` | Redirect authenticated users away | `RegisterForm`: `username, email, password, confirm, phone_number?` | Required, email format hint, password match, submit lock | `OP-ACC-02` | Loading -> mapped Django `field_errors` -> navigate per `DEC-02`; no email verification UI (`CON-02`) |
| `ACC-P02` | `GuestOnly` | Redirect authenticated users | `LoginForm`: `credential`, `password` | Required checks, submit lock | `OP-ACC-03` | Loading -> neutral `AUTH_INVALID` banner -> update `AuthProvider` + rotated CSRF; **zero mutation auto-replay** (`10` §4) |
| `ACC-P05` | Header Action | Authenticated only | Logout button inside `NavigationHeader` | Double-click disabled | `OP-ACC-04` (`POST`) | Clear `AuthProvider` -> navigate guest home |
| `ACC-P03` / `ACC-P04` | `Protected` | Unauth redirects to `ACC-P02` | Profile display + RHF editable `DEC-03` fields | Length/phone hints; never render `is_staff`/`is_active` | `OP-ACC-05`, `OP-ACC-06` | Skeleton -> empty optional phone fallback -> success toast / field error map |
| `CAT-P01` / `CAT-P07` | Public | All roles | Search input, Category select, `ProductCard` ("Fixed Price" vs "Starting Price"), Pagination (`DEC-27`), `EmptyState` | Debounce/query sanitize | `OP-CAT-01`, `OP-CAT-02` | Skeletons, empty filter reset CTA, error retry, URL `useSearchParams` sync |
| `CAT-P02` | Public (Actions role-conditional) | Guest/Buyer sees Login/CTA; Seller sees Manage & never Buy/Bid; closed `!=` Sold | `ProductDetailSection`, `AUC-P01` (`AuctionStatusBadge`), `AUC-P02` Bid Form (`ACTIVE` & non-seller only), `AUC-P03` `BidHistoryTable`, `AUC-P05` Outcome | RHF positive bid hint | `OP-CAT-05`, `OP-AUC-02`, `OP-AUC-03`, `OP-AUC-05` | 404 on missing; `CONCURRENT_CONFLICT` / `BID_TOO_LOW` refetches `OP-CAT-05` automatically; zero countdown timer (`scope`) |
| `CAT-P03` / `CAT-P04` | `Protected` (Edit owner-checked) | Redirect non-owner on `PERMISSION_DENIED` | RHF `title, description, price, category?, image?, sale_type` + `start_at/end_at` (`PB11`) | Required, positive price, file hint (`DEC-13`), `end > start` UX; disable server-locked fields in `CAT-P04` | `OP-CAT-01`, `OP-CAT-03`, `OP-CAT-05`, `OP-CAT-06` | `multipart/form-data` if image attached; map `FIELD_INVALID` to fields; redirect on create/edit success |
| `CAT-P05` | `Protected` | Authenticated owner | Seller My Products table/cards + link to `CAT-P04`/`CAT-P02` | N/A | `OP-CAT-04` | Loading, empty CTA to `CAT-P03`, error banner |
| `ORD-P01` | `Protected` *(Buyer confirmation flow `DEC-11`)* | Non-owner only | `ConfirmPurchaseFlow` showing summary + fixed price + "No online payment/delivery" note (`BR-20`) | Single-submit lock | `OP-CAT-05`, `OP-ORD-01` | On `CONCURRENT_CONFLICT` refetch detail; on success show `Order` ID + `REGISTERED` status + `ORD-P04` link |
| `AUC-P04` | `Protected` | Seller (`INT-09`) | My Auctions list/table + status badges + `AUC-P05` outcome links | N/A | `OP-AUC-04` | Loading, empty state, error retry |
| `ORD-P02` / `ORD-P03` / `ORD-P04` | `Protected` | `ORD-P04` enforces buyer/seller access | Purchases list, Sales list, Order Detail (`DIRECT`/`AUCTION`, `winning_bid`, `REGISTERED` notice) | N/A | `OP-ORD-02`, `OP-ORD-03`, `OP-ORD-04` | `PERMISSION_DENIED` / `RESOURCE_NOT_FOUND` safe error page (`AC-23`); zero Pay/Deliver/Finalize buttons |
| `CAT-P06` + Admin | `/admin/` *(Outside React)* | Django staff/admin | Rendered exclusively by Django Admin `DjangoTemplates` | Django Admin forms | *Server-rendered Admin (`NO-HTTP-API`)* | Standard Django Admin session |
