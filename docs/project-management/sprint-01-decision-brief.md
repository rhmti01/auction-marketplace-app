# Sprint 1 Project Lead Decision Approval Brief *(Historical — Superseded by Stage 1 Lock)*

> [!NOTE]
> **HISTORICAL / SUPERSEDED (`2026-12-06`):** This brief was prepared prior to Stage 1 (`4a5d399`). All Sprint 1 decisions (`DEC-01`–`04`, `14`, `15`, `21`, `22`, `28`, `31`–`33`, `36`, `37`, `DEC-PWD-01`, `MCR-001` Strategy A) have now been formally **`APPROVED`** in [04-open-decisions.md](../phase2/04-open-decisions.md) (the sole canonical technical decision register) and locked in [openapi.yaml](../contracts/openapi.yaml). Where earlier recommendations in this brief differ from Stage 1 (e.g., `MCR-001` Strategy A eliminates user-facing `username` and mandates 11-digit ASCII `phone_number`, and `DEC-31` uses `{data, meta, error}` / `{data: null, error, field_errors}`), **[04-open-decisions.md](../phase2/04-open-decisions.md) prevails**.

---

## Executive Decision Matrix (One-Look Review)

| ID | Category | Recommended Option | Impacted Sprint 1 Ops / Pages |
|---|---|---|---|
| **`DEC-32`** | Global Transport | `/api/v1/` prefix + consistent trailing slash (`/`) (`APPEND_SLASH` safe) | All `OP-*` endpoints (`settings/urls.py`) |
| **`DEC-31`** | Global Transport | Uniform envelope `{ok, data, meta, error: {code, message, field_errors}}` via `Form.errors.get_json_data()` | All `OP-*`, RHF field mapping |
| **`DEC-14`** | Global Transport | Standard REST HTTP status map (`400/422`, `401`, `403`, `404`, `409`, `500`) + non-leaking generic messages | Core JSON error handler + all views |
| **`DEC-33`** | Global Transport | Vite dev server proxy (`/api`, `/media` -> Django `127.0.0.1:8000`) same-origin cookies + `GET` CSRF endpoint + `rotate_token` on login | `OP-ACC-01..06`, `vite.config.ts`, `settings.py` |
| **`DEC-28`** | Routing | REST resource URLs under `/api/v1/` + clean SPA routes (`/`, `/login`, `/register`, `/profile`, `/products/...`, `/orders/...`) | `urls.py`, React Router routes |
| **`DEC-15`** | Product UI | `/` renders primary Catalog browse & search (`CAT-P01`) directly (`ROOT-P01` integrated) | `ROOT-P01`, `CAT-P01` |
| **`DEC-01`** | Accounts | Login credential = `username` OR `email` (case-insensitive normalized) | `OP-ACC-03`, `ACC-P02` |
| **`DEC-02`** | Accounts | Redirect to Login (`ACC-P02`) after successful registration (no auto-login) | `OP-ACC-02`, `ACC-P01` |
| **`DEC-03`** | Accounts | Editable whitelist = `first_name`, `last_name`, `phone_number` (`username` & `email` read-only in Phase 2) | `OP-ACC-05`, `OP-ACC-06`, `ACC-P03/04` |
| **`DEC-04`** | Accounts | Include authenticated `PasswordChangeForm` (`OP-ACC-07` opt / inside profile); defer unauthenticated email reset (`CON-02` Phase 4) | `PB04` scope, `ACC-P04` |
| **`DEC-21`** | Accounts | Trim whitespace + lowercase `email` normalization cleanly on register/login/form clean | `OP-ACC-02`, `accounts` Forms |
| **`DEC-22`** | Accounts | Coerce empty/whitespace `phone_number` (`""`) to SQL `NULL` (`None`) cleanly | `OP-ACC-02`, `OP-ACC-06`, `User.phone_number` |

---

## Part A — Global Transport & Contract Decisions

