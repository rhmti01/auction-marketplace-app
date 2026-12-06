# Complete Four-Sprint GitHub Rollout Package (`STAGE-3.6-R2` Fast-Track Baseline)

- **Authority & Exclusion Notice:** بسته آماده ثبت دستی توسط Project Lead (`rhmti01`). Antigravity نباید Issue یا Milestone بسازد.
- **Fast-Track Authorization Policy (`STAGE-3.6-R2`):**
  - **`G6` (PM Governance Closure):** تکمیل مستندات، ثبت GitHub Sprint 1 و بازرسی مستقل (`Stage 3.8`). **`G6` به‌معنای عبور از `G7`/`G8`/`G9`/`G10` نیست.**
  - **Limited Sprint 1 Authorization:** شروع Sprint 1 بلافاصله پس از Stage 3.8 / `G6` با مجوز محدود Project Lead مجاز است؛ Stage 4 (`G7`) و Stage 5 (`G8` / Agent M3) به Sprintهای بعدی موکول شده‌اند و نباید تکمیل‌شده علامت بخورند. اعتبارسنجی محلی، Review متقابل و `protect-main` الزامی باقی می‌مانند.
  - **IEEE 830 / `G09-T03.pdf`:** کاملاً خارج از Stage 3 است.
- **Current GitHub Registration Policy:**
  - **Milestones:** هر **`4` Sprint Milestone** روی GitHub حفظ می‌شوند.
  - **Sprint 1 (Active Rollout Scope):** ثبت **`4` Parent PB Issue (`PB01`–`PB04`) + `20` Child Sub-issue = `24` Issue** در Milestone اول.
  - **Sprint 2–4 (Future Scope):** فعلاً فقط **Milestone** دارند؛ پیش‌نویس‌های `PB05`–`PB16` و `32` Sub-issue آن‌ها برای آغاز هر Sprint نگهداری می‌شوند.
- **GitHub Model:** `Sprint = Milestone` | `PB = Parent Issue` (`.github/ISSUE_TEMPLATE/product-backlog.yml`) | `Task = Native Sub-issue` (`.github/ISSUE_TEMPLATE/feature-task.yml`) | `Dependencies = Native Blocking / Blocked by` | `Parent Coordinator = rhmti01` | `Implementer = Child Assignee` | `Independent Tester = Issue Field & PR Reviewer`.

---

## A. Four Sprint Milestone Definitions

1. **`Sprint 1: Identity and Account Management`** — مدت: ۲ هفته | محدوده: `PB01`–`PB04` (`4` Parent PB + `20` Sub-issues، **`41` Full Scope pts** = `4` Existing + `2` Stage 4 Deferred + `7` Stage 6 `MCR-001` + **`28` Remaining Product-Delivery**) | بدون تعهد قطعی Velocity تا ثبت عملکرد واقعی.
   - **متن نهایی Milestone #1:** این Sprint به طراحی، پیاده‌سازی و تحویل کامل قابلیت‌های هویت و مدیریت حساب کاربری (`PB01`–`PB04`) اختصاص دارد. شروع Sprint 1 پس از Stage 3.8 / `G6` با مجوز محدود Project Lead انجام می‌شود (Stage 4 و Stage 5 به Sprintهای بعدی موکول شده‌اند). ۴ تسک پایه `MCR-001` (`S1-PB01-MODEL-01`, `S1-PB01-DB-01`, `S1-PB01-ADM-01`, `S1-PB02-BE-01`) پیش از APIهای محصولی اجرا می‌شوند و توسعه Frontend می‌تواند به‌صورت موازی با قرارداد `openapi.yaml` و Mockها پیش برود.
2. **`Sprint 2: Product Catalog and Product Management`** — مدت: ۲ هفته | محدوده آینده: `PB05`–`PB09` (`11` tasks, `31` pts) *(فعلاً فقط Milestone؛ Blocked on Sprint 2 `DEC-*`)*.
3. **`Sprint 3: Direct Transactions and Auction Participation`** — مدت: ۲ هفته | محدوده آینده: `PB10`–`PB13` (`12` tasks, `39` pts) *(فعلاً فقط Milestone؛ Blocked on Sprint 3 `DEC-*`)*.
4. **`Sprint 4: Auction Settlement, Order History, and Administration`** — مدت: ۲ هفته | محدوده آینده: `PB14`–`PB16` (`9` tasks, `30` pts) *(فعلاً فقط Milestone؛ Blocked on Sprint 4 `DEC-*`)*.

---

## B. Sixteen Complete Parent PB Issue Drafts (`PB01`–`PB16`)

### `[PB]: [PB01]` — ثبت‌نام کاربران (`7` Sub-issues, `18` Full Scope Pts)
- **Labels:** `type:parent-pb`, `sprint:01`
- **Milestone:** `Sprint 1: Identity and Account Management` | **Assignee (Product Owner / Parent Backlog Coordinator):** `rhmti01`
- **User Story:** به‌عنوان یک مهمان، می‌خواهم بدون نیاز به نام کاربری عمومی و با ایمیل و شماره موبایل ۱۱ رقمی ثبت‌نام کنم.
- **Product Objective:** تحویل کامل `PB01` از مدل و پایگاه داده تا Admin، API ثبت‌نام، زیرساخت UI، قرارداد و صفحه `/register` با اعتبارسنجی سرورمحور و تست متقابل.
- **Requirements & Contract References:** `FR-01, FR-03, ACC-01, ACC-P01, OP-ACC-01, OP-ACC-02, MCR-001`
- **Acceptance Criteria:** `AC-01, AC-02`
- **Expected Child Sub-Issues (`7`):**
  - `S1-PB01-MODEL-01` (Backend, 2 pts, Stage 6 `MCR-001`) — Implementer: `sanichi` | Tested By / Reviewer: `rhmti01`
  - `S1-PB01-DB-01` (Backend, 2 pts, Stage 6 `MCR-001`) — Implementer: `sanichi` | Tested By / Reviewer: `rhmti01`
  - `S1-PB01-ADM-01` (Backend, 1 pt, Stage 6 `MCR-001`) — Implementer: `sanichi` | Tested By / Reviewer: `rhmti01`
  - `S1-PB01-BE-01` (Backend, 2 pts, Product Delivery) — Implementer: `sanichi` | Tested By / Reviewer: `rhmti01`
  - `S1-PB01-INFRA-01` (Infrastructure, 5 pts: 3 Existing + 1 Stage 4 Deferred + 1 Product Delivery) — Implementer: `rhmti01` | Tested By / Reviewer: `sanichi`
  - `S1-PB01-INT-01` (Integration, 3 pts: 1 Existing + 1 Stage 4 Deferred + 1 Product Delivery) — Implementer: `rhmti01` | Tested By / Reviewer: `sanichi`
  - `S1-PB01-FE-01` (Frontend, 3 pts, Product Delivery) — Implementer: `rhmti01` | Tested By / Reviewer: `sanichi`
- **Parent DoD:** ادغام تمام ۷ Sub-issue با Review متقابل (`rhmti01` <-> `sanichi`)، تأیید `AC-01, AC-02` و عدم بسته شدن خودکار روی PR جزئی.

### `[PB]: [PB02]` — ورود کاربران (`5` Sub-issues, `10` Full Scope Pts)
- **Labels:** `type:parent-pb`, `sprint:01`
- **Milestone:** `Sprint 1: Identity and Account Management` | **Assignee (Product Owner / Parent Backlog Coordinator):** `rhmti01`
- **User Story:** به‌عنوان یک مهمان، می‌خواهم با ایمیل یا شماره موبایل ۱۱ رقمی و گذرواژه وارد حساب خود شوم.
- **Product Objective:** تحویل کامل `PB02` شامل `EmailOrPhoneBackend`، زیرساخت نشست/CSRF و خطاهای JSON، API ورود، `AuthProvider`/Guardها و صفحه `/login`.
- **Requirements & Contract References:** `FR-02, BR-01, ACC-02, ACC-P02, OP-ACC-01, OP-ACC-03`
- **Acceptance Criteria:** `AC-03, AC-04`
- **Expected Child Sub-Issues (`5`):**
  - `S1-PB02-BE-01` (Backend, 2 pts, Stage 6 `MCR-001`) — Implementer: `sanichi` | Tested By / Reviewer: `rhmti01`
  - `S1-PB02-BE-02` (Backend, 2 pts, Product Delivery) — Implementer: `sanichi` | Tested By / Reviewer: `rhmti01`
  - `S1-PB02-BE-03` (Backend, 2 pts, Product Delivery) — Implementer: `sanichi` | Tested By / Reviewer: `rhmti01`
  - `S1-PB02-FE-01` (Frontend, 2 pts, Product Delivery) — Implementer: `rhmti01` | Tested By / Reviewer: `sanichi`
  - `S1-PB02-FE-02` (Frontend, 2 pts, Product Delivery) — Implementer: `rhmti01` | Tested By / Reviewer: `sanichi`
- **Parent DoD:** ادغام تمام ۵ Sub-issue، تأیید `AC-03, AC-04` و چرخش CSRF، و عدم بسته شدن خودکار روی PR جزئی.

### `[PB]: [PB03]` — خروج کاربران (`2` Sub-issues, `2` Full Scope Pts)
- **Labels:** `type:parent-pb`, `sprint:01`
- **Milestone:** `Sprint 1: Identity and Account Management` | **Assignee (Product Owner / Parent Backlog Coordinator):** `rhmti01`
- **User Story:** به‌عنوان کاربر واردشده، می‌خواهم با یک درخواست امن نشست خود را در سرور و کلاینت خاتمه دهم.
- **Product Objective:** تحویل `POST /api/v1/auth/logout/` و دکمه خروج در هدر با ریست وضعیت کلاینت.
- **Requirements & Contract References:** `PB03, BR-05, ACC-03, ACC-P05, OP-ACC-04`
- **Acceptance Criteria:** `POST` خروج نشست را باطل می‌کند و `GET` رد می‌شود.
- **Expected Child Sub-Issues (`2`):**
  - `S1-PB03-BE-01` (Backend, 1 pt, Product Delivery) — Implementer: `sanichi` | Tested By / Reviewer: `rhmti01`
  - `S1-PB03-FE-01` (Frontend, 1 pt, Product Delivery) — Implementer: `rhmti01` | Tested By / Reviewer: `sanichi`
- **Parent DoD:** ادغام هر ۲ Sub-issue و تأیید ابطال نشست.

### `[PB]: [PB04]` — مدیریت حساب کاربری (`6` Sub-issues, `11` Full Scope Pts)
- **Labels:** `type:parent-pb`, `sprint:01`
- **Milestone:** `Sprint 1: Identity and Account Management` | **Assignee (Product Owner / Parent Backlog Coordinator):** `rhmti01`
- **User Story:** به‌عنوان صاحب حساب، می‌خواهم پروفایل خود را ببینم، نام و نام خانوادگی را ویرایش کنم و گذرواژه‌ام را تغییر دهم.
- **Product Objective:** تحویل `OP-ACC-05..07`، صفحات `/profile` و تغییر گذرواژه، تست مستقل PostgreSQL API/CSRF و Playwright `GATE-ACC`.
- **Requirements & Contract References:** `FR-03, PB04, BR-05, ACC-04, ACC-05, ACC-P03/04, OP-ACC-05..07`
- **Acceptance Criteria:** `AC-05, GATE-ACC`
- **Expected Child Sub-Issues (`6`):**
  - `S1-PB04-BE-01` (Backend, 2 pts, Product Delivery) — Implementer: `sanichi` | Tested By / Reviewer: `rhmti01`
  - `S1-PB04-BE-02` (Backend, 1 pt, Product Delivery) — Implementer: `sanichi` | Tested By / Reviewer: `rhmti01`
  - `S1-PB04-FE-01` (Frontend, 2 pts, Product Delivery) — Implementer: `rhmti01` | Tested By / Reviewer: `sanichi`
  - `S1-PB04-FE-02` (Frontend, 1 pt, Product Delivery) — Implementer: `rhmti01` | Tested By / Reviewer: `sanichi`
  - `S1-PB04-TEST-01` (Testing, 3 pts, Product Delivery) — Implementer: `rhmti01` *(تست مستقل BE)* | PR Reviewer: `sanichi`
  - `S1-PB04-INT-02` (Integration, 2 pts, Product Delivery) — Implementer: `rhmti01` | Tested By / Reviewer: `sanichi`
- **Parent DoD:** ادغام تمام ۶ Sub-issue، سبز شدن تست‌های PostgreSQL 17 و عبور از `GATE-ACC`.

