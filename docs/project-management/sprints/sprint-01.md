# Sprint 1 — Identity and Account Management

**Duration:** 2 Weeks (Weeks 1–2 of 8)
**Sprint Goal:** Identity and Account Management — deliver the complete `PB01`–`PB04` user identity, registration, login, logout, and account management capability across Django (`accounts`, `core`) and React (`frontend/`), aligned with `MCR-001` Strategy A and `OP-ACC-01`–`OP-ACC-07`.
**Approved PB Scope (Immutable):** `PB01`, `PB02`, `PB03`, `PB04`
**Total Workload (Target-Based Baseline):** **20 Tasks** | **41 Provisional Full Scope Story Points** *(not a guaranteed new-work commitment; team velocity is unmeasured)*
- **Previously Implemented / Existing Foundation (not re-counted in future capacity):** `4` pts (`P2-04` `PR #10` = `3` pts in `S1-PB01-INFRA-01`; `Stage 1–2` `PR #14`/`PR #15` = `1` pt in `S1-PB01-INT-01`)
- **Stage 4 Deferred (`G7` CI — deferred to a later sprint):** `2` pts (`S1-PB01-INFRA-01`: `1` pt `frontend-ci.yml`; `S1-PB01-INT-01`: `1` pt OpenAPI 3.1 CI)
- **Stage 6 `MCR-001` Identity Foundation (mandatory initial Sprint 1 tasks):** `7` pts (`S1-PB01-MODEL-01`: `2`, `S1-PB01-DB-01`: `2`, `S1-PB01-ADM-01`: `1`, `S1-PB02-BE-01`: `2`)
- **Remaining Product-Delivery Work:** `28` pts (`Sana Salimi`: `10` pts / 6 tasks; `Abolfazl Rahmati`: `18` pts / 10 tasks incl. `1` pt Vite `/api/v1` proxy/routes in `INFRA-01` and `1` pt React mocks in `INT-01`).

**Authorization Policy (Fast-Track After Stage 3.8 / `G6`):**
- **`G6` (PM Governance Closure):** Completion of Stage 3 documentation, GitHub Sprint 1 registration, and independent verification. `G6` does **not** claim `G7`, `G8`, `G9`, or `G10` have passed.
- **Limited Sprint 1 Authorization:** Sprint 1 starts after Stage 3.8 / `G6` under Project Lead (`rhmti01`) fast-track authorization; Stage 4 (`G7`) and Stage 5 (`G8` / Agent M3) are **deferred to later sprints** and must not be marked completed. Local validation, independent review, and `protect-main` remain mandatory.
- **Technical Readiness:** `S1-PB01-MODEL-01`, `S1-PB01-DB-01`, `S1-PB01-ADM-01`, and `S1-PB02-BE-01` execute first; dependent production APIs wait for identity/DB/CSRF/contract prerequisites; Frontend may proceed in parallel using `openapi.yaml` and mocks.

---

## 1. Included Product Backlog Items

| PB ID | Title & Approved Scope | Tasks | Full Scope Pts (Prov.) | IEEE 830 / Spec Links | Contract Ops (`api-contract-register.md`) |
|---|---|---|---|---|---|
| **PB01** | **User Registration (`MCR-001` Strategy A)** — User model, forward-only DB migration, Django Admin, registration API, FE shell, API contract/mocks, and `/register` UI. | 7 | 18 | `FR-01`, `FR-03`, `ACC-01`, `ACC-P01`, `AC-01`, `AC-02`, `MCR-001` | `OP-ACC-01`, `OP-ACC-02` |
| **PB02** | **User Login** — `EmailOrPhoneBackend`, session/CSRF/JSON error boundary, login API, `AuthProvider`/route guards, and `/login` UI. | 5 | 10 | `FR-02`, `BR-01`, `ACC-02`, `ACC-P02`, `AC-03`, `AC-04` | `OP-ACC-01`, `OP-ACC-03` |
| **PB03** | **User Logout** — `POST`-only CSRF-protected logout API and header logout action. | 2 | 2 | `PB03`, `BR-05`, `ACC-03`, `ACC-P05` | `OP-ACC-04` |
| **PB04** | **Account Management** — Profile read/edit (`DEC-03`), password change (`DEC-04`), independent PostgreSQL API/CSRF test suite, and live `GATE-ACC` Playwright E2E. | 6 | 11 | `FR-03`, `PB04`, `BR-05`, `ACC-04`, `ACC-05`, `ACC-P03/04`, `AC-05` | `OP-ACC-05`, `OP-ACC-06`, `OP-ACC-07` |

---

## 2. Task Summary by Single-DRI Owner & Delivery Stage

### Sana Salimi (`sanichi`) — 10 Tasks | 17 Full Scope Pts (7 Stage 6 + 10 Post-GO)
*Independent Tester & PR Reviewer: `Abolfazl Rahmati` (`rhmti01`)*
- **Stage 6 (`MCR-001` — 4 tasks, 7 pts):** `S1-PB01-MODEL-01` (2), `S1-PB01-DB-01` (2), `S1-PB01-ADM-01` (1), `S1-PB02-BE-01` (2)
- **Post-`GO` Backend APIs (6 tasks, 10 pts):** `S1-PB01-BE-01` (2), `S1-PB02-BE-02` (2), `S1-PB02-BE-03` (2), `S1-PB03-BE-01` (1), `S1-PB04-BE-01` (2), `S1-PB04-BE-02` (1)