### 1. `DEC-32` — API URL Prefix & Trailing Slash Conventions
1. **Original Decision Text ([04-open-decisions.md](../phase2/04-open-decisions.md)):** «پیشوند/نسخه‌بندی URLهای JSON (مثلاً `/api/...` یا `/api/v1/...`)، سیاست اسلش انتهایی (`APPEND_SLASH` در POSTهای Fetch) و نام‌گذاری endpointهای Auth/CSRF چیست؟» *(What is the JSON URL prefix/versioning, trailing slash / `APPEND_SLASH` policy on Fetch POSTs, and Auth/CSRF endpoint naming?)*
2. **Existing Evidence:** `backend/config/urls.py` only defines `/admin/`. Django defaults `APPEND_SLASH = True`, which breaks Fetch `POST`/`PATCH` calls if a client omits a trailing slash and receives an HTML `301`/`500` `RuntimeError` rather than routing cleanly. `10-cross-app-contracts.md` warns against colliding with `/admin/` or `/media/`.
3. **Recommended Option:** Use **`/api/v1/`** prefix for all JSON endpoints with explicit trailing slash **`/`** on all Django routes and Fetch calls (`e.g., /api/v1/auth/login/`), keeping `/admin/` and `/media/` isolated.
4. **Alternatives:** (B) Unversioned `/api/...`; (C) Trailing-slashless routes (`APPEND_SLASH = False`).
5. **Advantages & Tradeoffs:** Trailing `/` aligns cleanly with Django's built-in `CommonMiddleware` (`APPEND_SLASH=True`) without custom middleware hacks and avoids future breaking renames via `/v1/`. Minor discipline required in Frontend `apiClient` URL builder.
6. **Frontend Impact:** Single base path constant `/api/v1/` and trailing `/` convention in `frontend/src/lib/api.ts`; Vite proxy forwards `/api` and `/media`.
7. **Backend Impact:** Mount app URLs in `backend/config/urls.py` under `path('api/v1/', ...)`; zero conflicts with `/admin/` or `MEDIA_URL`.
8. **API Contract Impact:** Sets all `paths` prefixes in `docs/contracts/openapi.yaml`.
9. **Tests Required:** Django URL reverse test confirming `/api/v1/*` resolves without `/admin/`/`/media/` overlap + Fetch test confirming no `301` redirect on `POST`.
10. **Post-Approval Docs Updates:** Mark `DEC-32 = APPROVED` in `04-open-decisions.md`; populate OpenAPI `paths` prefixes in `openapi.yaml`; update `api-contract-register.md`.

### 2. `DEC-31` — JSON Success, Pagination & Validation Error Envelopes
1. **Original Decision Text:** «ساختار استاندارد پاکت پاسخ (`JsonResponse` envelope) برای موفقیت، فهرست/صفحه‌بندی، خطاهای فیلدی Django Form (`errors.get_json_data()`) و کدهای خطای دامنه‌ای چیست؟» *(Standard `JsonResponse` envelope structure for success, paginated lists, Django Form `errors.get_json_data()`, and domain error codes?)*
2. **Existing Evidence:** `ADR-001` prohibits DRF and uses `django.http.JsonResponse`. `12-validation-errors.md` defines 16 conceptual error codes (`AUTH_REQUIRED`, `FIELD_INVALID`, `CONCURRENT_CONFLICT`, etc.) and states React Hook Form maps field errors directly onto inputs (`setError`).
3. **Recommended Option:** Standardize on one uniform JSON envelope:
   - **Success / Item:** `{"ok": true, "data": <object>, "meta": null}`
   - **List / Paginated (`DEC-27`):** `{"ok": true, "data": [<items>], "meta": {"page": int, "page_size": int, "total": int, "total_pages": int}}`
   - **Error:** `{"ok": false, "error": {"code": "<CONCEPTUAL_CODE>", "message": "<safe_user_message>", "field_errors": {"<field>": [{"message": str, "code": str}]}}}` (populated directly from `form.errors.get_json_data()`!).
4. **Alternatives:** (B) Raw unwrapped DTO JSON on 2xx with separate error object; (C) RFC 7807 `application/problem+json`.
5. **Advantages & Tradeoffs:** Single predictable parser in React Fetch client, clean 1:1 compatibility with `form.errors.get_json_data()` without DRF, and clean `meta` support for Sprint 2–4 pagination. Slightly verbose (`{"ok": true, "data": ...}`) vs unwrapped JSON.
6. **Frontend Impact:** Typed `ApiResponse<T>` parser mapping `error.field_errors` directly into React Hook Form `setError(field, { message })` and `error.message` to form/toast alerts.
7. **Backend Impact:** Lightweight serializer/response helper in `backend/apps/core/responses.py` (`json_ok()`, `json_error()`). Zero DRF.
8. **API Contract Impact:** Defines `ApiSuccessEnvelope`, `PaginatedMeta`, and `ApiErrorEnvelope` in `docs/contracts/openapi.yaml`.
9. **Tests Required:** Unit tests verifying `json_error()` formats `Form.errors.get_json_data()` & `__all__` non-field errors cleanly without leaking tracebacks or SQL details.
10. **Post-Approval Docs Updates:** Approve `DEC-31` in `04-open-decisions.md`; add envelope schemas to `openapi.yaml`; mark `OP-*` envelopes unblocked in `api-contract-register.md`.

