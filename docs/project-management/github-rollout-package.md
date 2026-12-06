# Complete Four-Sprint GitHub Rollout Package (`STAGE-3.1` / `STAGE-3.2`)

- **Authority & Exclusion Notice:** Copy-ready preparation package for manual registration by Project Lead (`rhmti01`). Antigravity must **not** create GitHub Issues/Milestones. Product coding (`PB01`–`PB04`) remains `BLOCKED` until Stage 4–6 complete and final **`GO`** authorization is granted.
- **Full Rollout Scope (Mandatory):** **`4` Milestones + `16` Parent PB Issues + `44` native Child Sub-issues = `60` total product Issues**. Sprint 2–4 registration is mandatory (kept inactive / `status:blocked-dec`).
- **GitHub Model:** `Sprint = Milestone` | `PB = Parent Issue` (`.github/ISSUE_TEMPLATE/product-backlog.yml`) | `Task = Native Sub-issue` (`.github/ISSUE_TEMPLATE/feature-task.yml`) | `Dependencies = Native Blocking / Blocked by` | `Implementer = Assignee` | `Tested By = Explicit Issue Field + PR Reviewer`.

---

## A. Four Sprint Milestone Definitions

1. **`Sprint 1: Identity and Account Management`** — Duration: 2 Weeks (no invented calendar dates) | Scope: `PB01`–`PB04` (`12` tasks, `30` provisional pts) | Goal: Product-level `OP-ACC-01`–`OP-ACC-07` APIs, React auth/profile UI, and `GATE-ACC` (building on Stage 6 `MCR-001` infrastructure).
2. **`Sprint 2: Product Catalog and Product Management`** — Duration: 2 Weeks | Scope: `PB05`–`PB09` (`11` tasks, `31` provisional pts) | Goal: Categories, Product CRUD/edit locks, search/filter/detail, `GATE-CAT` *(Blocked on Sprint 2 `DEC-*` + `GO`)*.
3. **`Sprint 3: Direct Transactions and Auction Participation`** — Duration: 2 Weeks | Scope: `PB10`–`PB13` (`12` tasks, `39` provisional pts) | Goal: `C2` Direct Purchase, `C1` Auction Setup, `C3` Concurrent Bidding, Bid History, `DB-G08` PG tests *(Blocked on Sprint 3 `DEC-*` + `GO`)*.
4. **`Sprint 4: Auction Settlement, Order History, and Administration`** — Duration: 2 Weeks | Scope: `PB14`–`PB16` (`9` tasks, `30` provisional pts) | Goal: `C4` Idempotent Finalizer + Scheduler, Order History/Detail, Admin Hardening, `SEED-01..15`, `GATE-PHASE2` *(Blocked on Sprint 4 `DEC-*` + `GO`)*.

---

## B. Sixteen Complete Parent PB Issue Drafts (`PB01`–`PB16`)