### Abolfazl Rahmati (`rhmti01`) — 10 Tasks | 24 Full Scope Pts (4 Existing + 2 Stage 4 + 18 Post-GO)
*Independent Tester & PR Reviewer: `Sana Salimi` (`sanichi`)*
- **Foundation & Contract (2 tasks, 8 Full Scope pts = 4 Existing + 2 Stage 4 + 2 Post-GO):** `S1-PB01-INFRA-01` (5), `S1-PB01-INT-01` (3)
- **Post-`GO` Frontend (6 tasks, 11 pts):** `S1-PB01-FE-01` (3), `S1-PB02-FE-01` (2), `S1-PB02-FE-02` (2), `S1-PB03-FE-01` (1), `S1-PB04-FE-01` (2), `S1-PB04-FE-02` (1)
- **Post-`GO` Independent Backend Testing & E2E (2 tasks, 5 pts):** `S1-PB04-TEST-01` (3), `S1-PB04-INT-02` (2)

*(Once imported to GitHub Projects, GitHub Issues becomes the sole operational status source of truth.)*

---

## 3. Detailed Task Specifications (20 Approved Target-Based Tasks)

### PB01 — ثبت‌نام کاربران (7 Tasks / 18 Full Scope Pts)

#### `S1-PB01-MODEL-01` — طراحی و پیاده‌سازی مدل کاربر و مدیریت ایجاد حساب
- **Parent Product Backlog ID:** `PB01` | **Assigned Sprint:** Sprint 1 | **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati`
- **PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Delivery Stage:** `Stage 6 (G9-G10)` *(Prerequisite for `GO`; not blocked by `GO`)*
- **Estimate:** `2` *(Full Scope: 2 | Existing: 0 | Stage 4: 0 | Stage 6: 2 | Post-GO: 0)*
- **Dependencies:** `None`
- **Scope Description:** پیاده‌سازی `MCR-001` استراتژی A در `backend/apps/accounts/`: تنظیم `USERNAME_FIELD = "email"` و `REQUIRED_FIELDS = ["first_name", "last_name", "phone_number"]`، افزودن `CustomUserManager` با تولید خودکار `username` داخلی و مخفی در `create_user`/`create_superuser`، اجباری و غیرخالی بودن `first_name`/`last_name` (`DEC-03`)، نرمال‌سازی `email` (`DEC-21`)، اعتبارسنجی `^[0-9]{11}$` برای `phone_number` (`DEC-22`) و عدم افشای `username` در `User.__str__()`.
- **Acceptance Criteria:**
  1. ساخت کاربر و سوپریوزر بدون نیاز به `username` کاربری انجام می‌شود.
  2. `Groups`، `Permissions` و کلیدهای خارجی `Product.seller`، `Bid.bidder` و `Order.buyer` حفظ می‌شوند.
  3. `username` داخلی در `__str__()` یا فرم‌ها افشا نمی‌شود.
- **Test Method:** تست‌های واحد مدل در `backend/apps/accounts/tests.py` روی PostgreSQL 17 و اجرای `django-verify`.
- **Definition of Done:** پاس شدن `django-verify`، حفظ تست‌های پایه، و تأیید PR توسط `Abolfazl Rahmati`.

#### `S1-PB01-DB-01` — طراحی و پیاده‌سازی پایگاه داده کاربران و Migration روبه‌جلو
- **Parent Product Backlog ID:** `PB01` | **Assigned Sprint:** Sprint 1 | **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati`
- **PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Delivery Stage:** `Stage 6 (G9-G10)` *(Prerequisite for `GO`; paired cleanly with `S1-PB01-MODEL-01`)*
- **Estimate:** `2` *(Full Scope: 2 | Existing: 0 | Stage 4: 0 | Stage 6: 2 | Post-GO: 0)*
- **Dependencies:** `S1-PB01-MODEL-01`
- **Scope Description:** انجام Preflight داده‌های موجود بدون حذف یا جعل رکورد، تولید و اعمال Migration روبه‌جلو (در طراحی اولیه `0003`؛ در اجرای واقعی طی دو PR به‌صورت `0003_alter_user_managers` در `PR #60` و `0004_user_check_user_phone_number_format_and_more` در `PR #62`) برای اجباری و یکتاسازی `phone_number` و قیدهای `MCR-001`، ضمن حفظ دست‌نخورده `0001_initial.py` و `0002_alter_user_email.py`.
- **Acceptance Criteria:**
  1. Preflight پایگاه داده روی داده‌های موجود انجام شده است؛ هیچ رکوردی حذف یا با داده جعلی پر نشده و Migrationهای تاریخی `0001_initial.py` و `0002_alter_user_email.py` بدون تغییر حفظ شده‌اند.
  2. `makemigrations --check --dry-run` بدون خطا پاس می‌شود و Migrationهای روبه‌جلو (`0003` و `0004`) روی PostgreSQL 17 با حفظ ۲۹ قید و ۳۴ Migration پایه اعمال می‌گردند (مجموع ۳۶ Migration و ۳۱ قید دامنه).