### 3. `DEC-14` — HTTP Status Code Mappings & Non-Leaking Errors
1. **Original Decision Text:** «قرارداد پاسخ خطای مجوز/نبود منبع/اعتبارسنجی (کدهای HTTP، بدنه `JsonResponse` و نمایش در رابط React) کدام است؟» *(HTTP codes, `JsonResponse` error body, and React UI display for permission/not-found/validation errors?)*
2. **Existing Evidence:** `12-validation-errors.md` §2 defines the 16 domain error codes (`AUTH_REQUIRED`, `AUTH_INVALID`, `PERMISSION_DENIED`, `RESOURCE_NOT_FOUND`, `FIELD_INVALID`, `DUPLICATE_VALUE`, `SALE_TYPE_MISMATCH`, `OWN_PRODUCT`, `PRODUCT_UNAVAILABLE`, `AUCTION_NOT_STARTED`, `AUCTION_ENDED`, `AUCTION_FINALIZED`, `BID_TOO_LOW`, `CONCURRENT_CONFLICT`, `DATABASE_FAILURE`, `INCONSISTENT_DATA`). `10-cross-app-contracts.md` prohibits default Django HTML `302` login redirects and HTML `403` CSRF pages on APIs.
3. **Recommended Option:** Strict semantic HTTP mapping:
   - `200 OK` (reads, login/logout/update), `201 Created` (resource creation: register, product, order, bid)
   - `400 Bad Request` (`FIELD_INVALID`, malformed JSON, invalid `multipart`)
   - `401 Unauthorized` (`AUTH_REQUIRED`, `AUTH_INVALID`)
   - `403 Forbidden` (`PERMISSION_DENIED`, CSRF failure, `OWN_PRODUCT` ownership/permission breach — note non-existence/privacy-protected foreign `Order` returns `403`/`404` without data leakage)
   - `404 Not Found` (`RESOURCE_NOT_FOUND`, including unauthorized private records when hiding existence per privacy policy `AC-23`)
   - `405 Method Not Allowed` (e.g., `GET` on `POST`-only logout/purchase/bid)
   - `409 Conflict` (`DUPLICATE_VALUE` on uniqueness, `SALE_TYPE_MISMATCH`, `PRODUCT_UNAVAILABLE`, `AUCTION_NOT_STARTED`, `AUCTION_ENDED`, `AUCTION_FINALIZED`, `CONCURRENT_CONFLICT`, `BID_TOO_LOW` — or `422` for `BID_TOO_LOW` if preferred)
   - `500 Internal Server Error` (`DATABASE_FAILURE`, `INCONSISTENT_DATA` — generic safe message only, zero SQL/tracebacks).
4. **Alternatives:** (B) Use `422 Unprocessable Content` for form validation and reserve `400` for malformed JSON; (C) Return `404` uniformly on unauthorized foreign `Order`/`Product` edit (`ORD-06` `AC-23`) to avoid ID enumeration. *(Note: returning uniform `404` on foreign private `Order` in `OP-ORD-04` is a strong privacy safeguard against ID probing!)*
5. **Advantages & Tradeoffs:** Native HTTP semantics allow Fetch helpers to route `401` globally to `ACC-P02` login, `409` to stale-state refetch (`CONCURRENT_CONFLICT`), and `400` to RHF fields cleanly.
6. **Frontend Impact:** Fetch client switches on HTTP status + `error.code` (`401` -> auth clear + login redirect; `409` -> state refresh; `400` -> RHF fields).
7. **Backend Impact:** Custom `apps/core` API decorator/middleware + `CSRF_FAILURE_VIEW` returning `401`/`403` JSON (never HTML) for `/api/` routes while preserving `/admin/` defaults.
8. **API Contract Impact:** Maps every `OP-*` response code cleanly in `openapi.yaml`.
9. **Tests Required:** Verify `@api_login_required` / unauthenticated API calls return HTTP `401` JSON (not `302` HTML), bad CSRF returns HTTP `403` JSON (not HTML), and `AC-23` third-party `Order` leaks zero existence/attributes.
10. **Post-Approval Docs Updates:** Approve `DEC-14` in `04-open-decisions.md`; populate OpenAPI error responses & `12-validation-errors.md` HTTP column.

