# Sprint 1 — Identity and Account Management

**Duration:** 2 Weeks (Weeks 1–2 of 8)
**Sprint Goal:** Identity and Account Management — establish the `frontend/` React monorepo foundation, resolve global Layer 2 API/Session/CSRF contracts, and deliver user registration, login, logout, and permitted account management (`PB01`–`PB04`).
**Approved PB Scope (Immutable):** `PB01`, `PB02`, `PB03`, `PB04`
**Total Workload:** 12 Tasks | **30 Provisional Story Points** *(`Abolfazl Rahmati` [`rhmti01`]: 22 pts incl. `S1-PB04-TEST-01` Independent Testing of Sana's Backend; `Sana Salimi` [`sanichi`]: 8 pts Backend)*
**Pre-Sprint Contract Readiness:** **`READY / CONTRACT LOCKED`** — Stage 1 Decision Lock (`4a5d399`) approved all Sprint 1 `DEC-*` gates (`DEC-01..04, 14, 15, 21, 22, 28, 31..33, 36, 37, DEC-PWD-01, MCR-001`), closed `OQ-TEAM-01A/B/C` (`rhmti01` <-> `sanichi` reciprocal cross-testing), and [docs/contracts/openapi.yaml](../../contracts/openapi.yaml) locks `OP-ACC-01`–`OP-ACC-07`. `frontend/` foundation (`P2-04`) is already merged on `main`.

---

## 1. Included Product Backlog Items

| PB ID | Title & Approved Scope | IEEE 830 / Spec Links | Contract Ops (`api-contract-register.md`) | Baseline Implementation State |
|---|---|---|---|---|
| **PB01** | **User Registration (`MCR-001` Strategy A)** — Create account with mandatory `first_name`, `last_name`, unique normalized `email`, mandatory 11-digit ASCII `phone_number`, `password`, and `password_confirmation` (no public `username`). | `FR-01`, `FR-03`, `ACC-01`, `ACC-P01`, `AC-01`, `AC-02`, `MCR-001` | `OP-ACC-01`, `OP-ACC-02` | `accounts.User` Phase 1 baseline + migrations exist; `MCR-001` forward-only `0003`, Forms, Views, and React `/register` pending Sprint 1 tasks. |
| **PB02** | **User Login** — Authenticate users through the login interface. | `FR-02`, `BR-01`, `ACC-02`, `ACC-P02`, `AC-03`, `AC-04` | `OP-ACC-01`, `OP-ACC-03` | Django `AuthenticationMiddleware` / `SessionMiddleware` / `CsrfViewMiddleware` enabled; no JSON login View or React login UI. |
| **PB03** | **User Logout** — Securely terminate the active user session. | `PB03` *(no dedicated FR)*, `ACC-03`, `ACC-P05` | `OP-ACC-04` | Built-in `django.contrib.auth.logout` available; no CSRF `POST` View or React action. |
| **PB04** | **Account Management** — View `SafeUser` profile, edit mandatory `first_name`/`last_name` (`email`/`phone_number` read-only `DEC-03`), and change password (`DEC-04`). | `FR-03`, `PB04` (G09-T03 p.17), `BR-05`, `ACC-04`, `ACC-05`, `ACC-P03/04`, `AC-05` | `OP-ACC-05`, `OP-ACC-06`, `OP-ACC-07` | Model fields exist; JSON read/edit/password-change Views & React `/profile` pending Sprint 1 tasks. |

---

## 2. Task Summary by Single-DRI Owner & Workstream

### Abolfazl Rahmati (`rhmti01`) *(Project Lead, Frontend, Contract/E2E & Backend Independent Tester — 22 Provisional Pts)*
- **Infrastructure (1 task, 5 pts — PR Reviewer: `sanichi`):** `S1-PB01-INFRA-01` *(foundation merged in `P2-04`)*
- **Integration (2 tasks, 5 pts — PR Reviewer / Independent Tester: `sanichi`):** `S1-PB01-INT-01`, `S1-PB04-INT-02`
- **Frontend (4 tasks, 9 pts — PR Reviewer / Independent Tester: `sanichi`):** `S1-PB01-FE-01`, `S1-PB02-FE-01`, `S1-PB03-FE-01`, `S1-PB04-FE-01`
- **Testing — Independent Backend Verification (1 task, 3 pts — PR Reviewer: `sanichi`):** `S1-PB04-TEST-01`

### Sana Salimi (`sanichi`) *(Confirmed Backend DRI — 8 Provisional Pts; Independent Tester & PR Reviewer: `rhmti01`)*
- **Backend (4 tasks, 8 pts):** `S1-PB01-BE-01`, `S1-PB02-BE-01`, `S1-PB03-BE-01`, `S1-PB04-BE-01`

*(Once imported to GitHub Projects, GitHub Issues becomes the sole operational status source of truth.)*

---

## 3. Detailed Task Specifications

### Group A — Abolfazl Rahmati *(Infrastructure & Contract/Integration DRI)*

#### `S1-PB01-INFRA-01` — Initialize React, Vite, TypeScript, Tailwind & shadcn/ui Frontend Foundation
- **Unique Task ID:** `S1-PB01-INFRA-01`
- **Task Title:** Initialize React, Vite, TypeScript, Tailwind & shadcn/ui Frontend Foundation
- **Parent Product Backlog ID:** `PB01`
- **Assigned Sprint:** Sprint 1
- **Workstream:** Infrastructure
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** `NO-HTTP-API` *(UI shell & `ROOT-P01` only; isolated from `DEC-33` API/CSRF wiring per `M4A`)*
- **Status:** `Ready`
- **Estimate:** `5` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `None`
- **Technical Description:** Bootstrap the missing `frontend/` workspace per `ADR-001` (React, Vite, TypeScript, React Router, Tailwind CSS, shadcn/ui, React Hook Form, Native Fetch stub, Vitest + RTL, Playwright) synced with Figma tokens via Figwright MCP, keeping live API/CSRF origin topology unwired until `S1-PB01-INT-01` closes `DEC-33`.
- **Exact Scope of Work:**
  - Create `frontend/` with strict dependency compliance (zero `Next.js`, `Redux`, `Zustand`, or `TanStack Query`).
  - Configure Tailwind CSS tokens + shadcn/ui base primitives matching Figma via Figwright MCP (`AppShell / NavigationHeader`, `ROOT-P01` shell noting `DEC-15`, `Alert / FormFieldError`, `EmptyState`, responsive breakpoints per `NFR-12`).
  - Set up React Router layout routes and Native Fetch wrapper stub; add Frontend CI checks (`tsc --noEmit`, `vitest run`, `vite build`).
  - **Exclusions:** Zero live endpoint URLs, CSRF/CORS/Vite proxy assumptions (`DEC-33`), business logic, or backend changes.
- **Expected Deliverable:** Working `frontend/` workspace, shared UI shell components, Vitest/Playwright harness, and green frontend CI workflow.
- **Test Plan & Acceptance Criteria:**
  1. `frontend/` builds cleanly via `npm run build` (`vite build`) and passes `tsc --noEmit` with zero errors.
  2. `package.json` contains zero forbidden libraries (`next`, `redux`, `@reduxjs/toolkit`, `zustand`, `@tanstack/react-query`).
  3. Vitest + RTL smoke test renders `AppShell` across mobile/desktop layouts and passes in CI.
- **Definition of Ready Gate:** `ADR-001` approved; `S1-PB01-INFRA-01` satisfies DoR as isolated `M4A`-style UI foundation task (`no DEC-33 dependency`).
- **Definition of Done:** PR passes Frontend CI checks + `PostgreSQL Backend Checks`, zero modifications inside `backend/` or `.agents/`, human review approved & merged to `main`.

#### `S1-PB01-INT-01` — Close Layer 2 Global API Decisions & Define Shared Auth/CSRF Contract
- **Unique Task ID:** `S1-PB01-INT-01`
- **Task Title:** Close Layer 2 Global API Decisions & Define Shared Auth/CSRF Contract
- **Parent Product Backlog ID:** `PB01`
- **Assigned Sprint:** Sprint 1
- **Workstream:** Integration
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi` *(Mandatory Co-Signoff per `contract-change.yml`)*
- **Contract / Operation Refs:** Global Layer 2 + `OP-ACC-01`–`OP-ACC-06` (`DEC-36` **`APPROVED`** -> [docs/contracts/openapi.yaml](../../contracts/openapi.yaml))
- **Status:** `Ready`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `None`
- **Technical Description:** Facilitate Project Lead closure on the 12 Sprint 1 `OPEN` `DEC-*` gates in `docs/phase2/04-open-decisions.md` (using [sprint-01-decision-brief.md](../sprint-01-decision-brief.md); `DEC-36` is already approved), and populate canonical OpenAPI 3.1 Auth paths/schemas inside `docs/contracts/openapi.yaml` + React mock fixtures enabling Frontend and Backend parallel execution.
- **Exact Scope of Work:**
  - Close global gates `DEC-14`, `DEC-15`, `DEC-28`, `DEC-31`, `DEC-32`, `DEC-33` and `accounts` gates `DEC-01`, `DEC-02`, `DEC-03`, `DEC-04`, `DEC-21`, `DEC-22`.
  - Populate canonical `OP-ACC-01`–`OP-ACC-06` OpenAPI 3.1 paths in `docs/contracts/openapi.yaml`, HTTP methods, CSRF bootstrap/rotation rules, JSON success/error envelopes (`errors.get_json_data()`), HTTP statuses, conceptual error codes, and mock fixtures.
  - **Exclusions:** Zero implementation inside `backend/apps/` or `frontend/src/`, zero email verification (`CON-02`).
- **Expected Deliverable:** Approved `04-open-decisions.md` updates + populated `docs/contracts/openapi.yaml` (`OP-ACC-*`) & Frontend JSON mocks.
- **Test Plan & Acceptance Criteria:**
  1. Zero blocking `OPEN` `DEC-*` items remain for global transport or `accounts`.
  2. Contract validates cleanly against OpenAPI 3.1 schema and covers `AUTH_REQUIRED`, `AUTH_INVALID`, `PERMISSION_DENIED`, `FIELD_INVALID`, and `DUPLICATE_VALUE` without DRF.
  3. Frontend developer can mock every `PB01`–`PB04` screen strictly against the approved spec.
- **Definition of Ready Gate:** `Ready` to start immediately as Sprint 1 Decision/Contract Unlock Gate (`DEC-36` & Sana Salimi Backend DRI already confirmed).
- **Definition of Done:** Dual peer review approved (`Abolfazl Rahmati` + `Sana Salimi`), `contract-change.yml` checklist clean, merged to `main`.

#### `S1-PB04-INT-02` — Execute Live React-Django Session/CSRF Integration & GATE-ACC Playwright Smoke
- **Unique Task ID:** `S1-PB04-INT-02`
- **Task Title:** Execute Live React-Django Session/CSRF Integration & GATE-ACC Playwright Smoke
- **Parent Product Backlog ID:** `PB04`
- **Assigned Sprint:** Sprint 1
- **Workstream:** Integration
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi` (`sanichi`) *(Independent Tester & PR Reviewer; Backend fixtures, PostgreSQL test logs & Co-Verification)*
- **Contract / Operation Refs:** `OP-ACC-01`–`OP-ACC-06` live verification
- **Status:** `Ready`
- **Estimate:** `2` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S1-PB01-FE-01`, `S1-PB02-FE-01`, `S1-PB03-FE-01`, `S1-PB04-FE-01`, `S1-PB04-TEST-01`
- **Technical Description:** Connect React `frontend/` to live Django `backend/` over approved origin/CSRF topology (`DEC-33`), replace Sprint 1 auth mocks, and execute Playwright E2E browser smoke tests satisfying `GATE-ACC`.
- **Exact Scope of Work:**
  - Verify live session cookie persistence, CSRF bootstrap (`OP-ACC-01`), post-login CSRF rotation (`OP-ACC-03`), and profile save against PostgreSQL 17.
  - Execute Playwright E2E flow: Register (`ACC-P01`) → Login (`ACC-P02`) → Profile View/Edit (`ACC-P03/P04`) → Reload session persistence check → Logout (`ACC-P05`) → Protected route bounce check.
  - **Exclusions:** No catalog/order/auction integration; no email verification (`CON-02`).
- **Expected Deliverable:** Live integrated Auth SPA + passing Playwright `GATE-ACC` E2E test suite.
- **Test Plan & Acceptance Criteria:**
  1. Real browser session persists across reload and invalidates cleanly on `POST` logout (`OP-ACC-04`).
  2. Live duplicate-email and wrong-password JSON responses map cleanly into RHF fields/banners without HTML 302/403 leaks.
- **Definition of Ready Gate:** Fails DoR until `S1-PB01..04-FE-01` and `S1-PB04-TEST-01` merge and `OQ-TEAM-01C` (Testing owner) closes.
- **Definition of Done:** Dual peer review approved, `GATE-ACC` E2E evidence + CI green, merged to `main`.

---

### Group B — Abolfazl Rahmati *(Frontend Implementation Tasks)*

#### `S1-PB01-FE-01` — Build User Registration Page (ACC-P01) with React Hook Form & Field Error Mapping
- **Unique Task ID:** `S1-PB01-FE-01`
- **Task Title:** Build User Registration Page (ACC-P01) with React Hook Form & Field Error Mapping
- **Parent Product Backlog ID:** `PB01`
- **Assigned Sprint:** Sprint 1
- **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi`
- **Contract / Operation Refs:** `OP-ACC-01`, `OP-ACC-02` (`ACC-P01`)
- **Status:** `Ready`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S1-PB01-INFRA-01`, `S1-PB01-INT-01`
- **Technical Description:** Implement guest registration UI (`ACC-P01`) with React Hook Form, Native Fetch API, shadcn/ui, and Figma tokens wired to `OP-ACC-02` (mocked until live integration).
- **Exact Scope of Work:**
  - **Pages/Components:** Guest-guarded `/register` (`ACC-P01`) route + `RegisterForm` (`first_name`, `last_name`, `email`, `phone_number`, `password`, `password_confirmation` — all mandatory, `phone_number` `^[0-9]{11}$`, zero public `username`; matching `OP-ACC-02` in `docs/contracts/openapi.yaml`).
  - **States & API:** Submit lock during Fetch `POST` + CSRF (`OP-ACC-02`), map `DUPLICATE_VALUE`/`FIELD_INVALID` errors onto exact inputs, navigate per `DEC-02`; mobile/desktop responsive UI.
  - **Exclusions:** Zero email/SMS verification UI (`CON-02`), zero Redux/Zustand/TanStack Query.
- **Expected Deliverable:** `ACC-P01` React page, `OP-ACC-02` Fetch adapter, and Vitest + RTL tests.
- **Test Plan & Acceptance Criteria:**
  1. Valid submission triggers `OP-ACC-02` with CSRF header and transitions per `DEC-02`.
  2. Server field errors render under exact inputs; authenticated visitors redirect away; double-submit blocked while pending.
  3. Vitest + RTL component tests pass (`loading`, `success`, `field_errors`, `guest guard`).
- **Definition of Ready Gate:** Blocked until `S1-PB01-INT-01` merges (`DEC-02,14,21,22,28,31,32,33` closed; `DEC-36` `APPROVED`).
- **Definition of Done:** `tsc --noEmit`, `vitest`, `vite build` pass; matches Figma tokens; peer reviewed & merged.

#### `S1-PB02-FE-01` — Build User Login Page (ACC-P02), AuthContext & Protected/Guest Route Guards
- **Unique Task ID:** `S1-PB02-FE-01`
- **Task Title:** Build User Login Page (ACC-P02), AuthContext & Protected/Guest Route Guards
- **Parent Product Backlog ID:** `PB02`
- **Assigned Sprint:** Sprint 1
- **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi`
- **Contract / Operation Refs:** `OP-ACC-01`, `OP-ACC-03` (`ACC-P02`)
- **Status:** `Ready`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S1-PB01-INFRA-01`, `S1-PB01-INT-01`
- **Technical Description:** Build lightweight React Context `AuthProvider`, Native Fetch CSRF bootstrap/rotation interceptor, `ProtectedRoute`/`GuestOnlyRoute` guards, and `ACC-P02` Login RHF page.
- **Exact Scope of Work:**
  - **Pages/Components:** `AuthProvider` (`OP-ACC-01` session bootstrap), `ProtectedRoute`/`GuestOnlyRoute`, `ACC-P02` Login form (`credential` per `DEC-01`, `password`).
  - **Auth & Error UX:** Update rotated CSRF token on `OP-ACC-03` success (`DEC-33`); render neutral `AUTH_INVALID` error banner without leaking account existence; on `AUTH_REQUIRED` redirect to `ACC-P02` cleanly **without** auto-replaying blocked mutations (`10` §4).
  - **Exclusions:** Zero Redux/Zustand/TanStack Query; zero JWT/localStorage secrets.
- **Expected Deliverable:** `AuthProvider`, route guards, Fetch CSRF client, `ACC-P02` page, and RTL tests.
- **Test Plan & Acceptance Criteria:**
  1. Successful login populates auth context and updates rotated CSRF token for subsequent unsafe calls.
  2. Invalid credentials render neutral `AUTH_INVALID` banner; protected routes redirect unauthenticated users cleanly without auto-replay.
  3. Vitest + RTL tests pass for bootstrap, success, invalid login, and guard bounce.
- **Definition of Ready Gate:** Blocked until `S1-PB01-INT-01` closes `DEC-01,14,28,31,32,33` (`DEC-36` `APPROVED`).
- **Definition of Done:** Frontend typecheck, build, RTL tests pass; peer reviewed & merged.

#### `S1-PB03-FE-01` — Implement Header Logout Action (ACC-P05) & Client Session State Reset
- **Unique Task ID:** `S1-PB03-FE-01`
- **Task Title:** Implement Header Logout Action (ACC-P05) & Client Session State Reset
- **Parent Product Backlog ID:** `PB03`
- **Assigned Sprint:** Sprint 1
- **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi`
- **Contract / Operation Refs:** `OP-ACC-04` (`ACC-P05`)
- **Status:** `Ready`
- **Estimate:** `1` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S1-PB02-FE-01`
- **Technical Description:** Wire user Logout control (`ACC-P05`) inside `AppShell / NavigationHeader`, sending Fetch `POST` + CSRF (`OP-ACC-04`) and clearing client auth state cleanly.
- **Exact Scope of Work:**
  - Add authenticated Logout trigger in header (never `GET` link), disable while submitting, send `OP-ACC-04` `POST`, reset `AuthProvider`, navigate via React Router, show error banner on failure.
  - **Exclusions:** No unrelated account deletion/deactivation UI (`DEC-19` Admin only).
- **Expected Deliverable:** Header logout action + RTL test suite.
- **Test Plan & Acceptance Criteria:**
  1. Clicking Logout dispatches `POST` (`OP-ACC-04`) with CSRF header and clears client session state.
  2. Subsequent protected route navigation redirects user as Guest (`ACC-P02`).
- **Definition of Ready Gate:** Blocked on `S1-PB01-INT-01` (`OP-ACC-04`) & `S1-PB02-FE-01`.
- **Definition of Done:** Typecheck, build, RTL tests pass; PR merged.

#### `S1-PB04-FE-01` — Build Account Profile View (ACC-P03) & Edit Form (ACC-P04) Pages
- **Unique Task ID:** `S1-PB04-FE-01`
- **Task Title:** Build Account Profile View (ACC-P03) & Edit Form (ACC-P04) Pages
- **Parent Product Backlog ID:** `PB04`
- **Assigned Sprint:** Sprint 1
- **Workstream:** Frontend
- **Responsible Person:** Abolfazl Rahmati
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi`
- **Contract / Operation Refs:** `OP-ACC-05`, `OP-ACC-06` (`ACC-P03`, `ACC-P04`)
- **Status:** `Ready`
- **Estimate:** `2` *(Provisional)*
- **Priority:** `Medium`
- **Dependencies:** `S1-PB02-FE-01`
- **Technical Description:** Implement protected account profile view (`ACC-P03`) and permitted field edit page (`ACC-P04`) aligned to `DEC-03` whitelist.
- **Exact Scope of Work:**
  - Load current profile via `OP-ACC-05` (`SafeUser` without `username`); render loading skeleton, read-only `email`/`phone_number`, RHF `OP-ACC-06` update form (`first_name` and `last_name` mandatory/non-empty per `DEC-03`), and authenticated password change form (`OP-ACC-07` per `DEC-04`).
  - Map `DUPLICATE_VALUE` / `FIELD_INVALID` errors cleanly; never render `is_staff`, `is_superuser`, or `is_active` editors.
  - **Exclusions:** Zero public profile views for other users; zero order/catalog tables here (`INT-08`/`INT-09` live in `PB13`/`PB15`).
- **Expected Deliverable:** `ACC-P03`/`ACC-P04` React pages and Vitest + RTL tests.
- **Test Plan & Acceptance Criteria:**
  1. Unauthenticated visits redirect to `ACC-P02`; loading, empty optional fields, success update, and field error states render accurately.
  2. Form never exposes or submits security flags (`is_staff`, `is_active`); RTL tests pass.
- **Definition of Ready Gate:** Blocked on `S1-PB01-INT-01` (`DEC-03,04,21,22,28,31,32`) & `S1-PB02-FE-01`.
- **Definition of Done:** `tsc`, `vitest`, `vite build` pass; matches Figma tokens; PR merged.

---

### Group C — Sana Salimi (`sanichi`) *(Backend DRI)* & Independent Testing (`rhmti01`)

#### `S1-PB01-BE-01` — Implement User Registration Django Form, View & Email/Phone Normalization
- **Unique Task ID:** `S1-PB01-BE-01`
- **Task Title:** Implement User Registration Django Form, View & Email/Phone Normalization
- **Parent Product Backlog ID:** `PB01`
- **Assigned Sprint:** Sprint 1
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** `OP-ACC-02`
- **Status:** `Ready`
- **Estimate:** `2` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S1-PB01-INT-01`
- **Technical Description:** Build Django registration `Form`/`ModelForm` and CSRF-protected `POST` `JsonResponse` View (`OP-ACC-02`) in `backend/apps/accounts/` against `accounts.User`.
- **Exact Scope of Work:**
  - Parse JSON securely (zero DRF); bind Django Form implementing `MCR-001` Strategy A: mandatory non-empty `first_name` and `last_name` (`DEC-03`), trimmed/lowercased unique `email` (`DEC-21`), mandatory unique 11-digit ASCII `phone_number` (`^[0-9]{11}$`, `DEC-22`), `password` + `password_confirmation` (never stored) with all 4 existing Django password validators (`DEC-PWD-01`), and auto-generated internal `username` via `CustomUserManager` (never exposed publicly), paired with `EmailOrPhoneBackend` and preserving Groups, Permissions, and existing foreign keys.
  - Apply forward-only migration `0003` (never modifying historical migrations `0001` and `0002`; design approved in `MCR-001`, implementation executed in this task); handle unique constraint race safely (`IntegrityError`).
  - **Exclusions:** Zero email verification flow (`CON-02` Phase 4), zero DRF serializers, zero SQLite fallback.
- **Expected Deliverable:** `accounts` registration Form, View (`OP-ACC-02`), URL pattern, and unit tests.
- **Test Plan & Acceptance Criteria:**
  1. Valid `POST` creates exact `1` `accounts.User` with hashed password and returns `OP-ACC-02` DTO (`DEC-02`).
  2. Duplicate normalized email, duplicate phone, invalid/non-ASCII phone (`^[0-9]{11}$`), blank `first_name`/`last_name`, or weak password returns contract `CONCURRENT_CONFLICT`/`FIELD_INVALID` with zero partial rows.
  3. Internal auto-generated `username` never appears in API responses, forms, or error messages (`MCR-001`).
- **Definition of Ready Gate:** **Unblocked** — Stage 1 decisions (`DEC-02,14,21,22,28,31..33,DEC-PWD-01,MCR-001`) `APPROVED`, `sanichi` confirmed, and `OP-ACC-02` locked in `openapi.yaml`.
- **Definition of Done:** Backend `check`, `makemigrations --check`, `PostgreSQL Backend Checks` CI green; 47 baseline tests intact; peer reviewed & merged.

#### `S1-PB02-BE-01` — Implement Session Login API, CSRF Bootstrap/Rotation & JSON Auth Error Handler
- **Unique Task ID:** `S1-PB02-BE-01`
- **Task Title:** Implement Session Login API, CSRF Bootstrap/Rotation & JSON Auth Error Handler
- **Parent Product Backlog ID:** `PB02`
- **Assigned Sprint:** Sprint 1
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** `OP-ACC-01`, `OP-ACC-03` (+ global API Auth/CSRF JSON boundary)
- **Status:** `Ready`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `Critical`
- **Dependencies:** `S1-PB01-INT-01`
- **Technical Description:** Build CSRF bootstrap (`OP-ACC-01`), session login `POST` View (`OP-ACC-03`) with `rotate_token`, and reusable `apps/core` JSON API auth/CSRF error handling preventing HTML 302 redirects / HTML 403 pages on API endpoints.
- **Exact Scope of Work:**
  - Implement `OP-ACC-01` (`GET` CSRF/session status) and `OP-ACC-03` (`POST` `AuthenticationForm`, `login()`, `rotate_token` per `DEC-33`, credential policy `DEC-01`, neutral `AUTH_INVALID` on wrong/inactive user).
  - Configure `backend/config/settings.py` cookie/proxy/CORS topology strictly per approved `DEC-33` while keeping `DjangoTemplates` intact for `/admin/`.
  - Add reusable API auth/CSRF error helpers inside `backend/apps/core/` returning JSON (`AUTH_REQUIRED`, `PERMISSION_DENIED`) for API routes.
  - **Exclusions:** No JWT tokens, no user-facing Django HTML templates, no DRF.
- **Expected Deliverable:** Session/CSRF Auth endpoints, core JSON error boundary, `settings.py` (`DEC-33`), and unit tests.
- **Test Plan & Acceptance Criteria:**
  1. Valid credentials establish Django session cookie and rotate CSRF token (`DEC-33`).
  2. Invalid credentials or `is_active=False` return neutral `AUTH_INVALID` without leaking account existence.
  3. Protected API requests lacking session/CSRF return JSON errors (zero HTML 302/403), while `/admin/` keeps standard Admin behavior.
- **Definition of Ready Gate:** Blocked on `S1-PB01-INT-01` (`DEC-01,14,28,31,32,33`).
- **Definition of Done:** `PostgreSQL Backend Checks` CI passes; zero committed secrets; peer reviewed & merged.

#### `S1-PB03-BE-01` — Implement CSRF-Protected POST User Logout Endpoint & Session Teardown
- **Unique Task ID:** `S1-PB03-BE-01`
- **Task Title:** Implement CSRF-Protected POST User Logout Endpoint & Session Teardown
- **Parent Product Backlog ID:** `PB03`
- **Assigned Sprint:** Sprint 1
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** `OP-ACC-04`
- **Status:** `Ready`
- **Estimate:** `1` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S1-PB02-BE-01`
- **Technical Description:** Build `POST`-only CSRF-protected `OP-ACC-04` logout View in `accounts` calling `django.contrib.auth.logout(request)` and returning `JsonResponse`.
- **Exact Scope of Work:**
  - Reject non-`POST` methods (HTTP 405), enforce auth + CSRF, flush session cleanly via `logout(request)`.
  - **Exclusions:** Zero `GET` logout endpoints; zero HTML redirect responses.
- **Expected Deliverable:** `OP-ACC-04` View, URL route, and unit tests.
- **Test Plan & Acceptance Criteria:**
  1. `POST` with valid session + CSRF clears session so subsequent `OP-ACC-05` returns JSON `AUTH_REQUIRED`.
  2. `GET` or missing-CSRF `POST` fails cleanly without invalidating session.
- **Definition of Ready Gate:** Blocked on `S1-PB01-INT-01` (`DEC-14,28,31,32,33`) and `S1-PB02-BE-01`.
- **Definition of Done:** PostgreSQL tests pass in CI; zero model/migration edits; PR merged.

#### `S1-PB04-BE-01` — Implement Profile View/Edit Django Form & JSON Endpoints with Field Whitelist
- **Unique Task ID:** `S1-PB04-BE-01`
- **Task Title:** Implement Profile View/Edit Django Form & JSON Endpoints with Field Whitelist
- **Parent Product Backlog ID:** `PB04`
- **Assigned Sprint:** Sprint 1
- **Workstream:** Backend
- **Responsible Person:** Sana Salimi
- **Tested By:** `Abolfazl Rahmati` (`rhmti01`)
- **Peer Reviewer / Collaborator:** Abolfazl Rahmati
- **Contract / Operation Refs:** `OP-ACC-05`, `OP-ACC-06`
- **Status:** `Ready`
- **Estimate:** `2` *(Provisional)*
- **Priority:** `Medium`
- **Dependencies:** `S1-PB02-BE-01`
- **Technical Description:** Implement authenticated `OP-ACC-05` (`GET`) and `OP-ACC-06` (`PATCH`/`POST`) Views operating exclusively on `request.user` via `ModelForm` whitelisted to `DEC-03` fields.
- **Exact Scope of Work:**
  - Serialize safe current user profile (`OP-ACC-05`, excluding password hash); validate updates via `ModelForm` allowing ONLY `DEC-03` fields and enforcing `DEC-21/22` normalization/uniqueness.
  - Explicitly ignore/reject any payload key targeting `is_staff`, `is_superuser`, `is_active`, `groups`, `user_permissions`, or arbitrary `user_id` (`AC-05`, `BR-05`). Include password change only if `DEC-04` approves.
  - **Exclusions:** Zero other-user profile endpoints (`BR-05`); zero cross-app order/bid joins in `accounts`.
- **Expected Deliverable:** `OP-ACC-05` & `OP-ACC-06` Views, `ModelForm`, URL patterns, and unit tests.
- **Test Plan & Acceptance Criteria:**
  1. Authenticated `GET`/`PATCH` returns and persists strictly `request.user`'s permitted attributes.
  2. Privilege-escalation fields or cross-user modifications are rejected (`AC-05`); guests get `AUTH_REQUIRED`.
- **Definition of Ready Gate:** Blocked on `S1-PB01-INT-01` (`DEC-03,04,14,21,22,31,32`) and `S1-PB02-BE-01`.
- **Definition of Done:** PostgreSQL CI passes; 47 baseline tests preserved; PR merged.

#### `S1-PB04-TEST-01` — Implement Backend Accounts Auth, CSRF JSON Error & AC-01..05 Test Suite
- **Unique Task ID:** `S1-PB04-TEST-01`
- **Task Title:** Implement Backend Accounts Auth, CSRF JSON Error & AC-01..05 Test Suite
- **Parent Product Backlog ID:** `PB04`
- **Assigned Sprint:** Sprint 1
- **Workstream:** Testing
- **Responsible Person:** Abolfazl Rahmati (`rhmti01`) *(Independent Tester for Sana's Backend implementation)*
- **Tested By:** `Sana Salimi` (`sanichi`)
- **Peer Reviewer / Collaborator:** `Sana Salimi` (`sanichi`)
- **Contract / Operation Refs:** `OP-ACC-01`–`OP-ACC-07`
- **Status:** `Ready`
- **Estimate:** `3` *(Provisional)*
- **Priority:** `High`
- **Dependencies:** `S1-PB01-BE-01`, `S1-PB02-BE-01`, `S1-PB03-BE-01`, `S1-PB04-BE-01`
- **Technical Description:** Build end-to-end PostgreSQL API security & contract integration tests across `OP-ACC-01`–`OP-ACC-06` validating `AC-01`–`AC-05`, `NFR-02`, CSRF enforcement, and JSON error conformance.
- **Exact Scope of Work:**
  - Exercise `Client(enforce_csrf_checks=True)` on PostgreSQL 17: CSRF bootstrap → Register (`AC-01`) → Duplicate email/phone rejection (`AC-02`) → Login & CSRF rotation check (`AC-03`) → Bad/inactive login (`AC-04`) → Profile whitelist & privilege escalation denial (`AC-05`) → Logout & post-logout denial.
  - Assert zero HTML 302 redirects or HTML 403 CSRF error bodies; preserve all 5 existing `accounts` model tests.
  - **Exclusions:** Browser Playwright rendering (handled in `S1-PB04-INT-02`).
- **Expected Deliverable:** Automated `accounts` API & CSRF integration test module running in PostgreSQL CI.
- **Test Plan & Acceptance Criteria:**
  1. 100% of `AC-01`–`AC-05`, `ACC-T01`–`ACC-T11`, `PB03` logout, and `enforce_csrf_checks=True` scenarios pass on PostgreSQL 17.
  2. Output conforms verbatim to `DEC-14` / `DEC-31` JSON error contracts.
- **Definition of Ready Gate:** Unblocked on ownership (`rhmti01` Independent Tester); waits for upstream `S1-PB01..04-BE-01` completion.
- **Definition of Done:** Executed in `PostgreSQL Backend Checks` CI (`--verbosity 2`, zero skipped assertions); PR merged.

---

## 4. Sprint 1 Dependencies, Risks & Checkpoints

- **Sprint Entry Status:** Stage 1 Decision Lock (`4a5d399`), `OQ-TEAM-01A/B/C`, `P2-04` (`frontend/` foundation), and `docs/contracts/openapi.yaml` (`OP-ACC-01..07`) are complete. Sprint 1 tasks are unblocked for GitHub Issue rollout and implementation.
- **Outbound Sprint Blockers:** `S1-PB01-INFRA-01`, `S1-PB01-INT-01`, `S1-PB02-BE-01`, and `S1-PB02-FE-01` gate Sprint 2 Catalog API & Seller auth flows.
- **Sprint 1 Risks:**
  - *Abolfazl Rahmati Bandwidth (`22` pts incl. `S1-PB04-TEST-01` Independent Testing):* `S1-PB01-INFRA-01` (`P2-04`) is already merged to `main`, reducing active Sprint 1 coding load cleanly.
  - *Reciprocal Cross-Testing (`rhmti01` <-> `sanichi`):* Both developers enforce `IMPLEMENTER != INDEPENDENT TESTER` across all Sprint 1 PRs.
- **Review Checkpoints:**
  - *Day 2:* `S1-PB01-INT-01` merged (`OP-ACC-*` published in `docs/contracts/openapi.yaml`) & `OQ-TEAM-01B`/`01C` resolved.
  - *Day 5:* `S1-PB01-INFRA-01` FE CI green; `OP-ACC-01..03` runnable on PostgreSQL.
  - *Sprint 1 Closeout (`GATE-ACC`):* `S1-PB04-INT-02` Playwright E2E green + observed Sprint 1 velocity recorded to calibrate Sprint 2–4 estimates.