- **Test Method:** اجرای `model-change-check` و `django-verify` (`test_migrations.py`, `test_integrity.py`) روی PostgreSQL 17.
- **Definition of Done:** سبز شدن `PostgreSQL Backend Checks` در CI و تأیید PR توسط `Abolfazl Rahmati`.

#### `S1-PB01-ADM-01` — طراحی و پیاده‌سازی مدیریت کاربران در Django Admin
- **Parent Product Backlog ID:** `PB01` | **Assigned Sprint:** Sprint 1 | **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati`
- **PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Delivery Stage:** `Stage 6 (G9-G10)` *(NO-HTTP-API / `/admin/` `DjangoTemplates`)*
- **Estimate:** `1` *(Full Scope: 1 | Existing: 0 | Stage 4: 0 | Stage 6: 1 | Post-GO: 0)*
- **Dependencies:** `S1-PB01-MODEL-01`
- **Scope Description:** به‌روزرسانی `CustomUserAdmin` در `backend/apps/accounts/admin.py` مطابق `MCR-001` §8: جایگزینی `username` با `email`, `phone_number`, `first_name`, `last_name` در `ordering`, `list_display`, `search_fields`, `fieldsets` و `add_fieldsets` با حفظ `Groups`, `user_permissions` و موتور `DjangoTemplates`.
- **Acceptance Criteria:**
  1. مدیر (`is_staff=True`) می‌تواند بدون فیلد `username` کاربر جدید بسازد و ویرایش کند.
  2. دسترسی غیرمدیر به `/admin/` مسدود می‌ماند.
- **Test Method:** تست‌های Admin در `backend/apps/accounts/tests.py` روی PostgreSQL 17.
- **Definition of Done:** سبز شدن `django-verify` و تأیید PR توسط `Abolfazl Rahmati`.

#### `S1-PB01-BE-01` — پیاده‌سازی فرم اعتبارسنجی و API ثبت‌نام (`OP-ACC-02`)
- **Parent Product Backlog ID:** `PB01` | **Assigned Sprint:** Sprint 1 | **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati`
- **PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Delivery Stage:** `Post-GO`
- **Estimate:** `2` *(Full Scope: 2 | Existing: 0 | Stage 4: 0 | Stage 6: 0 | Post-GO: 2)*
- **Dependencies:** `S1-PB01-DB-01`, `S1-PB01-INT-01`, `S1-PB02-BE-02`
- **Scope Description:** پیاده‌سازی Django Registration Form و View `POST /api/v1/auth/register/` (`OP-ACC-02`) با `JsonResponse` (بدون DRF و بدون تایید ایمیل `CON-02`)؛ اعمال نرمال‌سازی ایمیل (`DEC-21`)، ۱۱ رقم ASCII تلفن (`DEC-22`)، نام و نام خانوادگی اجباری (`DEC-03`)، ۴ validator رمز (`DEC-PWD-01`)، مدیریت `IntegrityError` (`409 CONCURRENT_CONFLICT` / `400 FIELD_INVALID`) و عدم ورود خودکار (`DEC-02`).
- **Acceptance Criteria:**
  1. `POST` معتبر دقیقاً ۱ کاربر با رمز هش‌شده می‌سازد و `201 SafeUser` بدون `username` برمی‌گرداند (`AC-01`).
  2. ایمیل/شماره تکراری (`AC-02`) یا داده نامعتبر بدون ردیف ناقص با خطای قراردادی رد می‌شود.
- **Test Method:** تست واحد Form و View با `enforce_csrf_checks=True` روی PostgreSQL 17.
- **Definition of Done:** انطباق کامل با `openapi.yaml` (`OP-ACC-02`)، سبز شدن `django-verify` و تأیید `Abolfazl Rahmati`.

#### `S1-PB01-INFRA-01` — طراحی زیرساخت رابط کاربری و ناوبری صفحات
- **Parent Product Backlog ID:** `PB01` | **Assigned Sprint:** Sprint 1 | **Workstream:** Infrastructure
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi`
- **PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Delivery Stage:** `P2-04 (Existing) + Stage 4 (G7) + Post-GO`
- **Estimate:** `5` *(Full Scope: 5 | Existing: 3 [`PR #10`] | Stage 4: 1 [`frontend-ci.yml`] | Stage 6: 0 | Post-GO: 1 [Vite `/api/v1` proxy + routes])*
- **Dependencies:** `None`
- **Scope Description:** نگهداری اسکلت `frontend/` (`ADR-001`: React, Vite, TS, React Router, Tailwind, shadcn/ui, RHF, Native Fetch stub, Vitest/RTL, Playwright و توکن‌های Figma) که در `PR #10` ادغام شده است؛ افزودن `.github/workflows/frontend-ci.yml` در **Stage 4** (`G7`)؛ و سیم‌کشی Vite `/api/v1` proxy (`DEC-33`) و مسیرهای محصول در **Post-`GO`**.
- **Acceptance Criteria:**
  1. زیرساخت فعلی و باقیمانده `frontend/` (Vite `/api/v1` proxy مطابق `DEC-33` و مسیرهای محصول در `router.tsx`) بدون کتابخانه‌های ممنوعه (`Next.js`, `Redux`, `Zustand`, `TanStack Query`) با `vite build`، `tsc --noEmit` و `vitest run` (`AppShell` موبایل/دسکتاپ) به‌صورت محلی پاس می‌شود.
  2. کار CI خودکار (`frontend-ci.yml`, Stage 4 `G7`) به‌صراحت از تحویل‌های فعلی تفکیک و به Sprint بعدی موکول شده است (بدون علامت‌گذاری نادرست به‌عنوان تکمیل‌شده).