### 4. `DEC-33` — Vite Proxy, CORS, CSRF Bootstrap & Session Topology
1. **Original Decision Text:** «در محیط توسعه محلی، الگوی ارتباط Vite و Django برای عبور امن کوکی نشست و CSRF چیست (و الگوی استقرار تولید چه خواهد بود)؟» *(Local dev Vite-to-Django communication pattern for session cookies and CSRF, plus prod deployment topology?)*
2. **Existing Evidence:** `ADR-001` §3.3 mandates `SessionMiddleware`, `AuthenticationMiddleware`, `CsrfViewMiddleware`, and `X-CSRFToken`. `10-cross-app-contracts.md` §4 requires **CSRF token rotation on successful login** and a CSRF-protected guest registration/login flow. Currently `backend/requirements.txt` has NO `django-cors-headers` package (`CORS` library not installed).
3. **Recommended Option:** **Same-Origin Vite Development Proxy** (`vite.config.ts` proxying `/api` and `/media` to `http://127.0.0.1:8000`) + same-origin reverse proxy in production, paired with:
   - `GET /api/v1/auth/session/` (`OP-ACC-01`, `@ensure_csrf_cookie`) returning `{authenticated, user}` + guaranteeing `csrftoken` cookie on app load;
   - Fetch uses `credentials: 'same-origin'` (or `'include'`) and reads `csrftoken` cookie into `X-CSRFToken` header on `POST`/`PATCH`/`DELETE`;
   - Login calls `django.contrib.auth.login()` + `django.middleware.csrf.rotate_token(request)` (already called by Django `login()`, explicitly tested) and sets fresh `csrftoken` cookie;
   - Keep `SESSION_COOKIE_HTTPONLY = True`, `SESSION_COOKIE_SAMESITE = 'Lax'`, `CSRF_COOKIE_SAMESITE = 'Lax'`, zero `django-cors-headers` dependency needed.
4. **Alternatives:** (B) Cross-origin ports (`localhost:5173` <-> `localhost:8000`) requiring `django-cors-headers`, `CORS_ALLOW_CREDENTIALS`, `CSRF_TRUSTED_ORIGINS`, and `SameSite=None` pitfalls in Safari/Chrome HTTP.
5. **Advantages & Tradeoffs:** Eliminates third-party cookie blocking and extra CORS packages completely, preserving strict `ADR-001` dependency minimalism. Requires Vite dev proxy config (10 lines in `vite.config.ts`) and reverse-proxy routing (`/api`, `/admin`, `/media` -> Django; `/` -> SPA) in production.
6. **Frontend Impact:** Configure `server.proxy` in `frontend/vite.config.ts`; Fetch client calls `OP-ACC-01` on boot and injects `X-CSRFToken` from `csrftoken` cookie on unsafe requests.
7. **Backend Impact:** Set `CSRF_FAILURE_VIEW` (JSON on `/api/*`, HTML on `/admin/*`), confirm `SESSION_COOKIE_SAMESITE='Lax'`, configure `ALLOWED_HOSTS` via `.env` safely, zero `django-cors-headers` needed.
8. **API Contract Impact:** Defines `securitySchemes` (`sessionid` cookie + `X-CSRFToken` header) and relative same-origin server URL (`/`) in `openapi.yaml`.
9. **Tests Required:** Django `Client(enforce_csrf_checks=True)` test verifying pre-login CSRF -> login CSRF rotation -> post-login unsafe `POST` succeeds with new token (old token fails) + Playwright reload session persistence (`S1-PB04-INT-02`).
10. **Post-Approval Docs Updates:** Approve `DEC-33` in `04-open-decisions.md`; update `openapi.yaml` `servers` & `securitySchemes`; unlock `M4A`/`M4B` boundary tracking.