### `[PB]: [PB05]` — Sprint 2 (`1` Sub-issues, `2` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:02`, `status:blocked-dec`
- **Milestone:** `Sprint 2: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Admin / Visitor, I want to manage categories in /admin/ and browse public categories.
- **Product Objective:** Deliver `PB05` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `FR-07, BR-06, BR-10, OP-CAT-01`
- **Acceptance Criteria:** `AC-24 (Admin), CAT-T11`
- **Current Implementation & Gate Status:** BLOCKED: DEC-24 + Sprint 1 completion + GO
- **Existing Implementation Evidence:**
  - `S2-PB05-BE-01`: `backend/apps/catalog/{models.py,admin.py,migrations/0001_initial.py}` (`CategoryAdmin` exists) (`46df0c6` / PR #2 (`46df0c6`))
- **Expected Child Sub-Issues:**
  - `S2-PB05-BE-01` (Backend, 2 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `PARTIALLY_IMPLEMENTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `AC-24 (Admin), CAT-T11` verified, zero auto-close on partial PRs.

### `[PB]: [PB06]` — Sprint 2 (`3` Sub-issues, `9` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:02`, `status:blocked-dec`
- **Milestone:** `Sprint 2: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Authenticated Seller, I want to create a DIRECT or AUCTION product listing.
- **Product Objective:** Deliver `PB06` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `FR-04..06, BR-03, BR-07..10, BR-22, C1, OP-CAT-03`
- **Acceptance Criteria:** `AC-06, AC-07, AC-08`
- **Current Implementation & Gate Status:** BLOCKED: DEC-09,13,20 + OQ-PM-01 + GO
- **Existing Implementation Evidence:**
  - `S2-PB06-INT-01`: `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`))
  - `S2-PB06-BE-01`: `backend/apps/catalog/{models.py,migrations/0002..0005.py}` (`Product` model exists) (`46df0c6` / PR #2 (`46df0c6`))
  - `S2-PB06-FE-01`: `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`))
- **Expected Child Sub-Issues:**
  - `S2-PB06-INT-01` (Integration, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S2-PB06-BE-01` (Backend, 3 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `PARTIALLY_IMPLEMENTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S2-PB06-FE-01` (Frontend, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `AC-06, AC-07, AC-08` verified, zero auto-close on partial PRs.

### `[PB]: [PB07]` — Sprint 2 (`2` Sub-issues, `6` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:02`, `status:blocked-dec`
- **Milestone:** `Sprint 2: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Seller, I want to view my products and edit permitted fields under lock rules.
- **Product Objective:** Deliver `PB07` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `PB07, BR-11, BR-12, BR-15, BR-31, OP-CAT-04, OP-CAT-06`
- **Acceptance Criteria:** `CAT-T07..10`
- **Current Implementation & Gate Status:** BLOCKED: DEC-06..08,13,20,27 + GO
- **Existing Implementation Evidence:**
  - `S2-PB07-BE-01`: `backend/apps/catalog/models.py` (`Product.clean()`) (`46df0c6` / PR #2 (`46df0c6`))
  - `S2-PB07-FE-01`: `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`))
- **Expected Child Sub-Issues:**
  - `S2-PB07-BE-01` (Backend, 3 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `PARTIALLY_IMPLEMENTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S2-PB07-FE-01` (Frontend, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `CAT-T07..10` verified, zero auto-close on partial PRs.

### `[PB]: [PB08]` — Sprint 2 (`2` Sub-issues, `6` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:02`, `status:blocked-dec`
- **Milestone:** `Sprint 2: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Visitor, I want to list, search by title, and filter products by category.
- **Product Objective:** Deliver `PB08` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `FR-08, NFR-01, OP-CAT-02`
- **Acceptance Criteria:** `AC-09`
- **Current Implementation & Gate Status:** BLOCKED: DEC-05,24,26,27 + GO
- **Existing Implementation Evidence:**
  - `S2-PB08-BE-01`: `backend/apps/catalog/models.py` (`46df0c6` / PR #2 (`46df0c6`))
  - `S2-PB08-FE-01`: `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`))
- **Expected Child Sub-Issues:**
  - `S2-PB08-BE-01` (Backend, 3 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S2-PB08-FE-01` (Frontend, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `AC-09` verified, zero auto-close on partial PRs.

### `[PB]: [PB09]` — Sprint 2 (`3` Sub-issues, `8` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:02`, `status:blocked-dec`
- **Milestone:** `Sprint 2: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Visitor, I want to view product detail with safe seller DTO and action flags.
- **Product Objective:** Deliver `PB09` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `FR-09, BR-09, BR-14, INT-04, OP-CAT-05`
- **Acceptance Criteria:** `CAT-T06, CAT-T12, GATE-CAT`
- **Current Implementation & Gate Status:** BLOCKED: DEC-05,10,12,26 + GO
- **Existing Implementation Evidence:**
  - `S2-PB09-BE-01`: `backend/apps/catalog/models.py` (`46df0c6` / PR #2 (`46df0c6`))
  - `S2-PB09-FE-01`: `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`))
  - `S2-PB09-TEST-01`: `backend/apps/catalog/tests.py` (Phase 1 model tests) (`46df0c6` / PR #2 (`46df0c6`))
- **Expected Child Sub-Issues:**
  - `S2-PB09-BE-01` (Backend, 2 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S2-PB09-FE-01` (Frontend, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S2-PB09-TEST-01` (Testing, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `CAT-T06, CAT-T12, GATE-CAT` verified, zero auto-close on partial PRs.

### `[PB]: [PB10]` — Sprint 3 (`4` Sub-issues, `13` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:03`, `status:blocked-dec`
- **Milestone:** `Sprint 3: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Authenticated Buyer, I want to confirm and execute atomic direct purchase.
- **Product Objective:** Deliver `PB10` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `FR-11, FR-12, FR-20, BR-16..21, C2, OP-ORD-01`
- **Acceptance Criteria:** `AC-10, AC-11, AC-12, DB-G08, GATE-ORD`
- **Current Implementation & Gate Status:** BLOCKED: DEC-11,20,35 + GO
- **Existing Implementation Evidence:**
  - `S3-PB10-INT-01`: `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`))
  - `S3-PB10-BE-01`: `backend/apps/orders/{models.py,migrations/0001..0004.py}` (`Order` model/constraints exist) (`46df0c6` / PR #2 (`46df0c6`))
  - `S3-PB10-FE-01`: `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`))
  - `S3-PB10-TEST-01`: `backend/apps/orders/tests.py` (`46df0c6` / PR #2 (`46df0c6`))
- **Expected Child Sub-Issues:**
  - `S3-PB10-INT-01` (Integration, 2 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S3-PB10-BE-01` (Backend, 5 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `PARTIALLY_IMPLEMENTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S3-PB10-FE-01` (Frontend, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S3-PB10-TEST-01` (Testing, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `AC-10, AC-11, AC-12, DB-G08, GATE-ORD` verified, zero auto-close on partial PRs.

### `[PB]: [PB11]` — Sprint 3 (`3` Sub-issues, `8` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:03`, `status:blocked-dec`
- **Milestone:** `Sprint 3: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Seller / Visitor, I want to configure auction window and inspect dynamic 5-state status.
- **Product Objective:** Deliver `PB11` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `FR-10, BR-22..25, BR-31, C1, INT-04, OP-AUC-01`
- **Acceptance Criteria:** `AC-07, AC-08`
- **Current Implementation & Gate Status:** BLOCKED: DEC-08,09,16,20 + OQ-PM-01 + GO
- **Existing Implementation Evidence:**
  - `S3-PB11-INT-01`: `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`))
  - `S3-PB11-BE-01`: `backend/apps/auctions/{models.py,migrations/0001..0005.py}` (`Auction` model exists) (`46df0c6` / PR #2 (`46df0c6`))
  - `S3-PB11-FE-01`: `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`))
- **Expected Child Sub-Issues:**
  - `S3-PB11-INT-01` (Integration, 2 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S3-PB11-BE-01` (Backend, 3 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `PARTIALLY_IMPLEMENTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S3-PB11-FE-01` (Frontend, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `AC-07, AC-08` verified, zero auto-close on partial PRs.

### `[PB]: [PB12]` — Sprint 3 (`3` Sub-issues, `13` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:03`, `status:blocked-dec`
- **Milestone:** `Sprint 3: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Authenticated Bidder, I want to place row-locked bids above base/highest bid.
- **Product Objective:** Deliver `PB12` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `FR-13..16, BR-23..30, C3, OP-AUC-02`
- **Acceptance Criteria:** `AC-13..19, DB-G08`
- **Current Implementation & Gate Status:** BLOCKED: DEC-16,20,23 + GO
- **Existing Implementation Evidence:**
  - `S3-PB12-BE-01`: `backend/apps/auctions/{models.py,migrations/0002..0005.py}` (`Bid` model exists) (`46df0c6` / PR #2 (`46df0c6`))
  - `S3-PB12-FE-01`: `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`))
  - `S3-PB12-TEST-01`: `backend/apps/auctions/tests.py` (`46df0c6` / PR #2 (`46df0c6`))
- **Expected Child Sub-Issues:**
  - `S3-PB12-BE-01` (Backend, 5 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `PARTIALLY_IMPLEMENTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S3-PB12-FE-01` (Frontend, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S3-PB12-TEST-01` (Testing, 5 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `AC-13..19, DB-G08` verified, zero auto-close on partial PRs.

### `[PB]: [PB13]` — Sprint 3 (`2` Sub-issues, `5` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:03`, `status:blocked-dec`
- **Milestone:** `Sprint 3: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Authorized User, I want to view role-scoped bid history and seller auctions.
- **Product Objective:** Deliver `PB13` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `PB13, CON-03, FR-16, BR-05, INT-09, OP-AUC-03, OP-AUC-04`
- **Acceptance Criteria:** `AUC-T12`
- **Current Implementation & Gate Status:** BLOCKED: DEC-10,16,20,23,25,27 + CON-03 + GO
- **Existing Implementation Evidence:**
  - `S3-PB13-BE-01`: `backend/apps/auctions/models.py` (`46df0c6` / PR #2 (`46df0c6`))
  - `S3-PB13-FE-01`: `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`))
- **Expected Child Sub-Issues:**
  - `S3-PB13-BE-01` (Backend, 3 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S3-PB13-FE-01` (Frontend, 2 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `AUC-T12` verified, zero auto-close on partial PRs.

### `[PB]: [PB14]` — Sprint 4 (`4` Sub-issues, `14` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:04`, `status:blocked-dec`
- **Milestone:** `Sprint 4: ...` | **Assignee:** `rhmti01`
- **User Story:** As a System Scheduler, I want to automatically and idempotently finalize overdue auctions.
- **Product Objective:** Deliver `PB14` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `FR-17..20, BR-32..39, C4, ORD-07, NO-HTTP-API`
- **Acceptance Criteria:** `AC-20, AC-21, AC-22, DB-G08`
- **Current Implementation & Gate Status:** BLOCKED: DEC-12,18,23,30, AUD-06 + GO
- **Existing Implementation Evidence:**
  - `S4-PB14-INT-01`: `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`))
  - `S4-PB14-BE-01`: `backend/apps/auctions/models.py`, `backend/apps/orders/models.py` (`46df0c6` / PR #2 (`46df0c6`))
  - `S4-PB14-BE-02`: `backend/apps/auctions/models.py` (`46df0c6` / PR #2 (`46df0c6`))
  - `S4-PB14-TEST-01`: `backend/apps/auctions/tests.py`, `backend/apps/orders/tests.py` (`46df0c6` / PR #2 (`46df0c6`))
- **Expected Child Sub-Issues:**
  - `S4-PB14-INT-01` (Integration, 2 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S4-PB14-BE-01` (Backend, 5 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S4-PB14-BE-02` (Backend, 2 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S4-PB14-TEST-01` (Testing, 5 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `AC-20, AC-21, AC-22, DB-G08` verified, zero auto-close on partial PRs.

### `[PB]: [PB15]` — Sprint 4 (`2` Sub-issues, `8` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:04`, `status:blocked-dec`
- **Milestone:** `Sprint 4: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Buyer / Seller, I want to view purchases, sales, protected order detail, and auction outcome.
- **Product Objective:** Deliver `PB15` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `FR-21, BR-05, BR-14, BR-20, OP-ORD-02..04, OP-AUC-05`
- **Acceptance Criteria:** `AC-23, AC-25, GATE-AUC`
- **Current Implementation & Gate Status:** BLOCKED: DEC-12,16,20,26,27 + GO
- **Existing Implementation Evidence:**
  - `S4-PB15-BE-01`: `backend/apps/orders/models.py`, `backend/apps/auctions/models.py` (`46df0c6` / PR #2 (`46df0c6`))
  - `S4-PB15-FE-01`: `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`))
- **Expected Child Sub-Issues:**
  - `S4-PB15-BE-01` (Backend, 3 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S4-PB15-FE-01` (Frontend, 5 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `AC-23, AC-25, GATE-AUC` verified, zero auto-close on partial PRs.

### `[PB]: [PB16]` — Sprint 4 (`3` Sub-issues, `8` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:04`, `status:blocked-dec`
- **Milestone:** `Sprint 4: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Admin / QA, I want to administer records safely in /admin/, seed data, and pass GATE-PHASE2.
- **Product Objective:** Deliver `PB16` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `PB16, BR-06, AC-24, SEED-01..15, CON-05`
- **Acceptance Criteria:** `AC-01..25, GATE-PHASE2`
- **Current Implementation & Gate Status:** BLOCKED: DEC-17,19,29 + CON-05 + GO
- **Existing Implementation Evidence:**
  - `S4-PB16-BE-01`: `backend/apps/{accounts,catalog,auctions,orders}/admin.py` (6 `ModelAdmin`s exist) (`46df0c6` / PR #2 (`46df0c6`))
  - `S4-PB16-BE-02`: `backend/apps/` (no seed command yet) (`46df0c6` / PR #2 (`46df0c6`))
  - `S4-PB16-TEST-01`: `frontend/playwright.config.ts`, `frontend/e2e/smoke.spec.ts` (`ae95865` / PR #10 (`da7eee1`))
- **Expected Child Sub-Issues:**
  - `S4-PB16-BE-01` (Backend, 2 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `PARTIALLY_IMPLEMENTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S4-PB16-BE-02` (Backend, 3 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S4-PB16-TEST-01` (Testing, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `AC-01..25, GATE-PHASE2` verified, zero auto-close on partial PRs.

---



## C. Fifty-Two Complete Child Sub-Issue Drafts (`20` Sprint 1 + `32` Sprint 2–4 Future)

### `[Task]: [S1-PB01-MODEL-01] طراحی و پیاده‌سازی مدل کاربر و مدیریت ایجاد حساب`
- **Task ID:** `S1-PB01-MODEL-01` | **Parent PB:** `PB01` | **Sprint:** `Sprint 1` | **Workstream:** `Backend` | **Estimate:** `2` pts (Stage 6 `MCR-001`) | **Priority:** `Critical`
- **Implementer (Assignee):** `Sana Salimi` (`sanichi`) | **Independent Tester & PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Contract / Operation Refs:** `NO-HTTP-API` *(MCR-001 Strategy A Identity Model)*
- **Allowed Files / Expected Change Areas:** `backend/apps/accounts/models.py`, `backend/apps/accounts/managers.py` *(if extracted)*, `backend/apps/accounts/tests.py`
- **Delivery Stage:** `Stage 6 (MCR-001 Foundation in Sprint 1)` | **Dependencies:** `None`
- **Scope:** پیاده‌سازی `USERNAME_FIELD="email"` و `CustomUserManager` در `accounts.User` مطابق `MCR-001` استراتژی A، اجباری‌سازی `first_name`/`last_name` (`DEC-03`)، نرمال‌سازی `email` (`DEC-21`) و الگوی `^[0-9]{11}$` برای `phone_number` (`DEC-22`).
- **Acceptance Criteria:** ساخت کاربر/سوپریوزر بدون `username` کاربری؛ حفظ `Groups`/`Permissions`/FKها؛ عدم افشای `username` در `__str__()`.
- **Test Method & Evidence:** `django-verify` روی PostgreSQL 17 و تست‌های واحد مدل در `backend/apps/accounts/tests.py`.
- **DoR / DoD:** DoR: `MCR-001` مصوب (انجام‌شده) و صدور مجوز محدود Sprint 1 پس از Stage 3.8. DoD: پاس شدن `django-verify`، بررسی مستقل و تأیید PR توسط `rhmti01`.

### `[Task]: [S1-PB01-DB-01] طراحی و پیاده‌سازی پایگاه داده کاربران و Migration روبه‌جلو`
- **Task ID:** `S1-PB01-DB-01` | **Parent PB:** `PB01` | **Sprint:** `Sprint 1` | **Workstream:** `Backend` | **Estimate:** `2` pts (Stage 6 `MCR-001`) | **Priority:** `Critical`
- **Implementer (Assignee):** `Sana Salimi` (`sanichi`) | **Independent Tester & PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Contract / Operation Refs:** `NO-HTTP-API` *(MCR-001 §7 Database Migration)*
- **Allowed Files / Expected Change Areas:** `backend/apps/accounts/migrations/0003_*.py`, `backend/apps/core/test_migrations.py` *(if constraint test added)*
- **Delivery Stage:** `Stage 6 (MCR-001 Foundation in Sprint 1)` | **Dependencies:** `S1-PB01-MODEL-01`
- **Scope:** Preflight داده‌های موجود بدون حذف یا جعل رکورد، ایجاد Migration روبه‌جلو `0003` (شماره پیش‌بینی‌شده پس از `0002_alter_user_email.py`) و حفظ `0001_initial.py` و `0002_alter_user_email.py` بدون تغییر.
- **Acceptance Criteria:** Preflight پایگاه داده روی داده‌های موجود انجام شده است؛ هیچ رکوردی حذف یا با داده جعلی پر نشده و Migrationهای تاریخی `0001`/`0002` بدون تغییر حفظ شده‌اند؛ `makemigrations --check --dry-run` بدون خطا و `migrate` روی PostgreSQL 17 با حفظ ۲۹ قید و ۳۴ Migration پایه پاس می‌شود.
- **Test Method & Evidence:** `model-change-check` و `django-verify` (`test_migrations.py`, `test_integrity.py`).
- **DoR / DoD:** DoR: تکمیل `S1-PB01-MODEL-01` (یا همراهی در یک PR اتمیک). DoD: تست محلی و CI سبز و تأیید `rhmti01`.

### `[Task]: [S1-PB01-ADM-01] طراحی و پیاده‌سازی مدیریت کاربران در Django Admin`
- **Task ID:** `S1-PB01-ADM-01` | **Parent PB:** `PB01` | **Sprint:** `Sprint 1` | **Workstream:** `Backend` | **Estimate:** `1` pt (Stage 6 `MCR-001`) | **Priority:** `High`
- **Implementer (Assignee):** `Sana Salimi` (`sanichi`) | **Independent Tester & PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Contract / Operation Refs:** `NO-HTTP-API` *(`/admin/` `DjangoTemplates`)*
- **Allowed Files / Expected Change Areas:** `backend/apps/accounts/admin.py`, `backend/apps/accounts/tests.py`
- **Delivery Stage:** `Stage 6 (MCR-001 Foundation in Sprint 1)` | **Dependencies:** `S1-PB01-MODEL-01`
- **Scope:** به‌روزرسانی `CustomUserAdmin` در `backend/apps/accounts/admin.py` با `email`, `phone_number`, `first_name`, `last_name` و حذف `username` از فرم‌های Admin با حفظ `DjangoTemplates`.
- **Acceptance Criteria:** مدیر (`is_staff=True`) می‌تواند بدون `username` کاربر بسازد و ویرایش کند؛ غیرمدیر مسدود است.
- **Test Method & Evidence:** `django-verify` و تست‌های Admin در `backend/apps/accounts/tests.py`.
- **DoR / DoD:** DoR: تکمیل `S1-PB01-MODEL-01`. DoD: تست سبز و تأیید `rhmti01`.

### `[Task]: [S1-PB01-BE-01] پیاده‌سازی فرم اعتبارسنجی و API ثبت‌نام (OP-ACC-02)`
- **Task ID:** `S1-PB01-BE-01` | **Parent PB:** `PB01` | **Sprint:** `Sprint 1` | **Workstream:** `Backend` | **Estimate:** `2` pts (Product Delivery) | **Priority:** `High`
- **Implementer (Assignee):** `Sana Salimi` (`sanichi`) | **Independent Tester & PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Contract / Operation Refs:** `OP-ACC-02` (`POST /api/v1/auth/register/`)
- **Allowed Files / Expected Change Areas:** `backend/apps/accounts/{forms.py,views.py,urls.py,tests.py}`, `backend/config/urls.py`
- **Delivery Stage:** `Product Delivery (After MCR-001 & CSRF Prerequisites)` | **Dependencies:** `S1-PB01-DB-01; S1-PB01-INT-01; S1-PB02-BE-02`
- **Scope:** پیاده‌سازی Registration Form و View `POST /api/v1/auth/register/` (`OP-ACC-02`) با `JsonResponse` (بدون DRF و بدون تایید ایمیل `CON-02`)، نرمال‌سازی ایمیل (`DEC-21`)، ۱۱ رقم تلفن (`DEC-22`)، ۴ validator رمز (`DEC-PWD-01`) و مدیریت `IntegrityError`.
- **Acceptance Criteria:** `AC-01`, `AC-02`؛ پاسخ `201 SafeUser` بدون `username` و بدون ورود خودکار (`DEC-02`)؛ ایمیل/تلفن تکراری و ورودی نامعتبر بدون ردیف ناقص رد می‌شوند.
- **Test Method & Evidence:** `django-verify` با `enforce_csrf_checks=True` روی PostgreSQL 17.
- **DoR / DoD:** DoR: ادغام `S1-PB01-DB-01` و `S1-PB02-BE-02`. DoD: تست سبز و تأیید `rhmti01`.

### `[Task]: [S1-PB01-INFRA-01] طراحی زیرساخت رابط کاربری و ناوبری صفحات`
- **Task ID:** `S1-PB01-INFRA-01` | **Parent PB:** `PB01` | **Sprint:** `Sprint 1` | **Workstream:** `Infrastructure` | **Estimate:** `5` pts (`3` Existing + `1` Stage 4 Deferred + `1` Product Delivery) | **Priority:** `Critical`
- **Implementer (Assignee):** `Abolfazl Rahmati` (`rhmti01`) | **Independent Tester & PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** `NO-HTTP-API` *(UI Shell + Vite `/api/v1` Proxy per `DEC-33`)*
- **Allowed Files / Expected Change Areas:** `frontend/vite.config.ts`, `frontend/src/app/{App.tsx,router.tsx}`, `frontend/src/components/layout/AppShell.tsx`, `frontend/src/test/**`
- **Delivery Stage:** `P2-04 (Existing) + Stage 4 Deferred (G7 CI) + Sprint 1 Product Delivery` | **Dependencies:** `None`
- **Scope:** نگهداری اسکلت `frontend/` (`PR #10`) و سیم‌کشی Vite `/api/v1` proxy (`DEC-33`) + مسیرهای محصول در Sprint 1؛ کار `frontend-ci.yml` (Stage 4 `G7`) به Sprint بعدی موکول شده و تکمیل‌شده علامت نمی‌خورد.
- **Acceptance Criteria:** زیرساخت `frontend/` (Vite `/api/v1` proxy مطابق `DEC-33` و مسیرهای محصول در `router.tsx`) بدون کتابخانه ممنوعه با `vite build`، `tsc --noEmit` و `vitest run` (`AppShell` موبایل/دسکتاپ) به‌صورت محلی پاس می‌شود؛ کار CI خودکار (Stage 4 `G7`) به‌صراحت از تحویل فعلی تفکیک و به Sprint بعدی موکول شده است.
- **Test Method & Evidence:** `frontend-verify` (`typecheck`, `lint`, `vitest run`, `vite build`).
- **DoR / DoD:** DoR: `ADR-001` مصوب و مجوز محدود Sprint 1. DoD: اتصال Proxy و مسیرهای پایه با تست محلی سبز و تأیید `sanichi`.

### `[Task]: [S1-PB01-INT-01] پیاده‌سازی قرارداد ارتباطی و Mockهای API`
- **Task ID:** `S1-PB01-INT-01` | **Parent PB:** `PB01` | **Sprint:** `Sprint 1` | **Workstream:** `Integration` | **Estimate:** `3` pts (`1` Existing + `1` Stage 4 Deferred + `1` Product Delivery) | **Priority:** `Critical`
- **Implementer (Assignee):** `Abolfazl Rahmati` (`rhmti01`) | **Independent Tester & PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** `OP-ACC-01`..`OP-ACC-07` (`docs/contracts/openapi.yaml`)
- **Allowed Files / Expected Change Areas:** `frontend/src/mocks/**`, `docs/contracts/openapi.yaml` *(read-only reference unless Co-Signed)*
- **Delivery Stage:** `Stage 1–2 (Existing) + Stage 4 Deferred (G7 CI) + Sprint 1 Product Delivery` | **Dependencies:** `None`
- **Scope:** نگهداری `openapi.yaml` (`PR #15`) و ایجاد Mock Fixtureهای ایزوله در `frontend/src/mocks/` برای توسعه موازی FE؛ کار OpenAPI 3.1 Schema CI (Stage 4 `G7`) به Sprint بعدی موکول شده است.
- **Acceptance Criteria:** صفر `DEC-*` باز برای Sprint 1؛ Mockهای ایزوله `frontend/src/mocks/` دقیقاً منطبق با `OP-ACC-01..07` آماده توسعه موازی FE هستند (بدون تغییر `openapi.yaml` و بدون ادعای انجام Stage 4 CI).
- **Test Method & Evidence:** تطبیق Mockها با `docs/contracts/openapi.yaml` و Co-Signoff `rhmti01` + `sanichi`.
- **DoR / DoD:** DoR: قفل `DEC-*` (انجام‌شده). DoD: تحویل Mockها و تأیید `sanichi`.

### `[Task]: [S1-PB01-FE-01] طراحی و پیاده‌سازی صفحه ثبت‌نام (ACC-P01)`
- **Task ID:** `S1-PB01-FE-01` | **Parent PB:** `PB01` | **Sprint:** `Sprint 1` | **Workstream:** `Frontend` | **Estimate:** `3` pts (Product Delivery) | **Priority:** `High`
- **Implementer (Assignee):** `Abolfazl Rahmati` (`rhmti01`) | **Independent Tester & PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** `OP-ACC-01`, `OP-ACC-02` (`ACC-P01`)
- **Allowed Files / Expected Change Areas:** `frontend/src/pages/**`, `frontend/src/components/**`, `frontend/src/lib/**`, `frontend/src/app/router.tsx`, `frontend/src/test/**`
- **Delivery Stage:** `Product Delivery (Parallel w/ Mocks)` | **Dependencies:** `S1-PB01-INFRA-01; S1-PB01-INT-01; S1-PB02-FE-01`
- **Scope:** صفحه مهمان `/register` (`ACC-P01`) با `react-hook-form`، Fetch + `X-CSRFToken`، نگاشت خطاهای سرور و هدایت به `/login` (`DEC-02`).
- **Acceptance Criteria:** ارسال فرم معتبر `OP-ACC-02` را فراخوانی و به `/login` هدایت می‌کند؛ خطاهای `409 CONCURRENT_CONFLICT` (ایمیل یا تلفن تکراری) و `400 FIELD_INVALID` دقیقاً روی فیلد متناظر فرم نگاشت می‌شوند؛ کاربر واردشده ریدایرکت می‌شود؛ RTL پاس است.
- **Test Method & Evidence:** `frontend-verify` (Vitest + RTL).
- **DoR / DoD:** DoR: مجوز محدود Sprint 1 و ادغام `S1-PB02-FE-01`. DoD: تست محلی سبز و تأیید `sanichi`.

### `[Task]: [S1-PB02-BE-01] طراحی و پیاده‌سازی سازوکار احراز هویت (EmailOrPhoneBackend)`
- **Task ID:** `S1-PB02-BE-01` | **Parent PB:** `PB02` | **Sprint:** `Sprint 1` | **Workstream:** `Backend` | **Estimate:** `2` pts (Stage 6 `MCR-001`) | **Priority:** `Critical`
- **Implementer (Assignee):** `Sana Salimi` (`sanichi`) | **Independent Tester & PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Contract / Operation Refs:** `NO-HTTP-API` *(MCR-001 §6 Auth Backend supporting `OP-ACC-03`)*
- **Allowed Files / Expected Change Areas:** `backend/apps/accounts/backends.py`, `backend/config/settings.py`, `backend/apps/accounts/tests.py`
- **Delivery Stage:** `Stage 6 (MCR-001 Foundation in Sprint 1)` | **Dependencies:** `S1-PB01-MODEL-01`
- **Scope:** پیاده‌سازی `EmailOrPhoneBackend` و ثبت در `AUTHENTICATION_BACKENDS` برای ورود با ایمیل یا موبایل ۱۱ رقمی (`DEC-01`) با کنترل `is_active`.
- **Acceptance Criteria:** ورود با ایمیل یا تلفن ۱۱ رقمی کاربر فعال موفق و سایر حالات (کاربر غیرفعال، رمز غلط، `username` داخلی) به‌صورت خنثی `None` است.
- **Test Method & Evidence:** `django-verify` و تست واحد `authenticate()` در `backend/apps/accounts/tests.py`.
- **DoR / DoD:** DoR: تکمیل `S1-PB01-MODEL-01`. DoD: تست سبز و تأیید `rhmti01`.

### `[Task]: [S1-PB02-BE-02] پیاده‌سازی زیرساخت امنیت نشست، CSRF و خطاهای API احراز هویت`
- **Task ID:** `S1-PB02-BE-02` | **Parent PB:** `PB02` | **Sprint:** `Sprint 1` | **Workstream:** `Backend` | **Estimate:** `2` pts (Product Delivery) | **Priority:** `Critical`
- **Implementer (Assignee):** `Sana Salimi` (`sanichi`) | **Independent Tester & PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Contract / Operation Refs:** `OP-ACC-01` (`GET /api/v1/auth/csrf/`) + Core JSON Error Boundary
- **Allowed Files / Expected Change Areas:** `backend/apps/core/*.py`, `backend/apps/accounts/{views.py,urls.py,tests.py}`, `backend/config/{settings.py,urls.py}`
- **Delivery Stage:** `Product Delivery (After MCR-001 Foundation)` | **Dependencies:** `S1-PB01-INT-01; S1-PB02-BE-01`
- **Scope:** پیاده‌سازی `GET /api/v1/auth/csrf/` (`OP-ACC-01`)، لایه مشترک خطای JSON در `apps/core` (`AUTH_REQUIRED`, `PERMISSION_DENIED`, `FIELD_INVALID`, `DATABASE_FAILURE`) و تنظیمات `DEC-33` بدون تغییر `/admin/`.
- **Acceptance Criteria:** درخواست‌های API بدون نشست/CSRF فقط JSON برمی‌گردانند (بدون HTML 302/403)؛ `/admin/` دست‌نخورده می‌ماند.
- **Test Method & Evidence:** `django-verify` با `enforce_csrf_checks=True` روی PostgreSQL 17.
- **DoR / DoD:** DoR: ادغام `S1-PB02-BE-01`. DoD: تست سبز و تأیید `rhmti01`.

### `[Task]: [S1-PB02-BE-03] پیاده‌سازی API ورود (OP-ACC-03)`
- **Task ID:** `S1-PB02-BE-03` | **Parent PB:** `PB02` | **Sprint:** `Sprint 1` | **Workstream:** `Backend` | **Estimate:** `2` pts (Product Delivery) | **Priority:** `Critical`
- **Implementer (Assignee):** `Sana Salimi` (`sanichi`) | **Independent Tester & PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Contract / Operation Refs:** `OP-ACC-03` (`POST /api/v1/auth/login/`)
- **Allowed Files / Expected Change Areas:** `backend/apps/accounts/{forms.py,views.py,urls.py,tests.py}`
- **Delivery Stage:** `Product Delivery` | **Dependencies:** `S1-PB02-BE-01; S1-PB02-BE-02`
- **Scope:** پیاده‌سازی `POST /api/v1/auth/login/` (`OP-ACC-03`) با `EmailOrPhoneBackend` و `login()` (چرخش داخلی CSRF بدون فراخوانی تکراری زائد) و پاسخ `401 AUTH_INVALID` خنثی.
- **Acceptance Criteria:** `AC-03`, `AC-04`؛ ورود معتبر `sessionid` و `csrftoken` چرخیده و `SafeUser` برمی‌گرداند.
- **Test Method & Evidence:** `django-verify` روی PostgreSQL 17.
- **DoR / DoD:** DoR: ادغام `S1-PB02-BE-02`. DoD: تست سبز و تأیید `rhmti01`.

### `[Task]: [S1-PB02-FE-01] پیاده‌سازی مدیریت وضعیت احراز هویت و حفاظت مسیرها`
- **Task ID:** `S1-PB02-FE-01` | **Parent PB:** `PB02` | **Sprint:** `Sprint 1` | **Workstream:** `Frontend` | **Estimate:** `2` pts (Product Delivery) | **Priority:** `Critical`
- **Implementer (Assignee):** `Abolfazl Rahmati` (`rhmti01`) | **Independent Tester & PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** `OP-ACC-01` (`GET /api/v1/auth/csrf/`)
- **Allowed Files / Expected Change Areas:** `frontend/src/lib/http.ts`, `frontend/src/app/**`, `frontend/src/components/**`, `frontend/src/test/**`
- **Delivery Stage:** `Product Delivery (Parallel w/ Mocks)` | **Dependencies:** `S1-PB01-INFRA-01; S1-PB01-INT-01`
- **Scope:** `AuthProvider` (React Context سبک)، ارتقای `http.ts` با `credentials: "include"` و `X-CSRFToken` و `ProtectedRoute`/`GuestOnlyRoute` بدون بازپخش خودکار عملیات مسدودشده (`10` §4).
- **Acceptance Criteria:** بوت‌استرپ نشست با `OP-ACC-01` و هدایت امن در `AUTH_REQUIRED` با تست‌های RTL تایید می‌شوند.
- **Test Method & Evidence:** `frontend-verify` (Vitest + RTL).
- **DoR / DoD:** DoR: مجوز محدود Sprint 1 و ادغام `INFRA-01`/`INT-01`. DoD: تست محلی سبز و تأیید `sanichi`.

### `[Task]: [S1-PB02-FE-02] طراحی و پیاده‌سازی صفحه ورود (ACC-P02)`
- **Task ID:** `S1-PB02-FE-02` | **Parent PB:** `PB02` | **Sprint:** `Sprint 1` | **Workstream:** `Frontend` | **Estimate:** `2` pts (Product Delivery) | **Priority:** `Critical`
- **Implementer (Assignee):** `Abolfazl Rahmati` (`rhmti01`) | **Independent Tester & PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** `OP-ACC-03` (`ACC-P02`)
- **Allowed Files / Expected Change Areas:** `frontend/src/pages/**`, `frontend/src/components/**`, `frontend/src/app/router.tsx`, `frontend/src/test/**`
- **Delivery Stage:** `Product Delivery (Parallel w/ Mocks)` | **Dependencies:** `S1-PB02-FE-01`
- **Scope:** صفحه `/login` (`ACC-P02`) با `react-hook-form` (`identifier`, `password`)، فراخوانی `OP-ACC-03`، بنر خنثی `AUTH_INVALID` و قفل ارسال.
- **Acceptance Criteria:** ورود موفق `AuthProvider` را به‌روزرسانی و خطای ورود را بدون افشای جزئیات نمایش می‌دهد؛ دکمه Submit تا زمانی که `isSubmitting` برابر `true` است غیرفعال (`disabled`) می‌ماند؛ RTL پاس است.
- **Test Method & Evidence:** `frontend-verify` (Vitest + RTL).
- **DoR / DoD:** DoR: ادغام `S1-PB02-FE-01`. DoD: تست محلی سبز و تأیید `sanichi`.

### `[Task]: [S1-PB03-BE-01] پیاده‌سازی API خروج و خاتمه نشست (OP-ACC-04)`
- **Task ID:** `S1-PB03-BE-01` | **Parent PB:** `PB03` | **Sprint:** `Sprint 1` | **Workstream:** `Backend` | **Estimate:** `1` pt (Product Delivery) | **Priority:** `High`
- **Implementer (Assignee):** `Sana Salimi` (`sanichi`) | **Independent Tester & PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Contract / Operation Refs:** `OP-ACC-04` (`POST /api/v1/auth/logout/`)
- **Allowed Files / Expected Change Areas:** `backend/apps/accounts/{views.py,urls.py,tests.py}`
- **Delivery Stage:** `Product Delivery` | **Dependencies:** `S1-PB02-BE-02; S1-PB02-BE-03`
- **Scope:** View `POST /api/v1/auth/logout/` (`OP-ACC-04`) نیازمند نشست و CSRF با اجرای `logout(request)` و رد `GET` (405).
- **Acceptance Criteria:** `POST` معتبر نشست را باطل کرده و پاسخ دقیق OpenAPI `{"data":{"logged_out":true},"meta":null,"error":null}` را برمی‌گرداند به‌طوری‌که `OP-ACC-05` بعدی `AUTH_REQUIRED` بدهد؛ `GET` و `POST` بدون CSRF رد می‌شوند.
- **Test Method & Evidence:** `django-verify` روی PostgreSQL 17.
- **DoR / DoD:** DoR: ادغام `S1-PB02-BE-03`. DoD: تست سبز و تأیید `rhmti01`.

### `[Task]: [S1-PB03-FE-01] پیاده‌سازی عملیات خروج در رابط کاربری (ACC-P05)`
- **Task ID:** `S1-PB03-FE-01` | **Parent PB:** `PB03` | **Sprint:** `Sprint 1` | **Workstream:** `Frontend` | **Estimate:** `1` pt (Product Delivery) | **Priority:** `High`
- **Implementer (Assignee):** `Abolfazl Rahmati` (`rhmti01`) | **Independent Tester & PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** `OP-ACC-04` (`ACC-P05`)
- **Allowed Files / Expected Change Areas:** `frontend/src/components/layout/AppShell.tsx`, `frontend/src/lib/**`, `frontend/src/test/**`
- **Delivery Stage:** `Product Delivery (Parallel w/ Mocks)` | **Dependencies:** `S1-PB02-FE-01`
- **Scope:** دکمه خروج در `AppShell` با ارسال `POST` + `X-CSRFToken` به `OP-ACC-04` و ریست `AuthProvider`.
- **Acceptance Criteria:** خروج وضعیت نشست کلاینت را پاک و مسیر محافظت‌شده کاربر را به `/login` هدایت می‌کند؛ RTL پاس است.
- **Test Method & Evidence:** `frontend-verify` (Vitest + RTL).
- **DoR / DoD:** DoR: ادغام `S1-PB02-FE-01`. DoD: تست محلی سبز و تأیید `sanichi`.

### `[Task]: [S1-PB04-BE-01] پیاده‌سازی API مشاهده و ویرایش پروفایل (OP-ACC-05, OP-ACC-06)`
- **Task ID:** `S1-PB04-BE-01` | **Parent PB:** `PB04` | **Sprint:** `Sprint 1` | **Workstream:** `Backend` | **Estimate:** `2` pts (Product Delivery) | **Priority:** `Medium`
- **Implementer (Assignee):** `Sana Salimi` (`sanichi`) | **Independent Tester & PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Contract / Operation Refs:** `OP-ACC-05` (`GET /api/v1/auth/me/`), `OP-ACC-06` (`PATCH /api/v1/auth/me/`)
- **Allowed Files / Expected Change Areas:** `backend/apps/accounts/{forms.py,views.py,urls.py,tests.py}`
- **Delivery Stage:** `Product Delivery` | **Dependencies:** `S1-PB02-BE-02; S1-PB02-BE-03`
- **Scope:** `GET`/`PATCH /api/v1/auth/me/` صرفاً روی `request.user` (`DEC-03`: فقط `first_name`/`last_name` قابل ویرایش؛ `email`/`phone_number` فقط‌خواندنی؛ رد/نادیده‌گرفتن فیلدهای امنیتی و بدون `username`).
- **Acceptance Criteria:** `AC-05`؛ مهمان `AUTH_REQUIRED` می‌گیرد؛ تغییر فیلدهای امنیتی اعمال نمی‌شود.
- **Test Method & Evidence:** `django-verify` روی PostgreSQL 17.
- **DoR / DoD:** DoR: ادغام `S1-PB02-BE-03`. DoD: تست سبز و تأیید `rhmti01`.

### `[Task]: [S1-PB04-BE-02] پیاده‌سازی API تغییر گذرواژه (OP-ACC-07)`
- **Task ID:** `S1-PB04-BE-02` | **Parent PB:** `PB04` | **Sprint:** `Sprint 1` | **Workstream:** `Backend` | **Estimate:** `1` pt (Product Delivery) | **Priority:** `Medium`
- **Implementer (Assignee):** `Sana Salimi` (`sanichi`) | **Independent Tester & PR Reviewer:** `Abolfazl Rahmati` (`rhmti01`)
- **Contract / Operation Refs:** `OP-ACC-07` (`POST /api/v1/auth/password/change/`)
- **Allowed Files / Expected Change Areas:** `backend/apps/accounts/{forms.py,views.py,urls.py,tests.py}`
- **Delivery Stage:** `Product Delivery` | **Dependencies:** `S1-PB02-BE-02; S1-PB02-BE-03`
- **Scope:** `POST /api/v1/auth/password/change/` (`OP-ACC-07`, `DEC-04`) با ۴ validator (`DEC-PWD-01`)، `update_session_auth_hash` و چرخش CSRF.
- **Acceptance Criteria:** تغییر موفق رمز را به‌روزرسانی و نشست فعلی را حفظ می‌کند؛ رمز ضعیف یا فعلی غلط `400 FIELD_INVALID` برمی‌گرداند.
- **Test Method & Evidence:** `django-verify` روی PostgreSQL 17.
- **DoR / DoD:** DoR: ادغام `S1-PB02-BE-03`. DoD: تست سبز و تأیید `rhmti01`.

### `[Task]: [S1-PB04-FE-01] طراحی و پیاده‌سازی صفحه پروفایل (ACC-P03, ACC-P04)`
- **Task ID:** `S1-PB04-FE-01` | **Parent PB:** `PB04` | **Sprint:** `Sprint 1` | **Workstream:** `Frontend` | **Estimate:** `2` pts (Product Delivery) | **Priority:** `Medium`
- **Implementer (Assignee):** `Abolfazl Rahmati` (`rhmti01`) | **Independent Tester & PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** `OP-ACC-05`, `OP-ACC-06` (`ACC-P03`, `ACC-P04`)
- **Allowed Files / Expected Change Areas:** `frontend/src/pages/**`, `frontend/src/components/**`, `frontend/src/app/router.tsx`, `frontend/src/test/**`
- **Delivery Stage:** `Product Delivery (Parallel w/ Mocks)` | **Dependencies:** `S1-PB02-FE-01`
- **Scope:** صفحه محافظت‌شده `/profile` (`ACC-P03`/`ACC-P04`) با نمایش `SafeUser` (فقط‌خواندنی `email`/`phone_number`) و فرم RHF ویرایش `first_name`/`last_name`.
- **Acceptance Criteria:** مهمان به `/login` هدایت می‌شود؛ فقط فیلدهای مجاز نمایش و ویرایش می‌شوند و نمایش یا ارسال `username`، `is_staff` و `is_active` در رابط کاربری پروفایل اکیداً ممنوع است؛ RTL پاس است.
- **Test Method & Evidence:** `frontend-verify` (Vitest + RTL).
- **DoR / DoD:** DoR: ادغام `S1-PB02-FE-01`. DoD: تست محلی سبز و تأیید `sanichi`.

### `[Task]: [S1-PB04-FE-02] طراحی و پیاده‌سازی فرم تغییر گذرواژه`
- **Task ID:** `S1-PB04-FE-02` | **Parent PB:** `PB04` | **Sprint:** `Sprint 1` | **Workstream:** `Frontend` | **Estimate:** `1` pt (Product Delivery) | **Priority:** `Medium`
- **Implementer (Assignee):** `Abolfazl Rahmati` (`rhmti01`) | **Independent Tester & PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** `OP-ACC-07` (`ACC-P04`)
- **Allowed Files / Expected Change Areas:** `frontend/src/pages/**`, `frontend/src/components/**`, `frontend/src/test/**`
- **Delivery Stage:** `Product Delivery (Parallel w/ Mocks)` | **Dependencies:** `S1-PB04-FE-01`
- **Scope:** کامپوننت فرم تغییر گذرواژه (`OP-ACC-07`) در `/profile` با RHF، قفل ارسال و نگاشت خطاها.
- **Acceptance Criteria:** ارسال معتبر `OP-ACC-07` را با CSRF فراخوانی و خطاهای سرور را روی فیلدها نمایش می‌دهد؛ RTL پاس است.
- **Test Method & Evidence:** `frontend-verify` (Vitest + RTL).
- **DoR / DoD:** DoR: ادغام `S1-PB04-FE-01`. DoD: تست محلی سبز و تأیید `sanichi`.

### `[Task]: [S1-PB04-TEST-01] طراحی و پیاده‌سازی تست‌های یکپارچه API`
- **Task ID:** `S1-PB04-TEST-01` | **Parent PB:** `PB04` | **Sprint:** `Sprint 1` | **Workstream:** `Testing` | **Estimate:** `3` pts (Product Delivery) | **Priority:** `High`
- **Implementer (Assignee):** `Abolfazl Rahmati` (`rhmti01`) *(تست مستقل Backend)* | **PR Reviewer:** `Sana Salimi` (`sanichi`) *(بررسی کیفیت Suite؛ نه تست مستقل BE خودش)*
- **Contract / Operation Refs:** `OP-ACC-01`..`OP-ACC-07`
- **Allowed Files / Expected Change Areas:** `backend/apps/accounts/test_*.py`
- **Delivery Stage:** `Product Delivery (After Backend APIs)` | **Dependencies:** `S1-PB01-BE-01; S1-PB02-BE-03; S1-PB03-BE-01; S1-PB04-BE-01; S1-PB04-BE-02`
- **Scope:** مجموعه تست مستقل API/CSRF (`enforce_csrf_checks=True`) روی PostgreSQL 17 برای تمام `OP-ACC-01..07` و `AC-01..05`.
- **Acceptance Criteria:** ۱۰۰٪ `AC-01..05` و مرزهای CSRF/JSON بدون نشت HTML 302/403 و با حفظ تست‌های پایه پاس می‌شوند.
- **Test Method & Evidence:** `django-verify` (`python manage.py test --verbosity 2`).
- **DoR / DoD:** DoR: ادغام تمام APIهای Sprint 1. DoD: تست سبز و تأیید `sanichi`.

### `[Task]: [S1-PB04-INT-02] یکپارچه‌سازی Frontend و Backend و تست پذیرش Sprint (GATE-ACC)`
- **Task ID:** `S1-PB04-INT-02` | **Parent PB:** `PB04` | **Sprint:** `Sprint 1` | **Workstream:** `Integration` | **Estimate:** `2` pts (Product Delivery) | **Priority:** `High`
- **Implementer (Assignee):** `Abolfazl Rahmati` (`rhmti01`) | **Independent Tester & PR Reviewer:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** `OP-ACC-01`..`OP-ACC-07` (`GATE-ACC`)
- **Allowed Files / Expected Change Areas:** `frontend/e2e/**`, `frontend/src/**`, `frontend/vite.config.ts`
- **Delivery Stage:** `Product Delivery (Live Integration)` | **Dependencies:** `S1-PB01-FE-01; S1-PB02-FE-02; S1-PB03-FE-01; S1-PB04-FE-02; S1-PB04-TEST-01`
- **Scope:** جایگزینی Mockها با API زنده از طریق Vite Proxy (`DEC-33`) و اجرای Playwright E2E کامل `GATE-ACC` روی PostgreSQL 17.
- **Acceptance Criteria:** نشست واقعی مرورگر در رفرش پایدار و با خروج باطل می‌شود؛ خطاهای زنده در UI نگاشت می‌شوند؛ `GATE-ACC` Playwright پاس است.
- **Test Method & Evidence:** Playwright E2E + PostgreSQL 17 + `frontend-verify`.
- **DoR / DoD:** DoR: تکمیل تمام FEها و `S1-PB04-TEST-01`. DoD: تست محلی و E2E سبز و تأیید `sanichi`.

### `[Task]: [S2-PB05-BE-01] Harden CategoryAdmin Permissions, Public Categories Read Endpoint & Tests`
- **Task ID:** `S2-PB05-BE-01` | **Parent PB:** `PB05` | **Sprint:** `Sprint 2` | **Workstream:** `Backend` | **Estimate:** `2` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB01-INT-01`
- **Status Dimensions:** Implementation: `PARTIALLY_IMPLEMENTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-CAT-01 + /admin/ NO-HTTP-API; Peer Review: Abolfazl Rahmati] Audit existing CategoryAdmin permissions and DEC-24 slug rules without duplicating ModelAdmin, add public GET categories JSON endpoint for React filters/forms, and verify CRUD/SET_NULL integrity.
- **Existing Implementation Evidence:** `backend/apps/catalog/{models.py,admin.py,migrations/0001_initial.py}` (`CategoryAdmin` exists) (`46df0c6` / PR #2 (`46df0c6`); Tests: `catalog/tests.py` exists (model baseline; not re-run in Stage 3))
- **Remaining Work:** Close `DEC-24`; audit `CategoryAdmin` & add public `OP-CAT-01` GET endpoint.
- **Acceptance Criteria:** Staff admin can CRUD categories in /admin/ and non-staff are denied; deleting Category sets Product.category=NULL (BR-10); public OP-CAT-01 GET returns sorted categories cleanly; PostgreSQL tests pass.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S2-PB06-INT-01] Finalize Layer 2 Catalog API, Multipart Image Policy & Sprint 3 Auction Hook`
- **Task ID:** `S2-PB06-INT-01` | **Parent PB:** `PB06` | **Sprint:** `Sprint 2` | **Workstream:** `Integration` | **Estimate:** `3` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB01-INT-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-CAT-01..06; Co-Signoff: Sana Salimi] Close DEC-05..09, 13, 20, 24, 27 and OQ-PM-01 (Sprint 2 PB06 vs Sprint 3 PB11 C1 boundary); publish OpenAPI 3.1 Catalog schemas, pagination, multipart image specs, and detail DTO auction slot.
- **Existing Implementation Evidence:** `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`); Tests: None)
- **Remaining Work:** Close blocking Sprint DEC-* gates & implement S2-PB06-INT-01.
- **Acceptance Criteria:** All Sprint 2 Catalog DEC-* gates and OQ-PM-01 have Project Lead sign-off; published OpenAPI 3.1 OP-CAT-* contracts and mocks decouple Sprint 2 FE and BE development.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S2-PB06-BE-01] Implement Product Creation Form, Multipart Image Upload & Seller Auth View`
- **Task ID:** `S2-PB06-BE-01` | **Parent PB:** `PB06` | **Sprint:** `Sprint 2` | **Workstream:** `Backend` | **Estimate:** `3` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB02-BE-02; S1-PB02-BE-03; S2-PB05-BE-01; S2-PB06-INT-01`
- **Status Dimensions:** Implementation: `PARTIALLY_IMPLEMENTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-CAT-03; Peer Review: Abolfazl Rahmati] Build catalog ProductCreateForm and authenticated CSRF POST View handling optional category, optional multipart image validation (DEC-13, backend/media/), server seller=request.user (BR-03), and Sprint 3 AUCTION guard (BR-22).
- **Existing Implementation Evidence:** `backend/apps/catalog/{models.py,migrations/0002..0005.py}` (`Product` model exists) (`46df0c6` / PR #2 (`46df0c6`); Tests: `catalog/tests.py` exists (model baseline))
- **Remaining Work:** Close `DEC-09,13,20` + `OQ-PM-01`; implement `OP-CAT-03` create Form/View/upload.
- **Acceptance Criteria:** Authenticated seller creates DIRECT product (AC-06) with or without image/category and seller=request.user; invalid price/image or injected seller fails cleanly; zero orphan Product(AUCTION) without Auction allowed.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S2-PB06-FE-01] Build Create Product Page (CAT-P03) with Image Upload & Sale-Type Switch`
- **Task ID:** `S2-PB06-FE-01` | **Parent PB:** `PB06` | **Sprint:** `Sprint 2` | **Workstream:** `Frontend` | **Estimate:** `3` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB02-FE-01; S2-PB06-INT-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-CAT-01, OP-CAT-03; Peer Review: Sana Salimi] Implement protected CAT-P03 RHF page with category select, optional image upload/preview, price validation, Fetch multipart/form-data + CSRF upload, and Sprint 3 PB11 sale_type extension slot.
- **Existing Implementation Evidence:** `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`); Tests: None)
- **Remaining Work:** Close blocking Sprint DEC-* gates & implement S2-PB06-FE-01.
- **Acceptance Criteria:** Guests redirect to ACC-P02; optional category/image work cleanly over multipart Fetch; validation errors map to RHF fields without any seller input field; RTL tests pass.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S2-PB07-BE-01] Implement Seller My-Products List & Immutability-Enforced Edit API (CAT-07,08)`
- **Task ID:** `S2-PB07-BE-01` | **Parent PB:** `PB07` | **Sprint:** `Sprint 2` | **Workstream:** `Backend` | **Estimate:** `3` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S2-PB06-BE-01`
- **Status Dimensions:** Implementation: `PARTIALLY_IMPLEMENTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-CAT-04, OP-CAT-06; Peer Review: Abolfazl Rahmati] Build authenticated GET My Products (seller=request.user) and PATCH/POST Product Edit View calling full_clean() inside row-locked atomic check to enforce BR-11/BR-12 & DEC-06..08 lock rules.
- **Existing Implementation Evidence:** `backend/apps/catalog/models.py` (`Product.clean()`) (`46df0c6` / PR #2 (`46df0c6`); Tests: `catalog/tests.py` exists)
- **Remaining Work:** Close `DEC-06..08,20,27`; implement `OP-CAT-04` & `OP-CAT-06` row-locked edit.
- **Acceptance Criteria:** Non-owner edit attempts fail with PERMISSION_DENIED; updating sale_type/seller/price when Order/Auction/Bid exists fails with FIELD_INVALID cleanly without mutating DB.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S2-PB07-FE-01] Build My Products (CAT-P05) & Seller Product Edit (CAT-P04) Pages`
- **Task ID:** `S2-PB07-FE-01` | **Parent PB:** `PB07` | **Sprint:** `Sprint 2` | **Workstream:** `Frontend` | **Estimate:** `3` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S2-PB06-FE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-CAT-04..06; Peer Review: Sana Salimi] Implement protected CAT-P05 list and CAT-P04 edit page showing status badges, disabling server-locked fields (sale_type/price per DEC-07/08), and handling permission/not-found errors.
- **Existing Implementation Evidence:** `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`); Tests: None)
- **Remaining Work:** Close blocking Sprint DEC-* gates & implement S2-PB07-FE-01.
- **Acceptance Criteria:** CAT-P05 displays seller items or empty state; CAT-P04 respects server lock flags cleanly and renders field/permission errors properly; RTL tests pass.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S2-PB08-BE-01] Implement Public Product Listing, Title Search, Category Filter & Pagination API`
- **Task ID:** `S2-PB08-BE-01` | **Parent PB:** `PB08` | **Sprint:** `Sprint 2` | **Workstream:** `Backend` | **Estimate:** `3` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S2-PB05-BE-01; S2-PB06-INT-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-CAT-02; Peer Review: Abolfazl Rahmati] Build public GET catalog View using select_related queries, availability policy (DEC-05), case-insensitive title search, category filter (DEC-24), pagination (DEC-27), and privacy-safe DTOs (DEC-26).
- **Existing Implementation Evidence:** `backend/apps/catalog/models.py` (`46df0c6` / PR #2 (`46df0c6`); Tests: None for HTTP list/search)
- **Remaining Work:** Close `DEC-05,24,26,27`; implement `OP-CAT-02` listing/search/filter/pagination.
- **Acceptance Criteria:** Title search + category filter return exact intersecting subset (AC-09) in O(1) queries via select_related with zero private seller PII exposed.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S2-PB08-FE-01] Build Catalog Listing, Search & Category Filter Pages (CAT-P01, CAT-P07)`
- **Task ID:** `S2-PB08-FE-01` | **Parent PB:** `PB08` | **Sprint:** `Sprint 2` | **Workstream:** `Frontend` | **Estimate:** `3` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB01-INFRA-01; S2-PB06-INT-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-CAT-01, OP-CAT-02; Peer Review: Sana Salimi] Build public CAT-P01/CAT-P07 catalog storefront, reusable ProductCard (Fixed vs Starting Price labels), URL-synced search/category filters, pagination (DEC-27), skeletons, and EmptyState.
- **Existing Implementation Evidence:** `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`); Tests: None)
- **Remaining Work:** Close blocking Sprint DEC-* gates & implement S2-PB08-FE-01.
- **Acceptance Criteria:** URL-synced search & category filters load intersecting results (AC-09); ProductCards accurately label DIRECT vs AUCTION and unavailable items; responsive grid & RTL tests pass.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S2-PB09-BE-01] Implement Product Detail JSON API with Safe Seller DTO & Action Flags`
- **Task ID:** `S2-PB09-BE-01` | **Parent PB:** `PB09` | **Sprint:** `Sprint 2` | **Workstream:** `Backend` | **Estimate:** `2` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S2-PB06-BE-01; S2-PB08-BE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-CAT-05; Peer Review: Abolfazl Rahmati] Build GET catalog detail View returning product attributes, safe seller metadata (DEC-26), viewer capability flags (is_owner, can_direct_purchase, can_edit, can_bid), and nullable auction INT-04 slot.
- **Existing Implementation Evidence:** `backend/apps/catalog/models.py` (`46df0c6` / PR #2 (`46df0c6`); Tests: None for HTTP detail)
- **Remaining Work:** Close `DEC-05,10,12,26`; implement `OP-CAT-05` detail DTO + capability flags.
- **Acceptance Criteria:** Missing or disallowed product returns RESOURCE_NOT_FOUND JSON; viewer flags accurately prevent owner direct-purchase capability while leaking zero private user fields.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S2-PB09-FE-01] Build Product Detail Page (CAT-P02) with Price Labels & Transaction Action Slots`
- **Task ID:** `S2-PB09-FE-01` | **Parent PB:** `PB09` | **Sprint:** `Sprint 2` | **Workstream:** `Frontend` | **Estimate:** `3` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S2-PB08-FE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-CAT-05; Peer Review: Sana Salimi] Build responsive CAT-P02 detail view rendering product details, image fallback, state-driven CTA buttons (Guest/Owner/Buyer/Unavailable without false Sold labels), and Sprint 3 AUC-P01/02 mount slot.
- **Existing Implementation Evidence:** `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`); Tests: None)
- **Remaining Work:** Close blocking Sprint DEC-* gates & implement S2-PB09-FE-01.
- **Acceptance Criteria:** Guest/Owner/Buyer/Unavailable states display accurate copy & CTAs (11-pages §4); closed non-ordered items never claim Sold (BR-14); 404 & RTL tests pass.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S2-PB09-TEST-01] Implement Backend Catalog API, Multipart Upload & AC-06/09 Verification Suite`
- **Task ID:** `S2-PB09-TEST-01` | **Parent PB:** `PB09` | **Sprint:** `Sprint 2` | **Workstream:** `Testing` | **Estimate:** `3` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S2-PB05-BE-01; S2-PB06-BE-01; S2-PB07-BE-01; S2-PB08-BE-01; S2-PB09-BE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-CAT-01..06; Independent Tester for Sana BE; PR Reviewer: Sana Salimi] Build PostgreSQL catalog API & security test suite verifying AC-06, AC-09, PB07 clean() edit locks, temp MEDIA_ROOT multipart image cleanup, and PB05 Admin permissions.
- **Existing Implementation Evidence:** `backend/apps/catalog/tests.py` (Phase 1 model tests) (`46df0c6` / PR #2 (`46df0c6`); Tests: Phase 1 model test file exists)
- **Remaining Work:** Close Sprint 2 DECs & BE tasks; implement `AC-06,09` + multipart API test suite.
- **Acceptance Criteria:** AC-06, AC-09, PB07 immutability, non-owner rejection, and PB05 Admin CRUD tests 100% pass on PostgreSQL 17 with isolated temp media and all 7 catalog model tests intact.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S3-PB10-INT-01] Finalize Layer 2 Direct Purchase Confirmation & Duplicate Policy Contract`
- **Task ID:** `S3-PB10-INT-01` | **Parent PB:** `PB10` | **Sprint:** `Sprint 3` | **Workstream:** `Integration` | **Estimate:** `2` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S2-PB06-INT-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-ORD-01; Co-Signoff: Sana Salimi] Close DEC-11 (ORD-P01 confirmation UX) and DEC-35 (duplicate purchase policy ORD-02), and lock OpenAPI 3.1 C2 Purchase POST DTO (product_id only, REGISTERED status, zero payment state).
- **Existing Implementation Evidence:** `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`); Tests: None)
- **Remaining Work:** Close blocking Sprint DEC-* gates & implement S3-PB10-INT-01.
- **Acceptance Criteria:** DEC-11 and DEC-35 approved by Project Lead; OP-ORD-01 JSON request/conflict/success contract and mocks unblock parallel PB10 FE/BE execution.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S3-PB10-BE-01] Implement Row-Locked Atomic Direct Purchase Service & JSON API (C2)`
- **Task ID:** `S3-PB10-BE-01` | **Parent PB:** `PB10` | **Sprint:** `Sprint 3` | **Workstream:** `Backend` | **Estimate:** `5` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S2-PB09-BE-01; S3-PB10-INT-01`
- **Status Dimensions:** Implementation: `PARTIALLY_IMPLEMENTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-ORD-01; Peer Review: Abolfazl Rahmati] Implement C2 direct purchase service & CSRF POST View in orders using transaction.atomic() + Product.objects.select_for_update(), server Order.amount=Product.price, buyer!=seller, and Product.is_available=False.
- **Existing Implementation Evidence:** `backend/apps/orders/{models.py,migrations/0001..0004.py}` (`Order` model/constraints exist) (`46df0c6` / PR #2 (`46df0c6`); Tests: `orders/tests.py` exists (model baseline))
- **Remaining Work:** Close `DEC-11,20,35`; implement `C2` `select_for_update()` direct purchase `OP-ORD-01`.
- **Acceptance Criteria:** Valid non-owner POST creates 1 Order(DIRECT, REGISTERED, amount=Product.price) and closes Product atomically (AC-10); self-purchase (AC-11) and competing concurrent purchases safely serialize to <= 1 Order without price/buyer spoofing.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S3-PB10-FE-01] Build Direct Purchase Confirmation & Outcome Flow (ORD-P01)`
- **Task ID:** `S3-PB10-FE-01` | **Parent PB:** `PB10` | **Sprint:** `Sprint 3` | **Workstream:** `Frontend` | **Estimate:** `3` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S2-PB09-FE-01; S3-PB10-INT-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-CAT-05, OP-ORD-01; Peer Review: Sana Salimi] Implement auth-guarded ORD-P01 confirmation & result flow (DEC-11) showing fixed price, non-payment notice (BR-20), submit lock, CONCURRENT_CONFLICT state refetch, and RTL tests.
- **Existing Implementation Evidence:** `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`); Tests: None)
- **Remaining Work:** Close blocking Sprint DEC-* gates & implement S3-PB10-FE-01.
- **Acceptance Criteria:** Buyer reviews fixed item summary before sending CSRF POST (product_id only); CONCURRENT_CONFLICT refetches fresh product state cleanly; success states Order registered without payment; RTL tests pass.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S3-PB10-TEST-01] Implement PostgreSQL Concurrent Direct Purchase & Rollback Tests (AC-10..12)`
- **Task ID:** `S3-PB10-TEST-01` | **Parent PB:** `PB10` | **Sprint:** `Sprint 3` | **Workstream:** `Testing` | **Estimate:** `3` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S3-PB10-BE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-ORD-01 / DB-G08; Independent Tester for Sana BE; PR Reviewer: Sana Salimi] Build multi-threaded PostgreSQL TransactionTestCase verifying AC-10, AC-11, AC-12 parallel buy race serialization, DEC-35 retry isolation, and mid-transaction rollback.
- **Existing Implementation Evidence:** `backend/apps/orders/tests.py` (`46df0c6` / PR #2 (`46df0c6`); Tests: Phase 1 model test file exists)
- **Remaining Work:** Close `DEC-11,35` & `S3-PB10-BE-01`; implement multi-threaded PG `DB-G08` `AC-10..12` suite.
- **Acceptance Criteria:** Parallel threads racing to buy the same DIRECT Product on PostgreSQL 17 deterministically produce exact 1 Order; mid-tx error rolls back is_available=True cleanly.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S3-PB11-INT-01] Finalize Layer 2 Auction Lifecycle, Asia/Tehran Timezone & Bid Privacy Contracts`
- **Task ID:** `S3-PB11-INT-01` | **Parent PB:** `PB11` | **Sprint:** `Sprint 3` | **Workstream:** `Integration` | **Estimate:** `2` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S2-PB06-INT-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-AUC-01..04; Co-Signoff: Sana Salimi] Close DEC-09, DEC-10, DEC-16, DEC-23, DEC-25 and publish OpenAPI 3.1 contracts for C1 atomic Product+Auction, INT-04 logical state, C3 concurrent Bid, and CON-03 Bid History.
- **Existing Implementation Evidence:** `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`); Tests: None)
- **Remaining Work:** Close blocking Sprint DEC-* gates & implement S3-PB11-INT-01.
- **Acceptance Criteria:** All Sprint 3 Auction/Bid DEC-* closed; OpenAPI DTO schemas define tz-aware Asia/Tehran timestamps, 5 auction states, BID_TOO_LOW/CONCURRENT_CONFLICT envelopes, and bidder privacy masking.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S3-PB11-BE-01] Implement Atomic Product-Auction Creation (C1) & Auction State Engine (INT-04)`
- **Task ID:** `S3-PB11-BE-01` | **Parent PB:** `PB11` | **Sprint:** `Sprint 3` | **Workstream:** `Backend` | **Estimate:** `3` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S2-PB06-BE-01; S2-PB09-BE-01; S3-PB11-INT-01`
- **Status Dimensions:** Implementation: `PARTIALLY_IMPLEMENTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-AUC-01 via OP-CAT-03/05/06; Peer Review: Abolfazl Rahmati] Build shared C1 atomic Product+Auction creation/edit Forms & service (catalog+auctions) using Asia/Tehran tz-aware clock and INT-04 dynamic highest-bid/5-state calculation wired into Catalog APIs.
- **Existing Implementation Evidence:** `backend/apps/auctions/{models.py,migrations/0001..0005.py}` (`Auction` model exists) (`46df0c6` / PR #2 (`46df0c6`); Tests: `auctions/tests.py` exists (model baseline))
- **Remaining Work:** Close `DEC-09,16,20`; implement `C1` atomic `Product+Auction` & `INT-04` state engine.
- **Acceptance Criteria:** Valid AUCTION save atomically creates Product+Auction (AC-07); invalid dates roll back leaving 0 orphan Products (AC-08); all 5 states compute accurately against timezone.now() without adding Auction.highest_bid.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S3-PB11-FE-01] Activate Auction Time Config in CAT-P03/P04 & Build Auction Status UI (AUC-P01)`
- **Task ID:** `S3-PB11-FE-01` | **Parent PB:** `PB11` | **Sprint:** `Sprint 3` | **Workstream:** `Frontend` | **Estimate:** `3` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S2-PB06-FE-01; S2-PB07-FE-01; S2-PB09-FE-01; S3-PB11-INT-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-AUC-01 / OP-CAT-03,05,06; Peer Review: Sana Salimi] Enable conditional start_at/end_at fields in CAT-P03/P04 respecting BR-31 locks and build AUC-P01 + AuctionStatusBadge in CAT-P02 formatted per DEC-16 without out-of-scope countdown timers.
- **Existing Implementation Evidence:** `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`); Tests: None)
- **Remaining Work:** Close blocking Sprint DEC-* gates & implement S3-PB11-FE-01.
- **Acceptance Criteria:** AUCTION product creation submits start_at/end_at cleanly and maps validation errors; AUC-P01 clearly renders all 5 logical server states and current highest bid or empty-bid notice; RTL tests pass.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S3-PB12-BE-01] Implement Row-Locked Concurrent Bid Validation & Placement API (C3)`
- **Task ID:** `S3-PB12-BE-01` | **Parent PB:** `PB12` | **Sprint:** `Sprint 3` | **Workstream:** `Backend` | **Estimate:** `5` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S3-PB11-BE-01`
- **Status Dimensions:** Implementation: `PARTIALLY_IMPLEMENTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-AUC-02; Peer Review: Abolfazl Rahmati] Build auctions BidForm and CSRF POST View/service (C3) acquiring Auction.select_for_update() lock (shared with C4 Finalize), enforcing start_at <= now < end_at (rejecting now==end_at), bidder!=seller, and min bid rules.
- **Existing Implementation Evidence:** `backend/apps/auctions/{models.py,migrations/0002..0005.py}` (`Bid` model exists) (`46df0c6` / PR #2 (`46df0c6`); Tests: `auctions/tests.py` exists (model baseline))
- **Remaining Work:** Close `DEC-16,20,23`; implement `C3` `Auction.select_for_update()` bid `OP-AUC-02`.
- **Acceptance Criteria:** First bid >= price and subsequent bids > highest persist atomically with server created_at; bids at now==end_at, by seller, <= highest, or on finalized/closed auctions fail safely with 0 rows added.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S3-PB12-FE-01] Build Bid Submission Form (AUC-P02) & Concurrent Conflict Refresh in CAT-P02`
- **Task ID:** `S3-PB12-FE-01` | **Parent PB:** `PB12` | **Sprint:** `Sprint 3` | **Workstream:** `Frontend` | **Estimate:** `3` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S3-PB11-FE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-AUC-02, OP-CAT-05; Peer Review: Sana Salimi] Build AUC-P02 RHF bid submission widget inside active CAT-P02 page (hidden for seller & inactive states) with submit lock, BID_TOO_LOW feedback, and automatic fresh-state reload on CONCURRENT_CONFLICT.
- **Existing Implementation Evidence:** `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`); Tests: None)
- **Remaining Work:** Close blocking Sprint DEC-* gates & implement S3-PB12-FE-01.
- **Acceptance Criteria:** Valid bid updates auction panel cleanly; stale concurrent bids trigger fresh refetch displaying updated highest bid alongside error; sellers & guests cannot trigger bids; RTL tests pass.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S3-PB12-TEST-01] Implement C1 Rollback, Server Time Boundary & PG Concurrent Bid Tests (AC-07,08,13..19)`
- **Task ID:** `S3-PB12-TEST-01` | **Parent PB:** `PB12` | **Sprint:** `Sprint 3` | **Workstream:** `Testing` | **Estimate:** `5` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S3-PB11-BE-01; S3-PB12-BE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-AUC-01, OP-AUC-02 / DB-G08; Independent Tester for Sana BE; PR Reviewer: Sana Salimi] Implement PostgreSQL test & TransactionTestCase suite validating AC-07, AC-08 C1 rollback, exact now==end_at clock cutoff, AC-13..18 bid rejections/accepts, and multi-threaded AC-19 concurrency.
- **Existing Implementation Evidence:** `backend/apps/auctions/tests.py` (`46df0c6` / PR #2 (`46df0c6`); Tests: Phase 1 model test file exists)
- **Remaining Work:** Close Sprint 3 DECs & BE tasks; implement PG `DB-G08` `AC-07,08,13..19` concurrency suite.
- **Acceptance Criteria:** 100% of AC-07, AC-08, AC-13..19 assertions pass on PostgreSQL 17; multi-threaded parallel equal bids deterministically allow at most 1 winner; 7 baseline auctions model tests intact.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S3-PB13-BE-01] Implement Role-Scoped Bid History & Seller My-Auctions JSON APIs (AUC-06,07)`
- **Task ID:** `S3-PB13-BE-01` | **Parent PB:** `PB13` | **Sprint:** `Sprint 3` | **Workstream:** `Backend` | **Estimate:** `3` pts (Provisional) | **Priority:** `Medium`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S3-PB12-BE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-AUC-03, OP-AUC-04; Peer Review: Abolfazl Rahmati] Build auctions GET views for auction bid history (AUC-06) and seller/user My Auctions (AUC-07, INT-09) enforcing DEC-10/DEC-25 masking (CON-03) and efficient annotation queries.
- **Existing Implementation Evidence:** `backend/apps/auctions/models.py` (`46df0c6` / PR #2 (`46df0c6`); Tests: None for HTTP history)
- **Remaining Work:** Close `DEC-10,23,25,27` (`CON-03`); implement `OP-AUC-03` & `OP-AUC-04`.
- **Acceptance Criteria:** Authorized viewers receive masked/filtered bid history ordered consistently per DEC-23 with zero bidder PII leaks; sellers see accurate bid counts & states for own auctions.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S3-PB13-FE-01] Build Bid History Table (AUC-P03) & Seller My-Auctions Page (AUC-P04)`
- **Task ID:** `S3-PB13-FE-01` | **Parent PB:** `PB13` | **Sprint:** `Sprint 3` | **Workstream:** `Frontend` | **Estimate:** `2` pts (Provisional) | **Priority:** `Medium`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S3-PB12-FE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-AUC-03, OP-AUC-04; Peer Review: Sana Salimi] Implement BidHistoryTable (AUC-P03 in CAT-P02) and protected seller AUC-P04 dashboard rendering server-masked bidder labels, DEC-16 timestamps, empty states, and permission notices.
- **Existing Implementation Evidence:** `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`); Tests: None)
- **Remaining Work:** Close blocking Sprint DEC-* gates & implement S3-PB13-FE-01.
- **Acceptance Criteria:** UI displays server-scoped bid rows without client identity leaks, renders empty/denied states cleanly, and lists seller auctions accurately on mobile/desktop; RTL tests pass.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S4-PB14-INT-01] Finalize Finalization Scheduler, Winner Privacy & Order Read Contracts`
- **Task ID:** `S4-PB14-INT-01` | **Parent PB:** `PB14` | **Sprint:** `Sprint 4` | **Workstream:** `Integration` | **Estimate:** `2` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S3-PB10-INT-01; S3-PB11-INT-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-ORD-02..04, OP-AUC-05 + C4 NO-HTTP-API; Co-Signoff: Sana Salimi] Close DEC-12, DEC-17, DEC-18, DEC-19, DEC-26, DEC-29, DEC-30 and AUD-06; publish OpenAPI 3.1 read contracts for ORD-P02..04 and AUC-P05 while confirming zero React finalize API.
- **Existing Implementation Evidence:** `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`); Tests: None)
- **Remaining Work:** Close blocking Sprint DEC-* gates & implement S4-PB14-INT-01.
- **Acceptance Criteria:** All Sprint 4 DEC-* and AUD-06 approved by Project Lead; locked OpenAPI Order & Outcome contracts decouple S4-PB15-FE-01 and confirm C4 remains strictly server-driven.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S4-PB14-BE-01] Implement Internal ORD-07 Order Factory & Atomic/Idempotent Finalize Service (C4)`
- **Task ID:** `S4-PB14-BE-01` | **Parent PB:** `PB14` | **Sprint:** `Sprint 4` | **Workstream:** `Backend` | **Estimate:** `5` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S3-PB10-BE-01; S3-PB12-BE-01; S4-PB14-INT-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [NO-HTTP-API / Internal C4 & ORD-07; Peer Review: Abolfazl Rahmati] Build internal server-only ORD-07 Order(AUCTION) service and C4 finalize_auction locking Auction row via select_for_update() (shared with C3), creating 1 winning Order or no-winner closure idempotently without HTTP triggers.
- **Existing Implementation Evidence:** `backend/apps/auctions/models.py`, `backend/apps/orders/models.py` (`46df0c6` / PR #2 (`46df0c6`); Tests: Phase 1 model test files exist)
- **Remaining Work:** Close `DEC-12,23,30`, `AUD-06`; implement internal `ORD-07` & `C4` idempotent finalizer.
- **Acceptance Criteria:** Due auction with bids creates 1 Order(AUCTION) matching winning_bid + sets finalized_at & is_available=False (AC-20); 0-bid due auction sets finalized_at with 0 Orders (AC-21); retries stay idempotent (AC-22); zero public finalize API exists.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S4-PB14-BE-02] Implement Periodic Finalization Management Command & Scheduler Runner (AUC-10)`
- **Task ID:** `S4-PB14-BE-02` | **Parent PB:** `PB14` | **Sprint:** `Sprint 4` | **Workstream:** `Backend` | **Estimate:** `2` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S4-PB14-BE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [NO-HTTP-API / CLI Scheduler AUC-10; Peer Review: Abolfazl Rahmati] Implement Django management command and DEC-18 periodic scheduler configuration sweeping overdue unfinalized auctions (end_at <= now, finalized_at is None) independently of browser traffic with per-auction error isolation.
- **Existing Implementation Evidence:** `backend/apps/auctions/models.py` (`46df0c6` / PR #2 (`46df0c6`); Tests: None)
- **Remaining Work:** Close `DEC-18`; implement `manage.py` periodic finalization command & scheduler.
- **Acceptance Criteria:** Running command finalizes all overdue auctions safely while skipping active/already-finalized items; single-item errors log safely without halting backlog catch-up (BR-37).
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S4-PB14-TEST-01] Implement PG Finalization Winner/No-Winner, Idempotency & Bid-Race Tests (AC-20..22)`
- **Task ID:** `S4-PB14-TEST-01` | **Parent PB:** `PB14` | **Sprint:** `Sprint 4` | **Workstream:** `Testing` | **Estimate:** `5` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S4-PB14-BE-01; S4-PB14-BE-02`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [NO-HTTP-API / Internal C4/ORD-07/C3 / DB-G08; Independent Tester for Sana BE; PR Reviewer: Sana Salimi] Build PostgreSQL TransactionTestCase suite proving AC-20, AC-21, AC-22 idempotency, mid-transaction ORD-07 rollback, early-cutoff no-op, and multi-threaded bid-vs-finalize race safety (BR-39).
- **Existing Implementation Evidence:** `backend/apps/auctions/tests.py`, `backend/apps/orders/tests.py` (`46df0c6` / PR #2 (`46df0c6`); Tests: Phase 1 model test files exist)
- **Remaining Work:** Close Sprint 4 DECs & BE tasks; implement PG `DB-G08` `AC-20..22` bid-vs-finalize suite.
- **Acceptance Criteria:** Concurrent finalizations and end_at-boundary bid-vs-finalize races on PostgreSQL 17 deterministically produce <= 1 consistent Order with zero orphaned states.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S4-PB15-BE-01] Implement Buyer Purchases, Seller Sales, Order Detail & Outcome APIs (AC-23,25)`
- **Task ID:** `S4-PB15-BE-01` | **Parent PB:** `PB15` | **Sprint:** `Sprint 4` | **Workstream:** `Backend` | **Estimate:** `3` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S3-PB10-BE-01; S4-PB14-BE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-ORD-02..04, OP-AUC-05; Peer Review: Abolfazl Rahmati] Build authenticated GET Views for ORD-04 (My Purchases), ORD-05 (My Sales), ORD-06 (authorization-checked Order Detail blocking strangers AC-23), and AUC-11 read-only auction outcome DTO.
- **Existing Implementation Evidence:** `backend/apps/orders/models.py`, `backend/apps/auctions/models.py` (`46df0c6` / PR #2 (`46df0c6`); Tests: None for HTTP order/outcome)
- **Remaining Work:** Close `DEC-12,16,20,26,27`; implement `OP-ORD-02..04` & `OP-AUC-05`.
- **Acceptance Criteria:** Buyer/seller lists filter accurately by request.user; third-party Order Detail requests return PERMISSION_DENIED/RESOURCE_NOT_FOUND leaking zero order fields (AC-23); AUCTION orders match winning_bid (AC-25).
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S4-PB15-FE-01] Build Order History (ORD-P02,P03), Order Detail (ORD-P04) & Auction Outcome (AUC-P05)`
- **Task ID:** `S4-PB15-FE-01` | **Parent PB:** `PB15` | **Sprint:** `Sprint 4` | **Workstream:** `Frontend` | **Estimate:** `5` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S3-PB10-FE-01; S3-PB13-FE-01; S4-PB14-INT-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [OP-ORD-02..04, OP-AUC-05; Peer Review: Sana Salimi] Implement protected ORD-P02, ORD-P03, ORD-P04 pages and AUC-P05 result panel highlighting non-payment REGISTERED status (BR-20), no-winner vs sold clarity (BR-14), AC-23 denial state, and RTL tests.
- **Existing Implementation Evidence:** `None` (target Sprint 2–4 FE/INT deliverable; `frontend/` shell exists in `da7eee1`) (`ae95865` (shell only) / PR #10 (`da7eee1`); Tests: None)
- **Remaining Work:** Close blocking Sprint DEC-* gates & implement S4-PB15-FE-01.
- **Acceptance Criteria:** My Purchases & My Sales separate cleanly; ORD-P04 shows non-payment registered notice and denies unauthorized viewers cleanly; AUC-P05 never labels no-winner auctions as Sold; RTL tests pass.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S4-PB16-BE-01] Harden Django Admin Permissions, Intervention Guardrails & AC-24 Tests`
- **Task ID:** `S4-PB16-BE-01` | **Parent PB:** `PB16` | **Sprint:** `Sprint 4` | **Workstream:** `Backend` | **Estimate:** `2` pts (Provisional) | **Priority:** `Medium`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S4-PB14-BE-01; S4-PB15-BE-01`
- **Status Dimensions:** Implementation: `PARTIALLY_IMPLEMENTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [NO-HTTP-API / /admin/ DjangoTemplates; Peer Review: Abolfazl Rahmati] Audit existing 6 ModelAdmin classes without duplicating them, enforce DEC-17/19 intervention & deactivation guardrails preserving DjangoTemplates (/admin/), and write AC-24 permission/readonly test suite.
- **Existing Implementation Evidence:** `backend/apps/{accounts,catalog,auctions,orders}/admin.py` (6 `ModelAdmin`s exist) (`46df0c6` / PR #2 (`46df0c6`); Tests: Phase 1 admin baseline)
- **Remaining Work:** Close `DEC-17,19`; audit permissions/guardrails & add `AC-24` tests.
- **Acceptance Criteria:** Staff/superuser permissions match BR-06 & DEC-17/19; non-staff blocked from /admin/; BidAdmin & OrderAdmin block add/change/delete; AC-24 tests pass on PostgreSQL 17.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S4-PB16-BE-02] Implement Idempotent SEED-01..15 PostgreSQL Demo Data Command`
- **Task ID:** `S4-PB16-BE-02` | **Parent PB:** `PB16` | **Sprint:** `Sprint 4` | **Workstream:** `Backend` | **Estimate:** `3` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S4-PB14-BE-02; S4-PB15-BE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [NO-HTTP-API / manage.py SEED-01..15; Peer Review: Abolfazl Rahmati] Build production-guarded, relative-timestamped, idempotent Django management command generating synthetic SEED-01..15 records honoring all clean()/DB constraints for testing and demos.
- **Existing Implementation Evidence:** `backend/apps/` (no seed command yet) (`46df0c6` / PR #2 (`46df0c6`); Tests: None)
- **Remaining Work:** Close `DEC-29` (if needed) & S1–S4 flows; implement idempotent `SEED-01..15` command.
- **Acceptance Criteria:** Running command twice on fresh PostgreSQL produces deterministic SEED-01..15 counts cleanly without duplicates, bypassed validation, or real PII; relative auction times remain accurate.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S4-PB16-TEST-01] Execute GATE-PHASE2 Playwright E2E, AC-01..25 & CI Regression Verification`
- **Task ID:** `S4-PB16-TEST-01` | **Parent PB:** `PB16` | **Sprint:** `Sprint 4` | **Workstream:** `Testing` | **Estimate:** `3` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB04-INT-02; S2-PB09-TEST-01; S3-PB10-TEST-01; S3-PB12-TEST-01; S4-PB14-TEST-01; S4-PB15-FE-01; S4-PB16-BE-01; S4-PB16-BE-02`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Sprint 2–4 OPEN DEC-* & Final GO)
- **Scope and Description:** [End-to-End Across OP-* & /admin/; Independent Tester & PR Reviewer: Sana Salimi] Run Playwright browser flows against PostgreSQL SEED-01..15 + scheduler, verify 47 baseline tests + Phase 2 concurrency/frontend suites pass, confirm zero out-of-scope features, and document CON-05.
- **Existing Implementation Evidence:** `frontend/playwright.config.ts`, `frontend/e2e/smoke.spec.ts` (`ae95865` / PR #10 (`da7eee1`); Tests: Shell smoke file exists)
- **Remaining Work:** Await all S1–S4 tasks & `CON-05` tracking; run full `GATE-PHASE2` Playwright E2E.
- **Acceptance Criteria:** All AC-01..25, 47 baseline tests, PostgreSQL concurrency suites, tsc/vitest/vite build, and Playwright E2E pass in CI; zero DRF/SQLite/out-of-scope features exist; CON-05 documented transparently.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

---

---

---

## D. Stage Boundary & Fast-Track Reconciliation (`52` Tasks / `141` Full Scope Pts)

- **Stage 4 (`G7` CI) & Stage 5 (`G8`) Deferral:** خطوط CI فرانت‌اند (`S1-PB01-INFRA-01`: 1 pt) و اعتبارسنجی OpenAPI 3.1 CI (`S1-PB01-INT-01`: 1 pt) و همچنین Stage 5 (`M3`) به Sprintهای بعدی موکول شده‌اند و به‌هیچ‌وجه تکمیل‌شده علامت نمی‌خورند.
- **Stage 6 `MCR-001` Foundation Inside Sprint 1:** `S1-PB01-MODEL-01` (2), `S1-PB01-DB-01` (2), `S1-PB01-ADM-01` (1) و `S1-PB02-BE-01` (2) به‌عنوان ۴ تسک پایه آغازین Sprint 1 پس از Stage 3.8 / `G6` اجرا می‌شوند.

---

## E–I. Governance Summary & Rollout Scope

- **Parent-to-Child Mapping:** Sprint 1 = `PB01` (7), `PB02` (5), `PB03` (2), `PB04` (6) = `20` Sub-issues (`41` Full Scope pts). Sprint 2–4 = `32` Sub-issues آینده (`100` pts) = جمع کل `52` Tasks / `141` pts.
- **Team Mapping:** `rhmti01` (`28` tasks / `80` Full Scope pts) <-> `sanichi` (`24` tasks / `61` Full Scope pts); `IMPLEMENTER != INDEPENDENT TESTER` در `52/52` Task.
- **Current GitHub Registration Policy:**
  1. حفظ هر **`4` Sprint Milestone** روی GitHub (فقط به‌روزرسانی متن Milestone #1).
  2. ثبت فقط **`4` Parent PB Issue + `20` Child Sub-issue** مربوط به Sprint 1.
  3. Sprint 2–4 فعلاً **فقط Milestone** دارند و Issueهای آن‌ها در آغاز هر Sprint ثبت می‌شوند.

## J. Sprint Capacity & Remaining Work Summary

| Sprint | PBs | Tasks | Full Scope Pts (Prov.) | Existing | Stage 4 Deferred | Stage 6 `MCR-001` | Remaining Product Delivery | Execution Status |
|---|---|---|---|---|---|---|---|---|
| Sprint 1 | `PB01`–`PB04` | 20 | **41** | 4 | 2 | 7 | **28** (`rhmti01`: 18, `sanichi`: 10) | Authorized to start after `Stage 3.8 / G6` (Fast-Track) |
| Sprint 2 | `PB05`–`PB09` | 11 | **31** | 0 | 0 | 0 | **31** (`rhmti01`: 18, `sanichi`: 13) | `BLOCKED` (Milestone only; Sprint 2 `DEC-*`) |
| Sprint 3 | `PB10`–`PB13` | 12 | **39** | 0 | 0 | 0 | **39** (`rhmti01`: 23, `sanichi`: 16) | `BLOCKED` (Milestone only; Sprint 3 `DEC-*`) |
| Sprint 4 | `PB14`–`PB16` | 9 | **30** | 0 | 0 | 0 | **30** (`rhmti01`: 15, `sanichi`: 15) | `BLOCKED` (Milestone only; Sprint 4 `DEC-*`) |
| **Total** | **`PB01`–`PB16`** | **52** | **141** | **4** | **2** | **7** | **128** | **0 `TBD`, 0 cycles** |