- **Test Method:** اجرای `frontend-verify` (`typecheck`, `lint`, `vitest run`, `vite build`).
- **Definition of Done:** سبز شدن `frontend-ci.yml`، اتصال Proxy پس از `GO` و تأیید `Sana Salimi`.

#### `S1-PB01-INT-01` — پیاده‌سازی قرارداد ارتباطی و Mockهای API
- **Parent Product Backlog ID:** `PB01` | **Assigned Sprint:** Sprint 1 | **Workstream:** Integration
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi`
- **PR Reviewer:** `Sana Salimi` (`sanichi`) *(Mandatory Co-Signoff)*
- **Delivery Stage:** `Stage 1 (Existing) + Stage 4 (G7) + Post-GO`
- **Estimate:** `3` *(Full Scope: 3 | Existing: 1 [`PR #14/#15`] | Stage 4: 1 [OpenAPI CI] | Stage 6: 0 | Post-GO: 1 [React Mocks])*
- **Dependencies:** `None`
- **Scope Description:** نگهداری قفل تصمیم‌های Sprint 1 (`PR #14`) و قرارداد `OpenAPI 3.1` (`OP-ACC-01`–`OP-ACC-07` در `docs/contracts/openapi.yaml`, `PR #15`)؛ افزودن اعتبارسنجی خودکار OpenAPI 3.1 Schema در CI در **Stage 4** (`G7`)؛ و ایجاد Mock Fixtureهای ایزوله در `frontend/src/mocks/` (تفکیک‌شده از SSoT قرارداد) در **Post-`GO`**.
- **Acceptance Criteria:**
  1. هیچ `DEC-*` مسدودکننده باز برای Sprint 1 وجود ندارد.
  2. اعتبارسنجی OpenAPI 3.1 در Stage 4 سبز می‌شود و Mockهای کلاینت بدون دست‌کاری `openapi.yaml` توسعه موازی را ممکن می‌سازند.
- **Test Method:** اعتبارسنجی خودکار OpenAPI 3.1 در CI و بررسی تطبیق Mockها با `openapi.yaml`.
- **Definition of Done:** Co-Signoff `Abolfazl Rahmati` و `Sana Salimi`، سبز شدن OpenAPI CI و تحویل Mockها پس از `GO`.

#### `S1-PB01-FE-01` — طراحی و پیاده‌سازی صفحه ثبت‌نام (`ACC-P01`)
- **Parent Product Backlog ID:** `PB01` | **Assigned Sprint:** Sprint 1 | **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi`
- **PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Delivery Stage:** `Post-GO`
- **Estimate:** `3` *(Full Scope: 3 | Existing: 0 | Stage 4: 0 | Stage 6: 0 | Post-GO: 3)*
- **Dependencies:** `S1-PB01-INFRA-01`, `S1-PB01-INT-01`, `S1-PB02-FE-01`
- **Scope Description:** پیاده‌سازی صفحه مهمان `/register` (`ACC-P01`) با `GuestOnlyRoute`، `react-hook-form` (`first_name`, `last_name`, `email`, `phone_number`, `password`, `password_confirmation` بدون `username`)، ارسال Fetch + `X-CSRFToken` به `OP-ACC-02`، قفل ارسال، نگاشت خطاهای سرور و هدایت به `/login` (`DEC-02`).
- **Acceptance Criteria:**
  1. ارسال فرم معتبر `OP-ACC-02` را فراخوانی و به `/login` هدایت می‌کند؛ خطاهای `409 CONCURRENT_CONFLICT` (ایمیل یا تلفن تکراری) و `400 FIELD_INVALID` دقیقاً روی فیلد متناظر فرم نگاشت می‌شوند.
  2. کاربر واردشده ریدایرکت می‌شود و تست‌های RTL پاس می‌شوند.
- **Test Method:** اجرای `frontend-verify` و تست‌های Vitest + RTL (`loading`, `success`, `field_errors`, `guest guard`).
- **Definition of Done:** پاس شدن `frontend-verify` و تأیید PR توسط `Sana Salimi`.

---

### PB02 — ورود کاربران (5 Tasks / 10 Full Scope Pts)

#### `S1-PB02-BE-01` — طراحی و پیاده‌سازی سازوکار احراز هویت (`EmailOrPhoneBackend`)
- **Parent Product Backlog ID:** `PB02` | **Assigned Sprint:** Sprint 1 | **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati`
- **PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Delivery Stage:** `Stage 6 (G9-G10)` *(Prerequisite for `GO`; not blocked by `GO`)*
- **Estimate:** `2` *(Full Scope: 2 | Existing: 0 | Stage 4: 0 | Stage 6: 2 | Post-GO: 0)*
- **Dependencies:** `S1-PB01-MODEL-01`
- **Scope Description:** پیاده‌سازی `EmailOrPhoneBackend` در `backend/apps/accounts/` و ثبت در `AUTHENTICATION_BACKENDS` برای احراز هویت با `identifier` (ایمیل trim/lowercase یا موبایل ۱۱ رقمی ASCII `^[0-9]{11}$` مطابق `DEC-01` و `MCR-001`) با بررسی `is_active` و بازگرداندن خنثی `None` در خطا.
- **Acceptance Criteria:**
  1. ایمیل و موبایل ۱۱ رقمی کاربر فعال احراز می‌شوند؛ کاربر غیرفعال، رمز غلط و `username` داخلی رد می‌شوند.