### 5. `DEC-28` — Frontend React Router & Backend Django URL Naming
1. **Original Decision Text:** «قرارداد نام‌گذاری مسیرهای سمت سرور (Django View URLs/namespaces) و مسیرهای سمت کلاینت (React Router paths)» *(Server Django URL/namespace naming and client React Router path naming; DjangoTemplates retained only for `/admin/`).*
2. **Existing Evidence:** `11-pages-forms-routes.md` assigns stable logical Page IDs (`ROOT-P01`, `ACC-P01..05`, `CAT-P01..07`, `ORD-P01..04`, `AUC-P01..05`). `backend/config/urls.py` only has `/admin/`.
3. **Recommended Option:** Clean English resource URLs:
   - **Backend Django (`app_name` namespaces under `/api/v1/`):**
     - `accounts`: `/auth/session/`, `/auth/register/`, `/auth/login/`, `/auth/logout/`, `/auth/profile/` *(+ `/auth/password/` if `DEC-04`)*
     - `catalog`: `/categories/`, `/products/`, `/products/<int:product_id>/`, `/seller/products/`
     - `orders`: `/orders/direct-purchase/` (or `/products/<int:product_id>/purchase/`), `/orders/purchases/`, `/orders/sales/`, `/orders/<int:order_id>/`
     - `auctions`: `/auctions/<int:auction_id>/bids/`, `/seller/auctions/` *(outcome/status served in `/products/<id>/` & dedicated `/auctions/<id>/outcome/` if needed)*
   - **Frontend React Router Paths:** `/`, `/register` (`ACC-P01`), `/login` (`ACC-P02`), `/profile` (`ACC-P03`), `/profile/edit` (`ACC-P04`), `/products` (`CAT-P01/07`), `/products/new` (`CAT-P03`), `/products/:id` (`CAT-P02`), `/products/:id/edit` (`CAT-P04`), `/products/:id/purchase` (`ORD-P01`), `/my/products` (`CAT-P05`), `/my/auctions` (`AUC-P04`), `/my/purchases` (`ORD-P02`), `/my/sales` (`ORD-P03`), `/orders/:id` (`ORD-P04`).
4. **Alternatives:** (B) Separate `/api/v1/accounts/...` prefix or nesting auction resources strictly under `/api/v1/auctions/...`.
5. **Advantages & Tradeoffs:** Intuitive, bookmarkable, zero collisions between `/admin/`, `/media/`, `/api/v1/*`, and SPA routes.
6. **Frontend Impact:** Exact `React Router` `<Route path=...>` tree and navigation links in `AppShell`.
7. **Backend Impact:** Modular `urls.py` inside `backend/apps/{accounts,catalog,orders,auctions}/` included under `backend/config/urls.py`.
8. **API Contract Impact:** Finalizes every `path` in `docs/contracts/openapi.yaml`.
9. **Tests Required:** Reverse URL resolution tests + SPA fallback routing Playwright test confirming client routes don't hit Django 404.
10. **Post-Approval Docs Updates:** Approve `DEC-28` in `04-open-decisions.md`; populate exact routes in `openapi.yaml` and `11-pages-forms-routes.md`.

---

## Part B — Account & Product Behavior Decisions

### 6. `DEC-15` — Homepage `/` Behavior (`ROOT-P01`)
1. **Original Decision Text:** «صفحه اصلی (`/` در React Router): فهرست کالا یا Landing مجزا؟» *(Homepage `/` in React Router: product catalog listing or separate landing page?)*
2. **Existing Evidence:** `11-pages-forms-routes.md` marks `ROOT-P01` as display (`DEC-15`) and `project-scope.md` focuses Phase 2 on core product discovery without marketing/analytics dashboards.
3. **Recommended Option:** **`/` renders the Catalog Product Listing (`CAT-P01`) directly** (with compact hero/header banner, title search bar, category filter bar, and product grid), optionally also reachable at `/products`.
4. **Alternatives:** (B) Separate marketing Landing page at `/` with CTA linking to `/products`.
5. **Advantages & Tradeoffs:** Eliminates an extra click before browsing items, avoids redundant `S1`/`S2` UI page maintenance, and matches marketplace UX expectations cleanly.
6. **Frontend Impact:** `S1-PB01-INFRA-01` mounts `ROOT-P01` placeholder wired smoothly to `S2-PB08-FE-01` (`CAT-P01`) in Sprint 2.
7. **Backend Impact:** None (`/` serves static React shell; catalog data uses `OP-CAT-01`/`OP-CAT-02`).
8. **API Contract Impact:** Confirms `ROOT-P01` needs no dedicated custom `/home/` JSON endpoint beyond `OP-CAT-01`/`OP-CAT-02`.
9. **Tests Required:** RTL/Playwright smoke checking `/` renders without auth redirect and shows search/filter UI once `PB08` lands.
10. **Post-Approval Docs Updates:** Approve `DEC-15` in `04-open-decisions.md`; update `11-pages-forms-routes.md` (`ROOT-P01` alias to `CAT-P01`).