### `[PB]: [PB01]` — Sprint 1 (`4` Sub-issues, `13` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:01`, `status:blocked-pre-go`
- **Milestone:** `Sprint 1: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Guest, I want to register an account without public username.
- **Product Objective:** Deliver `PB01` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `FR-01, FR-03, ACC-01, OP-ACC-01, OP-ACC-02, MCR-001`
- **Acceptance Criteria:** `AC-01, AC-02`
- **Current Implementation & Gate Status:** Contracts APPROVED; MCR-001 infra moves to Stage 6; product coding BLOCKED awaiting Stage 4–6 & GO
- **Existing Implementation Evidence:**
  - `S1-PB01-INFRA-01`: `frontend/package.json`, `frontend/vite.config.ts`, `frontend/src/app/{App.tsx,router.tsx}`, `frontend/src/lib/http.ts`, `frontend/src/components/layout/AppShell.tsx` (`ae95865` / PR #10 (`da7eee1`))
  - `S1-PB01-INT-01`: `docs/phase2/04-open-decisions.md`, `docs/contracts/openapi.yaml`, `docs/project-management/api-contract-register.md` (`06fe379`, `d5866e8` / PR #14 (`4a5d399`), PR #15 (`6b72dc2`))
  - `S1-PB01-BE-01`: `backend/apps/accounts/{models.py,migrations/0001_initial.py,migrations/0002_alter_user_email.py}`, `docs/phase2/change-requests/MCR-001-user-identity.md` (`46df0c6` (`P2-02`), `d5866e8` (`MCR-001` doc) / PR #2 (`46df0c6`), PR #15 (`6b72dc2`))
  - `S1-PB01-FE-01`: `frontend/src/lib/http.ts`, `frontend/src/app/router.tsx` (stubs only) (`ae95865` / PR #10 (`da7eee1`))
- **Expected Child Sub-Issues:**
  - `S1-PB01-INFRA-01` (Infrastructure, 5 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `PARTIALLY_IMPLEMENTED` | Exec: `BLOCKED` | Verif: `PARTIALLY_VERIFIED`
  - `S1-PB01-INT-01` (Integration, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `PARTIALLY_IMPLEMENTED` | Exec: `BLOCKED` | Verif: `PARTIALLY_VERIFIED`
  - `S1-PB01-BE-01` (Backend, 2 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `PARTIALLY_IMPLEMENTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S1-PB01-FE-01` (Frontend, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `AC-01, AC-02` verified, zero auto-close on partial PRs.

### `[PB]: [PB02]` — Sprint 1 (`2` Sub-issues, `6` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:01`, `status:blocked-pre-go`
- **Milestone:** `Sprint 1: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Guest, I want to log in using email or 11-digit phone number.
- **Product Objective:** Deliver `PB02` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `FR-02, BR-01, ACC-02, OP-ACC-01, OP-ACC-03`
- **Acceptance Criteria:** `AC-03, AC-04`
- **Current Implementation & Gate Status:** Contracts APPROVED; depends on Stage 6 MCR-001 (`EmailOrPhoneBackend`); product coding BLOCKED awaiting GO
- **Existing Implementation Evidence:**
  - `S1-PB02-BE-01`: `backend/config/settings.py` (`SessionMiddleware`, `AuthenticationMiddleware`, `CsrfViewMiddleware`), `backend/apps/core/models.py` (`46df0c6` / PR #2 (`46df0c6`))
  - `S1-PB02-FE-01`: `frontend/src/lib/http.ts`, `frontend/src/app/router.tsx` (stubs only) (`ae95865` / PR #10 (`da7eee1`))
- **Expected Child Sub-Issues:**
  - `S1-PB02-BE-01` (Backend, 3 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S1-PB02-FE-01` (Frontend, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `AC-03, AC-04` verified, zero auto-close on partial PRs.

### `[PB]: [PB03]` — Sprint 1 (`2` Sub-issues, `2` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:01`, `status:blocked-pre-go`
- **Milestone:** `Sprint 1: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Authenticated User, I want to log out securely via POST + CSRF.
- **Product Objective:** Deliver `PB03` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `PB03, BR-05, ACC-03, OP-ACC-04`
- **Acceptance Criteria:** `POST logout invalidates session`
- **Current Implementation & Gate Status:** Contracts APPROVED; product coding BLOCKED awaiting Stage 4–6 & GO
- **Existing Implementation Evidence:**
  - `S1-PB03-BE-01`: `backend/config/settings.py` (`SessionMiddleware`) (`46df0c6` / PR #2 (`46df0c6`))
  - `S1-PB03-FE-01`: `frontend/src/components/layout/AppShell.tsx` (shell only) (`ae95865` / PR #10 (`da7eee1`))
- **Expected Child Sub-Issues:**
  - `S1-PB03-BE-01` (Backend, 1 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S1-PB03-FE-01` (Frontend, 1 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `POST logout invalidates session` verified, zero auto-close on partial PRs.

### `[PB]: [PB04]` — Sprint 1 (`4` Sub-issues, `9` Provisional Pts)
- **Labels:** `type:parent-pb`, `sprint:01`, `status:blocked-pre-go`
- **Milestone:** `Sprint 1: ...` | **Assignee:** `rhmti01`
- **User Story:** As a Authenticated User, I want to view SafeUser profile, edit names, and change password.
- **Product Objective:** Deliver `PB04` end-to-end with server-authoritative validation, PostgreSQL integrity, and reciprocal verification.
- **Requirements & Contract References:** `FR-03, PB04, BR-05, ACC-04, ACC-05, OP-ACC-05..07`
- **Acceptance Criteria:** `AC-05, GATE-ACC`
- **Current Implementation & Gate Status:** Contracts APPROVED; product coding BLOCKED awaiting Stage 4–6 & GO
- **Existing Implementation Evidence:**
  - `S1-PB04-BE-01`: `backend/apps/accounts/models.py` (`46df0c6` / PR #2 (`46df0c6`))
  - `S1-PB04-FE-01`: `frontend/src/app/router.tsx` (stub only) (`ae95865` / PR #10 (`da7eee1`))
  - `S1-PB04-TEST-01`: `backend/apps/accounts/tests.py` (Phase 1 model tests only) (`46df0c6` / PR #2 (`46df0c6`))
  - `S1-PB04-INT-02`: `frontend/playwright.config.ts`, `frontend/e2e/smoke.spec.ts` (shell smoke only) (`ae95865` / PR #10 (`da7eee1`))
- **Expected Child Sub-Issues:**
  - `S1-PB04-BE-01` (Backend, 2 pts) — DRI: `Sana Salimi` | Tested By: `Abolfazl Rahmati` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S1-PB04-FE-01` (Frontend, 2 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S1-PB04-TEST-01` (Testing, 3 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
  - `S1-PB04-INT-02` (Integration, 2 pts) — DRI: `Abolfazl Rahmati` | Tested By: `Sana Salimi` | Impl: `NOT_STARTED` | Exec: `BLOCKED` | Verif: `UNVERIFIED`
- **Parent DoD:** All linked Child Sub-issues merged to `main` via reciprocal PR review (`rhmti01` <-> `sanichi`), all `AC-05, GATE-ACC` verified, zero auto-close on partial PRs.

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

## C. Forty-Four Complete Child Sub-Issue Drafts

### `[Task]: [S1-PB01-INFRA-01] Initialize React, Vite, TypeScript, Tailwind & shadcn/ui Frontend Foundation`
- **Task ID:** `S1-PB01-INFRA-01` | **Parent PB:** `PB01` | **Sprint:** `Sprint 1` | **Workstream:** `Infrastructure` | **Estimate:** `5` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `None`
- **Status Dimensions:** Implementation: `PARTIALLY_IMPLEMENTED` | Execution: `BLOCKED` | Verification: `PARTIALLY_VERIFIED`
- **DoR Status:** BLOCKED (Awaiting Stage 4–6 & Final GO; Sprint 1 DECs APPROVED)
- **Scope and Description:** [NO-HTTP-API / UI Shell Only; Peer Review: Sana Salimi] Bootstrap frontend/ per ADR-001 (React, Vite, TS, React Router, Tailwind, shadcn/ui, RHF, Native Fetch stub, Vitest/RTL, Playwright) synced with Figma via Figwright MCP, keeping live CSRF/origin wiring separate until DEC-33 closes.
- **Existing Implementation Evidence:** `frontend/package.json`, `frontend/vite.config.ts`, `frontend/src/app/{App.tsx,router.tsx}`, `frontend/src/lib/http.ts`, `frontend/src/components/layout/AppShell.tsx` (`ae95865` / PR #10 (`da7eee1`); Tests: `frontend/src/test/{App.test.tsx,foundation-readiness.test.tsx}` exist (not re-run in Stage 3; CI workflow belongs to Stage 4/G7))
- **Remaining Work:** Stage 4/G7 delivers Frontend CI; post-`GO` wires Vite `/api/v1` proxy (`DEC-33`) & auth/product routes.
- **Acceptance Criteria:** frontend/ builds via vite build and passes tsc --noEmit with zero forbidden libraries (Next.js/Redux/Zustand/TanStack Query); AppShell mobile/desktop Vitest smoke test passes in CI.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S1-PB01-INT-01] Close Layer 2 Global API Decisions & Define Shared Auth/CSRF Contract`
- **Task ID:** `S1-PB01-INT-01` | **Parent PB:** `PB01` | **Sprint:** `Sprint 1` | **Workstream:** `Integration` | **Estimate:** `3` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `None`
- **Status Dimensions:** Implementation: `PARTIALLY_IMPLEMENTED` | Execution: `BLOCKED` | Verification: `PARTIALLY_VERIFIED`
- **DoR Status:** BLOCKED (Awaiting Stage 4–6 & Final GO; Sprint 1 DECs APPROVED)
- **Scope and Description:** [Global + OP-ACC-01..06; DEC-36 APPROVED -> docs/contracts/openapi.yaml; Co-Signoff: Sana Salimi] Obtain Project Lead closure on the 12 Sprint 1 gates (DEC-14, DEC-15, DEC-28, DEC-31, DEC-32, DEC-33, and accounts DEC-01..04, 21, 22 per sprint-01-decision-brief.md); populate canonical OpenAPI 3.1 Auth contract in docs/contracts/openapi.yaml & React mock fixtures.
- **Existing Implementation Evidence:** `docs/phase2/04-open-decisions.md`, `docs/contracts/openapi.yaml`, `docs/project-management/api-contract-register.md` (`06fe379`, `d5866e8` / PR #14 (`4a5d399`), PR #15 (`6b72dc2`); Tests: `PyYAML 6.0.4` parse & `$ref` check (`6` paths, `OP-ACC-01..07`); full OpenAPI 3.1 schema validation pending Stage 4/G7)
- **Remaining Work:** Stage 4/G7 delivers OpenAPI 3.1 CI validation; post-`GO` delivers React mock fixtures for Sprint 1 FE.
- **Acceptance Criteria:** Zero blocking OPEN DEC-* remain for global transport or accounts; OpenAPI 3.1 OP-ACC-* spec defines endpoints, HTTP statuses, CSRF flow, and JSON error codes enabling parallel FE/BE work.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S1-PB01-BE-01] Implement MCR-001 Strategy A User Registration Form, View & Email/Phone Normalization`
- **Task ID:** `S1-PB01-BE-01` | **Parent PB:** `PB01` | **Sprint:** `Sprint 1` | **Workstream:** `Backend` | **Estimate:** `2` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB01-INT-01`
- **Status Dimensions:** Implementation: `PARTIALLY_IMPLEMENTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Awaiting Stage 4–6 & Final GO; Sprint 1 DECs APPROVED)
- **Scope and Description:** [OP-ACC-02; Independent Tester & PR Reviewer: Abolfazl Rahmati] Implement MCR-001 Strategy A (forward-only 0003, USERNAME_FIELD=email, CustomUserManager auto-generating internal username, first_name/last_name mandatory) and OP-ACC-02 CSRF POST JsonResponse View enforcing email normalization (DEC-21), required 11-digit ASCII phone_number (DEC-22), and 4 Django password validators (DEC-PWD-01) without email verification (CON-02 Phase 4).
- **Existing Implementation Evidence:** `backend/apps/accounts/{models.py,migrations/0001_initial.py,migrations/0002_alter_user_email.py}`, `docs/phase2/change-requests/MCR-001-user-identity.md` (`46df0c6` (`P2-02`), `d5866e8` (`MCR-001` doc) / PR #2 (`46df0c6`), PR #15 (`6b72dc2`); Tests: `backend/apps/accounts/tests.py` exists (`5` Phase 1 `User` model tests; `views.py` is 3-line boilerplate; test existence != runtime proof))
- **Remaining Work:** Stage 6 (`G9–G10`) implements `MCR-001` (`User`, `CustomUserManager`, `EmailOrPhoneBackend`, Admin, `0003`); post-`GO` `S1-PB01-BE-01` implements `OP-ACC-02` registration Form/View/URLs & API tests.
- **Acceptance Criteria:** Valid POST creates 1 hashed User matching OP-ACC-02 contract without exposing internal username; duplicate normalized email or phone returns FIELD_INVALID/CONCURRENT_CONFLICT with zero extra rows; invalid/non-ASCII phone or blank names rejected.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S1-PB01-FE-01] Build User Registration Page (ACC-P01) with React Hook Form & Field Error Mapping`
- **Task ID:** `S1-PB01-FE-01` | **Parent PB:** `PB01` | **Sprint:** `Sprint 1` | **Workstream:** `Frontend` | **Estimate:** `3` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB01-INFRA-01; S1-PB01-INT-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Awaiting Stage 4–6 & Final GO; Sprint 1 DECs APPROVED)
- **Scope and Description:** [OP-ACC-01, OP-ACC-02; Independent Tester & PR Reviewer: Sana Salimi] Implement guest-guarded /register (ACC-P01) React route using RHF (first_name, last_name, email, phone_number, password, password_confirmation; no username), Native Fetch + CSRF, field error mapping, loading lock, responsive layout, and RTL tests.
- **Existing Implementation Evidence:** `frontend/src/lib/http.ts`, `frontend/src/app/router.tsx` (stubs only) (`ae95865` / PR #10 (`da7eee1`); Tests: None for `/register`)
- **Remaining Work:** Post-`GO` -> implement `/register` (`ACC-P01`) RHF (`first_name, last_name, email, phone_number, password, password_confirmation`), CSRF POST, RTL tests.
- **Acceptance Criteria:** Valid form submits OP-ACC-02 POST with CSRF and navigates to /login per DEC-02; server field errors map to exact inputs; submit disables while loading and authenticated users redirect away; RTL tests pass.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S1-PB02-BE-01] Implement Session Login API (EmailOrPhoneBackend), CSRF Bootstrap/Rotation & JSON Auth Error Handler`
- **Task ID:** `S1-PB02-BE-01` | **Parent PB:** `PB02` | **Sprint:** `Sprint 1` | **Workstream:** `Backend` | **Estimate:** `3` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB01-INT-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Awaiting Stage 4–6 & Final GO; Sprint 1 DECs APPROVED)
- **Scope and Description:** [OP-ACC-01, OP-ACC-03; Independent Tester & PR Reviewer: Abolfazl Rahmati] Build GET /api/v1/auth/csrf/ bootstrap and POST /api/v1/auth/login/ View with EmailOrPhoneBackend (identifier: email or 11-digit phone, DEC-01), post-login CSRF rotation (DEC-33), neutral AUTH_INVALID JSON errors, and reusable apps/core JSON API auth/CSRF error handling.
- **Existing Implementation Evidence:** `backend/config/settings.py` (`SessionMiddleware`, `AuthenticationMiddleware`, `CsrfViewMiddleware`), `backend/apps/core/models.py` (`46df0c6` / PR #2 (`46df0c6`); Tests: None for JSON auth/CSRF endpoints)
- **Remaining Work:** Depends on Stage 6 `MCR-001` (`EmailOrPhoneBackend`); post-`GO` -> implement `OP-ACC-01` CSRF bootstrap, `OP-ACC-03` login (`rotate_token`), `apps/core` JSON `401`/`403` handlers.
- **Acceptance Criteria:** Valid identifier+password sets Django session cookie and rotates CSRF token; inactive/bad logins return neutral AUTH_INVALID; unauthenticated or invalid-CSRF API calls return JSON (never HTML 302/403) while /admin/ remains untouched.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S1-PB02-FE-01] Build User Login Page (ACC-P02), AuthContext & Protected/Guest Route Guards`
- **Task ID:** `S1-PB02-FE-01` | **Parent PB:** `PB02` | **Sprint:** `Sprint 1` | **Workstream:** `Frontend` | **Estimate:** `3` pts (Provisional) | **Priority:** `Critical`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB01-INFRA-01; S1-PB01-INT-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Awaiting Stage 4–6 & Final GO; Sprint 1 DECs APPROVED)
- **Scope and Description:** [OP-ACC-01, OP-ACC-03; Independent Tester & PR Reviewer: Sana Salimi] Implement lightweight React AuthProvider, Native Fetch CSRF helper, ProtectedRoute/GuestOnlyRoute guards, and /login (ACC-P02) Login RHF page (identifier + password) without forbidden state libraries.
- **Existing Implementation Evidence:** `frontend/src/lib/http.ts`, `frontend/src/app/router.tsx` (stubs only) (`ae95865` / PR #10 (`da7eee1`); Tests: None for `/login` or `AuthProvider`)
- **Remaining Work:** Post-`GO` -> implement `/login` (`ACC-P02`), `AuthProvider`, `ProtectedRoute`/`GuestOnlyRoute`, Fetch CSRF helper, RTL tests.
- **Acceptance Criteria:** Login populates AuthProvider and updates rotated CSRF token; invalid login displays neutral banner; protected routes redirect to /login on AUTH_REQUIRED without replaying blocked mutations; RTL tests pass.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S1-PB03-BE-01] Implement CSRF-Protected POST User Logout Endpoint & Session Teardown`
- **Task ID:** `S1-PB03-BE-01` | **Parent PB:** `PB03` | **Sprint:** `Sprint 1` | **Workstream:** `Backend` | **Estimate:** `1` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB02-BE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Awaiting Stage 4–6 & Final GO; Sprint 1 DECs APPROVED)
- **Scope and Description:** [OP-ACC-04; Independent Tester & PR Reviewer: Abolfazl Rahmati] Build POST-only CSRF-protected /api/v1/auth/logout/ View calling django.contrib.auth.logout and returning JsonResponse confirmation.
- **Existing Implementation Evidence:** `backend/config/settings.py` (`SessionMiddleware`) (`46df0c6` / PR #2 (`46df0c6`); Tests: None for logout endpoint)
- **Remaining Work:** Post-`GO` -> implement `OP-ACC-04` `POST /api/v1/auth/logout/` (`GET` rejected) + Django tests.
- **Acceptance Criteria:** POST with valid CSRF terminates server session so subsequent OP-ACC-05 returns AUTH_REQUIRED; GET requests and missing-CSRF POSTs are rejected.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S1-PB03-FE-01] Implement Header Logout Action (ACC-P05) & Client Session State Reset`
- **Task ID:** `S1-PB03-FE-01` | **Parent PB:** `PB03` | **Sprint:** `Sprint 1` | **Workstream:** `Frontend` | **Estimate:** `1` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB02-FE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Awaiting Stage 4–6 & Final GO; Sprint 1 DECs APPROVED)
- **Scope and Description:** [OP-ACC-04; Independent Tester & PR Reviewer: Sana Salimi] Wire authenticated Logout button in AppShell header sending Fetch POST + CSRF, resetting AuthProvider state, and navigating cleanly via React Router.
- **Existing Implementation Evidence:** `frontend/src/components/layout/AppShell.tsx` (shell only) (`ae95865` / PR #10 (`da7eee1`); Tests: None for Logout action)
- **Remaining Work:** Post-`GO` -> wire Header Logout button (`ACC-P05`), CSRF `POST`, `AuthProvider` reset, RTL tests.
- **Acceptance Criteria:** Logout triggers OP-ACC-04 POST with CSRF header and clears client session state cleanly; subsequent protected route navigation redirects user as Guest; RTL tests pass.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S1-PB04-BE-01] Implement Profile View/Edit & Password Change Django Forms & JSON Endpoints`
- **Task ID:** `S1-PB04-BE-01` | **Parent PB:** `PB04` | **Sprint:** `Sprint 1` | **Workstream:** `Backend` | **Estimate:** `2` pts (Provisional) | **Priority:** `Medium`
- **Single DRI / Implementer (Assignee):** `Sana Salimi` | **Independent Tester (PR Reviewer):** `Abolfazl Rahmati`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB02-BE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Awaiting Stage 4–6 & Final GO; Sprint 1 DECs APPROVED)
- **Scope and Description:** [OP-ACC-05, OP-ACC-06, OP-ACC-07; Independent Tester & PR Reviewer: Abolfazl Rahmati] Build authenticated GET/PATCH /api/v1/auth/me/ (DEC-03: first_name & last_name mandatory/editable only; email/phone_number read-only; no username) and POST /api/v1/auth/password/change/ (DEC-04).
- **Existing Implementation Evidence:** `backend/apps/accounts/models.py` (`46df0c6` / PR #2 (`46df0c6`); Tests: None for profile/password-change endpoints)
- **Remaining Work:** Post-`GO` -> implement `OP-ACC-05` (`GET /me/`), `OP-ACC-06` (`PATCH /me/`), `OP-ACC-07` (`POST /password/change/`) + Django tests.
- **Acceptance Criteria:** Authenticated GET returns SafeUser without internal username or password hash; PATCH updates non-empty first_name/last_name and rejects/ignores email/phone/is_staff/is_superuser changes (AC-05); password change updates session hash; guests receive AUTH_REQUIRED.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Abolfazl Rahmati`), and `Closes #<issue>`.

### `[Task]: [S1-PB04-FE-01] Build Account Profile View (ACC-P03), Edit Form (ACC-P04) & Password Change UI`
- **Task ID:** `S1-PB04-FE-01` | **Parent PB:** `PB04` | **Sprint:** `Sprint 1` | **Workstream:** `Frontend` | **Estimate:** `2` pts (Provisional) | **Priority:** `Medium`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB02-FE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Awaiting Stage 4–6 & Final GO; Sprint 1 DECs APPROVED)
- **Scope and Description:** [OP-ACC-05, OP-ACC-06, OP-ACC-07; Independent Tester & PR Reviewer: Sana Salimi] Implement protected /profile (ACC-P03/ACC-P04) RHF UI pre-filled from API exposing mandatory first_name/last_name edits (email/phone_number read-only, no username) and authenticated password change (DEC-04), plus loading/success/error states and RTL tests.
- **Existing Implementation Evidence:** `frontend/src/app/router.tsx` (stub only) (`ae95865` / PR #10 (`da7eee1`); Tests: None for `/profile`)
- **Remaining Work:** Post-`GO` -> implement `/profile` (`ACC-P03`/`ACC-P04`) + password change UI (`DEC-03`, `DEC-04`), RTL tests.
- **Acceptance Criteria:** Unauthenticated visitors redirect to /login; whitelisted fields load and update cleanly without username or security-flag controls; password change and field errors render clearly; RTL tests pass.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S1-PB04-TEST-01] Implement Backend Accounts Auth, CSRF JSON Error & AC-01..05 Test Suite`
- **Task ID:** `S1-PB04-TEST-01` | **Parent PB:** `PB04` | **Sprint:** `Sprint 1` | **Workstream:** `Testing` | **Estimate:** `3` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB01-BE-01; S1-PB02-BE-01; S1-PB03-BE-01; S1-PB04-BE-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Awaiting Stage 4–6 & Final GO; Sprint 1 DECs APPROVED)
- **Scope and Description:** [OP-ACC-01..07; Independent Tester for Sana BE; PR Reviewer: Sana Salimi] Implement cross-endpoint PostgreSQL API & security test suite covering MCR-001 registration, duplicate rejections, EmailOrPhoneBackend login/CSRF rotation, logout invalidation, profile whitelist, password change, and JSON error contracts.
- **Existing Implementation Evidence:** `backend/apps/accounts/tests.py` (Phase 1 model tests only) (`46df0c6` / PR #2 (`46df0c6`); Tests: None for API/CSRF integration)
- **Remaining Work:** Post-`GO` & `S1-PB01..04-BE-01` -> implement PostgreSQL `enforce_csrf_checks=True` API suite (`AC-01`–`AC-05`, `OP-ACC-01..07`).
- **Acceptance Criteria:** 100% of AC-01..05, PB03 logout, OP-ACC-07, and enforce_csrf_checks=True boundary tests pass on PostgreSQL 17 with zero HTML 302/403 API leaks while preserving baseline accounts tests.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

### `[Task]: [S1-PB04-INT-02] Execute Live React-Django Session/CSRF Integration & GATE-ACC Playwright Smoke`
- **Task ID:** `S1-PB04-INT-02` | **Parent PB:** `PB04` | **Sprint:** `Sprint 1` | **Workstream:** `Integration` | **Estimate:** `2` pts (Provisional) | **Priority:** `High`
- **Single DRI / Implementer (Assignee):** `Abolfazl Rahmati` | **Independent Tester (PR Reviewer):** `Sana Salimi`
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB01-FE-01; S1-PB02-FE-01; S1-PB03-FE-01; S1-PB04-FE-01; S1-PB04-TEST-01`
- **Status Dimensions:** Implementation: `NOT_STARTED` | Execution: `BLOCKED` | Verification: `UNVERIFIED`
- **DoR Status:** BLOCKED (Awaiting Stage 4–6 & Final GO; Sprint 1 DECs APPROVED)
- **Scope and Description:** [OP-ACC-01..07; Independent Tester & PR Reviewer: Sana Salimi] Integrate frontend Fetch client with live Django session/CSRF endpoints per DEC-33 and execute end-to-end Playwright browser Auth smoke suite on PostgreSQL 17.
- **Existing Implementation Evidence:** `frontend/playwright.config.ts`, `frontend/e2e/smoke.spec.ts` (shell smoke only) (`ae95865` / PR #10 (`da7eee1`); Tests: None for live React-Django auth)
- **Remaining Work:** Post-`GO`, FE & `TEST-01` (with `OP-ACC-01` CSRF bootstrap live) -> wire Vite proxy (`DEC-33`) and run live Playwright `GATE-ACC` auth smoke on PostgreSQL 17.
- **Acceptance Criteria:** Real browser session persists across reload and invalidates upon POST logout; live duplicate-email/phone and bad-credential JSON errors map cleanly into RHF UI; GATE-ACC Playwright smoke passes.
- **Test Method & Required Evidence:** PostgreSQL 17 checks (`django-verify` / `model-change-check`) and/or `frontend-verify` (`typecheck`, `lint`, `vitest`, `build`, Playwright) matching workstream; observed outputs posted in PR.
- **DoR / DoD:** DoR requires `DEC-*` `APPROVED` + Stage 4–6 prerequisites + upstream tasks merged + final `GO`; DoD requires `ADR-001` compliance, CI green, reciprocal PR approval (`Sana Salimi`), and `Closes #<issue>`.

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
- **Dependencies (Native Blocking/Blocked-by):** `S1-PB02-BE-01; S2-PB05-BE-01; S2-PB06-INT-01`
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

## D. Stage Boundary & Overlap Reconciliation (Zero New Tasks, `44` Tasks / `130` Pts Preserved)

- **No Duplicate Sprint 1 CI Task (Rejected):** Frontend CI (`frontend-ci.yml`), automated OpenAPI 3.1 schema validation, and Agent Kit CI belong exclusively to **Stage 4 (`G7`)**. Stage 4 CI deliverables are reused as verification evidence for `S1-PB01-INFRA-01` and `S1-PB01-INT-01` without adding new Sprint tasks.
- **Stage 6 `MCR-001` vs. `S1-PB01-BE-01` Boundary:**
  - **Stage 6 (`G9–G10`, before `GO`):** Implements controlled `MCR-001` identity infrastructure (`accounts.User`, `CustomUserManager`, `EmailOrPhoneBackend`, `CustomUserAdmin` adaptation, existing-data remediation & migration preflight, forward-only migration `0003`, PostgreSQL constraint & regression verification).
  - **Sprint 1 `S1-PB01-BE-01` (post-`GO`):** Implements product-level `OP-ACC-02` registration Form/View/URLs and API tests on top of Stage 6's verified `MCR-001` foundation (zero duplicate `MCR-001` implementation).

---

## E–I. Governance Summary Mappings & Targeted Dependency Verification

- **E. Parent-to-Child Mapping:** `PB01` (4), `PB02` (2), `PB03` (2), `PB04` (4), `PB05` (1), `PB06` (3), `PB07` (2), `PB08` (2), `PB09` (3), `PB10` (4), `PB11` (3), `PB12` (3), `PB13` (2), `PB14` (4), `PB15` (2), `PB16` (3) = `44` tasks (`16` Parent PBs + `44` Sub-issues = `60` Issues).
- **F. Targeted Dependency Verification (Beyond DAG Acyclicity):**
  - Verified `0` DAG cycles and `0` invalid Task ID references via [validate_pm_dag.py](validate_pm_dag.py).
  - **Execution Prerequisite Checks:**
    1. *Stage 6 `MCR-001` -> Sprint 1 Auth:* `S1-PB01-BE-01` and `S1-PB02-BE-01` (`EmailOrPhoneBackend`) require Stage 6 `MCR-001` completion & `GO`.
    2. *CSRF Bootstrap (`S1-PB02-BE-01` `OP-ACC-01`) -> Live Registration/Login Integration:* `S1-PB01-FE-01` and `S1-PB02-FE-01` build UI against `openapi.yaml` mocks (`S1-PB01-INT-01`); live browser integration (`S1-PB04-INT-02`) transitively requires `S1-PB02-BE-01` (`OP-ACC-01` + `OP-ACC-03`) via `S1-PB04-TEST-01`.
    3. *Backend & Frontend Completion -> Live E2E (`S1-PB04-INT-02`):* `S1-PB04-INT-02` depends directly on `S1-PB01..04-FE-01` and `S1-PB04-TEST-01` (which depends on `S1-PB01..04-BE-01`), enforcing full BE+FE completion prior to live E2E.
- **G. Historical Evidence Mapping:** See [historical-evidence-registry.md](historical-evidence-registry.md).
- **H. Team Mapping:** `rhmti01` (`26` tasks / `78` pts) <-> `sanichi` (`18` tasks / `52` pts); `IMPLEMENTER != INDEPENDENT TESTER` on `44/44` tasks.
- **I. Recommended Labels:** `type:parent-pb`, `type:child-task`, `ws:backend`, `ws:frontend`, `ws:integration`, `ws:testing`, `ws:infrastructure`, `sprint:01..04`, `status:blocked-dec`, `status:blocked-pre-go`, `priority:critical|high|medium`.

---

## J. Manual Registration Sequence (`rhmti01` Only — Full 60-Issue Rollout)

1. Merge Stage 3 governance PR (`docs/p2-10-backlog-and-github-rollout`) after `sanichi` review.
2. Create all **`4` Sprint Milestones** on GitHub.
3. Create all **`16` Parent PB Issues** (`PB01`–`PB16`) using `product-backlog.yml` under their respective Milestones.
4. Create all **`44` Child Sub-issues** using `feature-task.yml`, linking each as a Native GitHub Sub-issue of its Parent PB and linking Native **Blocking / Blocked by** dependencies (keeping Sprint 1 `status:blocked-pre-go` and Sprint 2–4 `status:blocked-dec`).

## K. Sprint Capacity & Remaining Work Summary

| Sprint | PBs | Tasks | Prov. Pts | `rhmti01` Pts | `sanichi` Pts | Execution Status |
|---|---|---|---|---|---|---|
| Sprint 1 | `PB01`–`PB04` | 12 | 30 | 22 | 8 | `BLOCKED` (awaiting Stage 4–6 & final `GO`) |
| Sprint 2 | `PB05`–`PB09` | 11 | 31 | 18 | 13 | `BLOCKED` (Sprint 2 `OPEN` `DEC-*` & `GO`) |
| Sprint 3 | `PB10`–`PB13` | 12 | 39 | 23 | 16 | `BLOCKED` (Sprint 3 `OPEN` `DEC-*` & `GO`) |
| Sprint 4 | `PB14`–`PB16` | 9 | 30 | 15 | 15 | `BLOCKED` (Sprint 4 `OPEN` `DEC-*` & `GO`) |
| **Total** | **`PB01`–`PB16`** | **44** | **130** | **78** | **52** | **0 `TBD`, 0 cycles, 60 Issues** |