- **Test Method:** تست‌های واحد `authenticate()` در `accounts/tests.py` روی PostgreSQL 17.
- **Definition of Done:** سبز شدن `django-verify` و تأیید PR توسط `Abolfazl Rahmati`.

#### `S1-PB02-BE-02` — پیاده‌سازی زیرساخت امنیت نشست، CSRF و خطاهای API احراز هویت
- **Parent Product Backlog ID:** `PB02` | **Assigned Sprint:** Sprint 1 | **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati`
- **PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Delivery Stage:** `Post-GO`
- **Estimate:** `2` *(Full Scope: 2 | Existing: 0 | Stage 4: 0 | Stage 6: 0 | Post-GO: 2)*
- **Dependencies:** `S1-PB01-INT-01`, `S1-PB02-BE-01`
- **Scope Description:** پیاده‌سازی `GET /api/v1/auth/csrf/` (`OP-ACC-01`)، لایه مشترک خطاهای JSON در `backend/apps/core/` (`AUTH_REQUIRED`, `PERMISSION_DENIED`, `FIELD_INVALID`, `DATABASE_FAILURE`) و تنظیمات کوکی/CSRF (`DEC-33`) در `settings.py` بدون بازگشت HTML 302/403 در `/api/v1/*` و بدون تغییر `/admin/`.
- **Acceptance Criteria:**
  1. `OP-ACC-01` کوکی `csrftoken` و وضعیت نشست (`authenticated`, `user`) را برمی‌گرداند.
  2. درخواست‌های API بدون نشست یا بدون CSRF همواره JSON برمی‌گردانند و `/admin/` دست‌نخورده می‌ماند.
- **Test Method:** تست‌های `enforce_csrf_checks=True` روی PostgreSQL 17.
- **Definition of Done:** سبز شدن `django-verify` و تأیید PR توسط `Abolfazl Rahmati`.

#### `S1-PB02-BE-03` — پیاده‌سازی API ورود (`OP-ACC-03`)
- **Parent Product Backlog ID:** `PB02` | **Assigned Sprint:** Sprint 1 | **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati`
- **PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Delivery Stage:** `Post-GO`
- **Estimate:** `2` *(Full Scope: 2 | Existing: 0 | Stage 4: 0 | Stage 6: 0 | Post-GO: 2)*
- **Dependencies:** `S1-PB02-BE-01`, `S1-PB02-BE-02`
- **Scope Description:** پیاده‌سازی Login Form و View `POST /api/v1/auth/login/` (`OP-ACC-03`) با `EmailOrPhoneBackend` و `django.contrib.auth.login(request, user)` (شامل چرخش داخلی توکن CSRF بدون فراخوانی تکراری زائد)، بازگرداندن `SafeUser` در موفقیت و `401 AUTH_INVALID` خنثی در خطا یا حساب غیرفعال.
- **Acceptance Criteria:**
  1. ورود معتبر `sessionid` را تنظیم، توکن CSRF را چرخش داده و `SafeUser` برمی‌گرداند (`AC-03`).
  2. ورود نامعتبر یا حساب غیرفعال بدون افشای وجود حساب `AUTH_INVALID` برمی‌گرداند (`AC-04`).
- **Test Method:** تست‌های ورود با ایمیل، موبایل، رمز غلط و بررسی تغییر `csrftoken` روی PostgreSQL 17.
- **Definition of Done:** سبز شدن `django-verify` و تأیید PR توسط `Abolfazl Rahmati`.

#### `S1-PB02-FE-01` — پیاده‌سازی مدیریت وضعیت احراز هویت و حفاظت مسیرها
- **Parent Product Backlog ID:** `PB02` | **Assigned Sprint:** Sprint 1 | **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi`
- **PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Delivery Stage:** `Post-GO`
- **Estimate:** `2` *(Full Scope: 2 | Existing: 0 | Stage 4: 0 | Stage 6: 0 | Post-GO: 2)*
- **Dependencies:** `S1-PB01-INFRA-01`, `S1-PB01-INT-01`
- **Scope Description:** پیاده‌سازی `AuthProvider` (React Context سبک بدون Redux/Zustand/TanStack Query)، ارتقای `http.ts` با `credentials: "include"` و تزریق `X-CSRFToken` و کامپوننت‌های `ProtectedRoute` و `GuestOnlyRoute` با هدایت به `/login` در `AUTH_REQUIRED` بدون بازپخش خودکار عملیات مسدودشده (`10` §4).
- **Acceptance Criteria:**
  1. بوت‌استرپ نشست با `OP-ACC-01` و تزریق `X-CSRFToken` در متدهای غیرایمن کار می‌کند.
  2. مسیر محافظت‌شده کاربر مهمان را بدون بازپخش Mutation به `/login` هدایت می‌کند و تست‌های RTL پاس می‌شوند.
- **Test Method:** اجرای `frontend-verify` و تست‌های Vitest + RTL برای `AuthProvider` و Guardها.
- **Definition of Done:** پاس شدن `frontend-verify` و تأیید PR توسط `Sana Salimi`.

#### `S1-PB02-FE-02` — طراحی و پیاده‌سازی صفحه ورود (`ACC-P02`)
- **Parent Product Backlog ID:** `PB02` | **Assigned Sprint:** Sprint 1 | **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi`
- **PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Delivery Stage:** `Post-GO`
- **Estimate:** `2` *(Full Scope: 2 | Existing: 0 | Stage 4: 0 | Stage 6: 0 | Post-GO: 2)*
- **Dependencies:** `S1-PB02-FE-01`
- **Scope Description:** پیاده‌سازی صفحه `/login` (`ACC-P02`) با `react-hook-form` (`identifier`, `password`)، فراخوانی `OP-ACC-03`، به‌روزرسانی `AuthProvider`، نمایش بنر خنثی `AUTH_INVALID`، قفل ارسال و ناوبری امن پس از ورود.
- **Acceptance Criteria:**
  1. ورود موفق وضعیت احراز هویت را به‌روزرسانی و ناوبری می‌کند؛ خطای ورود به‌صورت خنثی نمایش داده می‌شود و دکمه Submit تا زمانی که `isSubmitting` برابر `true` است غیرفعال (`disabled`) می‌ماند.
  2. تست‌های RTL پاس می‌شوند.
- **Test Method:** اجرای `frontend-verify` و تست‌های Vitest + RTL.
- **Definition of Done:** پاس شدن `frontend-verify` و تأیید PR توسط `Sana Salimi`.

---

### PB03 — خروج کاربران (2 Tasks / 2 Full Scope Pts)

#### `S1-PB03-BE-01` — پیاده‌سازی API خروج و خاتمه نشست (`OP-ACC-04`)
- **Parent Product Backlog ID:** `PB03` | **Assigned Sprint:** Sprint 1 | **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati`
- **PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Delivery Stage:** `Post-GO`
- **Estimate:** `1` *(Full Scope: 1 | Existing: 0 | Stage 4: 0 | Stage 6: 0 | Post-GO: 1)*
- **Dependencies:** `S1-PB02-BE-02`, `S1-PB02-BE-03`
- **Scope Description:** پیاده‌سازی View `POST /api/v1/auth/logout/` (`OP-ACC-04`) با الزام نشست، حفاظت CSRF، اجرای `django.contrib.auth.logout(request)` و رد متد `GET` (HTTP 405).
- **Acceptance Criteria:**
  1. `POST` معتبر نشست را باطل کرده و پاسخ دقیق OpenAPI `{"data":{"logged_out":true},"meta":null,"error":null}` را برمی‌گرداند به‌طوری‌که `OP-ACC-05` بعدی `AUTH_REQUIRED` بدهد؛ `GET` و `POST` بدون CSRF رد می‌شوند.
- **Test Method:** تست‌های واحد خروج در `accounts/tests.py` روی PostgreSQL 17.
- **Definition of Done:** سبز شدن `django-verify` و تأیید PR توسط `Abolfazl Rahmati`.

#### `S1-PB03-FE-01` — پیاده‌سازی عملیات خروج در رابط کاربری (`ACC-P05`)
- **Parent Product Backlog ID:** `PB03` | **Assigned Sprint:** Sprint 1 | **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi`
- **PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Delivery Stage:** `Post-GO`
- **Estimate:** `1` *(Full Scope: 1 | Existing: 0 | Stage 4: 0 | Stage 6: 0 | Post-GO: 1)*
- **Dependencies:** `S1-PB02-FE-01`
- **Scope Description:** افزودن دکمه خروج (`ACC-P05`) در `AppShell` با ارسال `POST` + `X-CSRFToken` به `OP-ACC-04` (هرگز `GET`)، قفل حین ارسال، ریست `AuthProvider` و ناوبری تمیز.
- **Acceptance Criteria:**
  1. کلیک روی خروج `OP-ACC-04` را ارسال و وضعیت نشست کلاینت را پاک می‌کند؛ ورود به مسیر محافظت‌شده به `/login` هدایت می‌شود.
- **Test Method:** اجرای `frontend-verify` و تست‌های Vitest + RTL روی `AppShell`.
- **Definition of Done:** پاس شدن `frontend-verify` و تأیید PR توسط `Sana Salimi`.

---

### PB04 — مدیریت حساب کاربری (6 Tasks / 11 Full Scope Pts)

#### `S1-PB04-BE-01` — پیاده‌سازی API مشاهده و ویرایش پروفایل (`OP-ACC-05`, `OP-ACC-06`)
- **Parent Product Backlog ID:** `PB04` | **Assigned Sprint:** Sprint 1 | **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati`
- **PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Delivery Stage:** `Post-GO`
- **Estimate:** `2` *(Full Scope: 2 | Existing: 0 | Stage 4: 0 | Stage 6: 0 | Post-GO: 2)*
- **Dependencies:** `S1-PB02-BE-02`, `S1-PB02-BE-03`
- **Scope Description:** پیاده‌سازی `GET /api/v1/auth/me/` (`OP-ACC-05`) و `PATCH /api/v1/auth/me/` (`OP-ACC-06`) صرفاً روی `request.user` با `ModelForm` محدود به `first_name` و `last_name` اجباری/غیرخالی (`DEC-03`)، فقط‌خواندنی ماندن `email`/`phone_number` و رد/نادیده‌گرفتن فیلدهای امنیتی (`is_staff`, `is_superuser`, `is_active`, `groups`) بدون افشای `username`.
- **Acceptance Criteria:**
  1. `GET` امن `SafeUser` برمی‌گرداند و مهمان `AUTH_REQUIRED` می‌گیرد.
  2. `PATCH` فقط نام‌ها را تغییر می‌دهد و تلاش تغییر فیلدهای امنیتی یا کاربر دیگر را رد می‌کند (`AC-05`).
- **Test Method:** تست‌های واحد `GET`/`PATCH` و کنترل دسترسی در `accounts/tests.py` روی PostgreSQL 17.
- **Definition of Done:** سبز شدن `django-verify` و تأیید PR توسط `Abolfazl Rahmati`.

#### `S1-PB04-BE-02` — پیاده‌سازی API تغییر گذرواژه (`OP-ACC-07`)
- **Parent Product Backlog ID:** `PB04` | **Assigned Sprint:** Sprint 1 | **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati`
- **PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Delivery Stage:** `Post-GO`
- **Estimate:** `1` *(Full Scope: 1 | Existing: 0 | Stage 4: 0 | Stage 6: 0 | Post-GO: 1)*
- **Dependencies:** `S1-PB02-BE-02`, `S1-PB02-BE-03`
- **Scope Description:** پیاده‌سازی `POST /api/v1/auth/password/change/` (`OP-ACC-07`, `DEC-04`) با الزام نشست و CSRF، اعتبارسنجی `current_password`, `new_password`, `new_password_confirmation` با ۴ validator رمز (`DEC-PWD-01`)، فراخوانی `update_session_auth_hash` و چرخش توکن CSRF.
- **Acceptance Criteria:**
  1. تغییر موفق رمز را به‌روزرسانی و نشست فعلی را حفظ می‌کند؛ رمز فعلی غلط یا رمز جدید ضعیف با `400 FIELD_INVALID` رد می‌شود.
- **Test Method:** تست‌های واحد تغییر رمز در `accounts/tests.py` روی PostgreSQL 17.
- **Definition of Done:** سبز شدن `django-verify` و تأیید PR توسط `Abolfazl Rahmati`.

#### `S1-PB04-FE-01` — طراحی و پیاده‌سازی صفحه پروفایل (`ACC-P03`, `ACC-P04`)
- **Parent Product Backlog ID:** `PB04` | **Assigned Sprint:** Sprint 1 | **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi`
- **PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Delivery Stage:** `Post-GO`
- **Estimate:** `2` *(Full Scope: 2 | Existing: 0 | Stage 4: 0 | Stage 6: 0 | Post-GO: 2)*
- **Dependencies:** `S1-PB02-FE-01`
- **Scope Description:** پیاده‌سازی صفحه محافظت‌شده `/profile` (`ACC-P03`/`ACC-P04`) با دریافت `OP-ACC-05`، نمایش فقط‌خواندنی `email`, `phone_number`, `date_joined` (بدون `username` و پرچم‌های امنیتی)، فرم RHF ویرایش `first_name`/`last_name` (`OP-ACC-06`) و همگام‌سازی `AuthProvider`.
- **Acceptance Criteria:**
  1. مهمان به `/login` هدایت می‌شود؛ فقط فیلدهای مجاز نمایش و ویرایش می‌شوند و نمایش یا ارسال `username`، `is_staff` و `is_active` در رابط کاربری پروفایل اکیداً ممنوع است؛ حالات بارگذاری/خطا/موفقیت با تست RTL تایید می‌شوند.
- **Test Method:** اجرای `frontend-verify` و تست‌های Vitest + RTL.
- **Definition of Done:** پاس شدن `frontend-verify` و تأیید PR توسط `Sana Salimi`.

#### `S1-PB04-FE-02` — طراحی و پیاده‌سازی فرم تغییر گذرواژه
- **Parent Product Backlog ID:** `PB04` | **Assigned Sprint:** Sprint 1 | **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi`
- **PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Delivery Stage:** `Post-GO`
- **Estimate:** `1` *(Full Scope: 1 | Existing: 0 | Stage 4: 0 | Stage 6: 0 | Post-GO: 1)*
- **Dependencies:** `S1-PB04-FE-01`
- **Scope Description:** پیاده‌سازی کامپوننت فرم تغییر گذرواژه (`OP-ACC-07`) در `/profile` با `react-hook-form` (`current_password`, `new_password`, `new_password_confirmation`)، قفل ارسال، نگاشت خطاهای سرور و پاک‌سازی فرم در موفقیت.
- **Acceptance Criteria:**
  1. ارسال معتبر `OP-ACC-07` را با CSRF فراخوانی و پیام تایید نمایش می‌دهد؛ خطاهای رمز به‌درستی روی فیلدها نگاشت می‌شوند و تست‌های RTL پاس می‌شوند.
- **Test Method:** اجرای `frontend-verify` و تست‌های Vitest + RTL.
- **Definition of Done:** پاس شدن `frontend-verify` و تأیید PR توسط `Sana Salimi`.

#### `S1-PB04-TEST-01` — طراحی و پیاده‌سازی تست‌های یکپارچه API
- **Parent Product Backlog ID:** `PB04` | **Assigned Sprint:** Sprint 1 | **Workstream:** Testing
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi`
- **PR Reviewer:** `Sana Salimi` (`sanichi`) *(Reviews test-suite quality; does NOT act as independent tester of her own backend)*
- **Delivery Stage:** `Post-GO`
- **Estimate:** `3` *(Full Scope: 3 | Existing: 0 | Stage 4: 0 | Stage 6: 0 | Post-GO: 3)*
- **Dependencies:** `S1-PB01-BE-01`, `S1-PB02-BE-03`, `S1-PB03-BE-01`, `S1-PB04-BE-01`, `S1-PB04-BE-02`
- **Scope Description:** طراحی و اجرای مجموعه تست یکپارچه مستقل API و امنیت `accounts` روی PostgreSQL 17 با `Client(enforce_csrf_checks=True)` برای کل `OP-ACC-01`–`OP-ACC-07`، پوشش `AC-01`–`AC-05`، `ACC-T01`–`ACC-T11`، چرخش CSRF، عدم نشت HTML 302/403 و حفظ تست‌های پایه.
- **Acceptance Criteria:**
  1. ۱۰۰٪ سناریوهای `AC-01`–`AC-05` و مرزهای CSRF/JSON روی PostgreSQL 17 بدون assertion ردشده یا skip پاس می‌شوند.
- **Test Method:** اجرای `python manage.py test --verbosity 2` در `PostgreSQL Backend Checks` CI.
- **Definition of Done:** سبز شدن CI بک‌اند و تأیید PR توسط `Sana Salimi`.

#### `S1-PB04-INT-02` — یکپارچه‌سازی Frontend و Backend و تست پذیرش Sprint (`GATE-ACC`)
- **Parent Product Backlog ID:** `PB04` | **Assigned Sprint:** Sprint 1 | **Workstream:** Integration
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi`
- **PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Delivery Stage:** `Post-GO`
- **Estimate:** `2` *(Full Scope: 2 | Existing: 0 | Stage 4: 0 | Stage 6: 0 | Post-GO: 2)*
- **Dependencies:** `S1-PB01-FE-01`, `S1-PB02-FE-02`, `S1-PB03-FE-01`, `S1-PB04-FE-02`, `S1-PB04-TEST-01`
- **Scope Description:** جایگزینی Mockهای Sprint 1 با API زنده Django از طریق Vite `/api/v1` Proxy (`DEC-33`) و اجرای تست انتهابه‌انتهای Playwright (`GATE-ACC`) روی PostgreSQL 17: ثبت‌نام -> ورود -> مشاهده/ویرایش پروفایل -> تغییر گذرواژه -> رفرش نشست -> خروج -> ریدایرکت مهمان.
- **Acceptance Criteria:**
  1. نشست واقعی مرورگر پس از رفرش پایدار و با `POST` خروج باطل می‌شود؛ خطاهای زنده سرور در UI نگاشت می‌شوند؛ `GATE-ACC` Playwright پاس می‌شود.
- **Test Method:** اجرای Playwright E2E در کنار سرور زنده Django + PostgreSQL 17 و `frontend-verify`.
- **Definition of Done:** سبز شدن CI فرانت‌اند/بک‌اند + شواهد Playwright E2E و تأیید PR توسط `Sana Salimi`.

---

## 4. Sprint 1 Dependencies, Fast-Track Boundary & Checkpoints

- **Stage 4 (`G7`) & Stage 5 (`G8`) Deferral:** خطوط CI فرانت‌اند (`frontend-ci.yml`), اعتبارسنجی OpenAPI 3.1 CI و M3 Agent Hooks به Sprintهای بعدی موکول شده‌اند و تا زمان اجرا تکمیل‌شده علامت نمی‌خورند. اعتبارسنجی محلی (`django-verify`, `frontend-verify`), Review متقابل و `protect-main` الزامی باقی می‌مانند.
- **MCR-001 Foundation Order (Initial Sprint 1 Backend Tasks):** `S1-PB01-MODEL-01` -> (`S1-PB01-DB-01`, `S1-PB01-ADM-01`, `S1-PB02-BE-01`) باید پیش از APIهای محصولی تکمیل شوند.
- **Outbound Sprint Blockers:** `S1-PB01-INFRA-01`, `S1-PB01-INT-01`, `S1-PB02-FE-01`, `S1-PB02-BE-02` و `S1-PB02-BE-03` پیش‌نیازهای ورودی Sprint 2 هستند.