### 7. `DEC-01` — Login Credential Identifier (`PB02`)
1. **Original Decision Text:** «ورود با username، ایمیل یا هر دو؟» *(Login via username, email, or both?)*
2. **Existing Evidence:** `accounts.User` (`backend/apps/accounts/models.py`) defines BOTH `username` (unique via `AbstractUser`) AND `email = models.EmailField("email address", unique=True)`. Both are required and unique at database level.
3. **Recommended Option:** **Accept either `username` OR normalized `email` in one `credential` field** (case-insensitive email lookup when `@` is present or normalized fallback, strictly preserving `DEC-21` email normalization and returning identical neutral `AUTH_INVALID` on wrong/missing/inactive accounts).
4. **Alternatives:** (B) `username`-only per stock Django `AuthenticationForm`.
5. **Advantages & Tradeoffs:** Users often forget whether a marketplace uses email or username; since `User.email` is already `unique=True`, supporting both adds `<15` lines of Form/Backend lookup code with high usability benefit.
6. **Frontend Impact:** Single `credential` ("Username or Email") + `password` input on `ACC-P02` (`LoginForm`).
7. **Backend Impact:** Custom `LoginForm` in `apps/accounts/forms.py` resolving user cleanly against active users + Django `authenticate()` without enumerating existence.
8. **API Contract Impact:** Defines `{credential, password}` schema in `OP-ACC-03` (`openapi.yaml`).
9. **Tests Required:** Login tests verifying valid `username`, valid normalized `email`, uppercase/spaced email (`DEC-21`), wrong password, missing user, and `is_active=False` all return identical `AUTH_INVALID`.
10. **Post-Approval Docs Updates:** Approve `DEC-01` in `04-open-decisions.md`; update `06-accounts-spec.md` §3 & `openapi.yaml` (`OP-ACC-03`).

### 8. `DEC-02` — Post-Registration Behavior (`PB01`)
1. **Original Decision Text:** «بعد از ثبت‌نام ورود خودکار یا هدایت به Login؟» *(Auto-login after registration or redirect to Login?)*
2. **Existing Evidence:** `06-accounts-spec.md` §2 notes CSRF is required on registration (`no auth needed`), `CON-02` defers email verification to Phase 4, and `04-open-decisions.md` originally suggested `"redirect to Login"`.
3. **Recommended Option:** **Redirect to Login (`ACC-P02`) with success confirmation banner** (`OP-ACC-02` creates the `User`, returns `{user}` summary without establishing a session cookie, and React navigates to `/login` with `"Registration successful — please sign in"`).
4. **Alternatives:** (B) Auto-login immediately inside `OP-ACC-02` (`login()` + `rotate_token()`).
5. **Advantages & Tradeoffs:** Matches the `04-open-decisions.md` initial recommendation cleanly, keeps registration & login responsibilities strictly decoupled (`PB01` vs `PB02`), avoids mixed CSRF-rotation failure modes during signup testing, and prepares naturally for Phase 4 email verification (`CON-02`). Tradeoff: user submits credentials once more on login.
6. **Frontend Impact:** `RegisterForm` (`ACC-P01`) navigates to `ACC-P02` on `201 Created` without updating `AuthProvider`.
7. **Backend Impact:** `OP-ACC-02` View validates `RegisterForm`, saves `User`, returns `201` JSON without calling `login()`.
8. **API Contract Impact:** Defines `201 Created` response schema of `OP-ACC-02` without `Set-Cookie: sessionid`.
9. **Tests Required:** Verify `OP-ACC-02` creates active user (`201`), does NOT establish an authenticated session (`OP-ACC-05` stays `401` until `OP-ACC-03` runs), and user logs in cleanly afterward (`ACC-T01`).
10. **Post-Approval Docs Updates:** Approve `DEC-02` in `04-open-decisions.md`; update `06-accounts-spec.md` §2 & `openapi.yaml`.

### 9. `DEC-03` — Editable Profile Fields Whitelist (`PB04`)
1. **Original Decision Text:** «دامنه دقیق فیلدهای ویرایش پروفایل و امکان تغییر username/email و روند تأیید آن؟ اصل مشاهده و ویرایش اطلاعات حساب مطابق PB04 الزامی است.» *(Exact profile edit fields, whether username/email may change, and verification impact? Viewing/editing permitted account info is mandatory under PB04.)*
2. **Existing Evidence:** `accounts.User` inherits `username`, `first_name`, `last_name` (`AbstractUser`), `email` (`unique=True`), `phone_number` (`CharField(max_length=15, blank=True, null=True, unique=True)`). `04-open-decisions.md` proposes `first_name, last_name, phone_number` first. Email verification is deferred (`CON-02` Phase 4).
3. **Recommended Option:** **Editable whitelist = `first_name`, `last_name`, `phone_number` (optional/nullable); `username` and `email` displayed read-only** in Phase 2 (`OP-ACC-05` returns all 5 + `id`/`date_joined`; `OP-ACC-06` ModelForm accepts ONLY `first_name`, `last_name`, `phone_number`).
4. **Alternatives:** (B) Also permit changing `username` and/or `email` in Phase 2 (risks conflicting with `CON-02` Phase 4 email verification / unverified email spoofing).
5. **Advantages & Tradeoffs:** Cleanly fulfills `PB04` without risking unverified email hijacking before Phase 4 `CON-02`, and prevents `username` display confusion across seller/bid references.
6. **Frontend Impact:** `ACC-P03` shows `username`, `email`, `first_name`, `last_name`, `phone_number`; `ACC-P04` renders editable inputs for `first_name`, `last_name`, `phone_number` only (never `is_staff`/`is_superuser`/`is_active`).
7. **Backend Impact:** `ProfileUpdateForm(ModelForm)` strictly sets `fields = ["first_name", "last_name", "phone_number"]` + explicit payload rejection/ignore guard (`ACC-T10`).
8. **API Contract Impact:** Defines `OP-ACC-05` & `OP-ACC-06` schemas in `openapi.yaml`.
9. **Tests Required:** Verify allowed edits persist cleanly; duplicate `phone_number` returns `409 DUPLICATE_VALUE`; attempts to mutate `username`, `email`, `is_staff`, `is_superuser`, or `is_active` are rejected/ignored (`AC-05`).
10. **Post-Approval Docs Updates:** Approve `DEC-03` in `04-open-decisions.md`; update `06-accounts-spec.md` §6 & `openapi.yaml`.

### 10. `DEC-04` — Password Change / Recovery Scope in Phase 2 (`PB04`)
1. **Original Decision Text:** «تغییر/بازیابی رمز در فاز ۲ لازم است؟ (در صورت تایید، زیر معماری React باید با Django Form + `JsonResponse` + صفحه React پیاده شود، نه Viewهای مبتنی بر Django Template)» *(Is password change/recovery needed in Phase 2? If approved, must use Django Form + `JsonResponse` + React UI.)*
2. **Existing Evidence:** `backend/config/settings.py` lines 137–141 only have `MAILERS` console config (no real email delivery, `CON-02` email verification is Phase 4). `PB01`–`PB04` in approved backlog do not list forgot-password email recovery; Sprint 1 already carries `19` pts on Abolfazl.
3. **Recommended Option:** **Include authenticated Password Change (`PasswordChangeForm` + `update_session_auth_hash`) inside `ACC-P04` (e.g., `OP-ACC-07` `POST`), and DEFER anonymous Email Password Recovery/Reset to Phase 4** alongside `CON-02` email infrastructure *(or choose Option B below to defer both if Sprint 1 capacity is prioritized; including authenticated password change adds minimal scope inside `S1-PB04-BE-01`/`S1-PB04-FE-01`)*.
4. **Alternatives:** (B) Defer both password change and forgot-password recovery out of Phase 2 core; (C) Add console-only email password reset now (fragile, overlaps Phase 4 `CON-02`).
5. **Advantages & Tradeoffs:** Supporting `PasswordChangeForm` fulfills practical account security (`PB04`) with zero email infrastructure dependencies, while keeping anonymous email token reset cleanly deferred to Phase 4 (`CON-02`). Note: adds ~0.5 day inside `S1-PB04-BE-01`/`S1-PB04-FE-01` vs deferring both cleanly (`Option B`).
6. **Frontend Impact:** Optional "Change Password" form card inside `ACC-P04` (`old_password`, `new_password1`, `new_password2`) or clean exclusion (`Option B`).
7. **Backend Impact:** If included: Django `PasswordChangeForm` + `update_session_auth_hash(request, user)` so session survives password update; zero email backend changes needed.
8. **API Contract Impact:** Adds optional `OP-ACC-07` (authenticated `POST`) in `openapi.yaml` (or omits cleanly under `Option B`).
9. **Tests Required:** Verify wrong `old_password` rejected (`400`), `AUTH_PASSWORD_VALIDATORS` enforced on `new_password`, and active session preserved via `update_session_auth_hash`.
10. **Post-Approval Docs Updates:** Approve `DEC-04` (choosing Authenticated Change vs Defer Both) in `04-open-decisions.md`; reflect in `06-accounts-spec.md`, `openapi.yaml`, and `api-contract-register.md`.

### 11. `DEC-21` — Email Case & Whitespace Normalization (`PB01`, `PB04`)
1. **Original Decision Text:** «یکتایی ایمیل در برابر تغییر حروف کوچک/بزرگ و فضاهای پیرامونی» *(Email uniqueness against uppercase/lowercase variations and surrounding whitespace — `EmailField(unique=True)` lacks normalization policy.)*
2. **Existing Evidence:** `accounts.User.email` (`models.EmailField(unique=True)`) stores exact string case in PostgreSQL (`VARCHAR` unique constraint is case-sensitive in PostgreSQL `C`/UTF-8 collation!). Two users `User@Example.com` and `user@example.com` would bypass PostgreSQL `UNIQUE` unless normalized in Python!
3. **Recommended Option:** **Strip leading/trailing whitespace and lowercase the entire email address (`email = value.strip().lower()`)** in `RegisterForm.clean_email()` (and any future email form + login lookup), with a case-insensitive lookup `User.objects.filter(email__iexact=email)` check before save (zero schema/migration edits needed!).
4. **Alternatives:** (B) Lowercase domain part only (`EmailField` default) + `iexact` uniqueness; (C) PostgreSQL functional lower index (would require a new migration -> violates `Database-Impact: NONE` unless `Model Change Request` filed).
5. **Advantages & Tradeoffs:** Eliminates case-duplicate bugs (`User@Mail.com` vs `user@mail.com`) on PostgreSQL with **zero database migration**, full determinism across registration & login (`DEC-01`), and clean testability.
6. **Frontend Impact:** Optional `.trim()` UX hint in RHF; display email cleanly as stored.
7. **Backend Impact:** Normalize `.strip().lower()` + `email__iexact` check inside `accounts/forms.py`. Zero model/migration change (`34` migrations untouched).
8. **API Contract Impact:** Document email lowercase normalization behavior in `OP-ACC-02` / `OP-ACC-03` (`openapi.yaml`).
9. **Tests Required:** Test `Test@Example.COM` registered -> subsequent `test@example.com` registration rejected cleanly (`409 DUPLICATE_VALUE`, `AC-02`) + login works regardless of casing.
10. **Post-Approval Docs Updates:** Approve `DEC-21` in `04-open-decisions.md`; update `06-accounts-spec.md` & `openapi.yaml`.

### 12. `DEC-22` — Empty `phone_number` Persistence & Format (`PB01`, `PB04`)
1. **Original Decision Text:** «برای `phone_number` خالی، ذخیره `NULL` یا `""` و سیاست یکسان‌سازی شماره» *(For blank `phone_number`, store `NULL` or `""` plus normalization rule — `CharField(unique=True, null=True, blank=True)`.)*
2. **Existing Evidence:** `accounts.User.phone_number` (`models.py` lines 8–14) is `CharField(max_length=15, blank=True, null=True, unique=True)`. In PostgreSQL, multiple rows MAY have `NULL`, whereas **only ONE row in the entire table can store empty string `""` before hitting `IntegrityError`!**
3. **Recommended Option:** **Strip whitespace and coerce empty/blank values (`""`, `None`) strictly to Python `None` (`NULL` in PostgreSQL)** inside `clean_phone_number()`, accepting trimmed digits / optional leading `+` up to `15` chars (`^[+\d][\d\s-]{6,14}$` normalized or `^\+?\d{7,15}$`).
4. **Alternatives:** (B) Store `""` (BROKEN on PostgreSQL `unique=True` — crashes 2nd user without phone!); (C) Validate strict Iranian mobile prefix `09\d{9}` only (restrictive if international `+` used in tests). *(Note: stripping spaces/dashes + enforcing `^\+?\d{7,15}$` or exact digit format can be confirmed cleanly on approval).*
5. **Advantages & Tradeoffs:** Prevents guaranteed PostgreSQL unique-constraint crash on the second user registering without a phone number (`AC-01`), without touching existing `models.py` or `34` migrations.
6. **Frontend Impact:** Convert empty string `""` in RHF payload to `null` (or omit key), display `"—"` when `phone_number` is `null`.
7. **Backend Impact:** `clean_phone_number()` in `accounts` Forms strips input and returns `None` if empty.
8. **API Contract Impact:** `phone_number: {type: ["string", "null"], maxLength: 15}` in `OP-ACC-02`, `OP-ACC-05`, `OP-ACC-06`.
9. **Tests Required:** Register TWO consecutive users passing `""`, `"   "`, `null`, and omitted `phone_number` on PostgreSQL -> both succeed (`201`), both store SQL `NULL`; two users with the SAME non-empty phone reject cleanly (`ACC-T04`).
10. **Post-Approval Docs Updates:** Approve `DEC-22` in `04-open-decisions.md`; update `06-accounts-spec.md` & `openapi.yaml`.
