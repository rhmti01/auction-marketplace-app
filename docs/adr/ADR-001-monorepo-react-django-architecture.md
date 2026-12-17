# ADR-001: Decoupled Monorepo Architecture (React SPA + Django Views/Forms/JsonResponse with Session & CSRF Auth)

- **ADR ID:** `ADR-001`
- **Status:**
  - **Owner-Approved Technical Architecture:** `APPROVED` (by project owner `rhmti01`)
  - **Documentation Status:** `SYNCHRONIZED` (Stage 1 decisions locked in PR #14 `4a5d399`; Sprint 1 OpenAPI 3.1 contract in `docs/contracts/openapi.yaml`)
  - **Monorepo Foundations:** `backend/` (`P2-02` PR #2 `46df0c6`), `.github/` (`P2-03A` PR #7), `frontend/` (`P2-04` PR #8), and `.agents/` (`P2-05` PR #13) are **MERGED TO `main`**
  - **Course Track Status (`CON-05`):** `RESOLVED BY TRACK SEPARATION` (`2026-12-18`, [course-tracks.md](../governance/course-tracks.md)) — `main` = Software Engineering 2 (React SPA + Scrum); `phase-2-demo` = Web Programming (Pure Django Templates, 4 Phases)
- **Date:** `2026-11-28`
- **Historical Baseline:** Git `71f4d3f` (`main`), Django `6.1.2`, PostgreSQL `17.12`, `34` applied migrations, `47` previously verified passing tests
- **Scope Boundary:** Defines the decoupled React + Django monorepo architecture. `backend/`, `frontend/`, `.github/`, and `.agents/` foundations are merged to `main`, Sprint 1 decisions and `MCR-001` Strategy A are `APPROVED`, and `docs/contracts/openapi.yaml` defines Sprint 1 `OP-ACC-01..07`; application feature views/UI and Sprint 2–4 decisions (`DEC-05..13`, `DEC-16..20`, `DEC-23..27`, `DEC-29..30`, `DEC-35`, `AUD-06`) remain pending.

---

## 1. Context and Motivation

Phase 1 established the PostgreSQL 17.12 database baseline (`71f4d3f`) with five Django packages under `Apps/` (`core`, `accounts`, `catalog`, `auctions`, `orders`) and project settings in `config/` at the repository root. The earlier Phase 2 draft specification suite (`docs/phase2/`) was written under the assumption of a single-root Django project rendered via user-facing Django Templates and explicitly marked React/Next.js and React APIs out of scope.

To support a Figma-driven Design System UI, clean separation of concerns between presentation and domain logic, and structured parallel collaboration between two developers using Antigravity, the project owner approved transitioning Phase 2 to a single-repository monorepo pairing a React Single-Page Application (SPA) with pure Django server-side Views, Forms, and `JsonResponse` endpoints.

---

## 2. Owner-Approved Decisions and Selected Stack

### 2.1. Monorepo Layout (Historical Baseline vs. Implementation Status)
- **Historical Baseline (`71f4d3f`):** Prior to the monorepo migration, the Django project resided at the repository root (`Apps/`, `config/`, `manage.py`, `requirements.txt`) with no `frontend/` directory.
- **Implemented Backend Layout (`P2-02`, merged into `main` via PR #2 at `46df0c6`):**
  - `backend/` — Existing Django project migrated into `backend/` with normalized lowercase `apps` package (`backend/apps/`, `backend/config/`, `backend/manage.py`, `backend/requirements.txt`, `backend/.env.example`), preserving all domain models, app labels, 34 migrations, and 47 passing PostgreSQL tests.
- **Implemented Monorepo Foundations (`main`):**
  - `frontend/` — React + Vite + TypeScript + Tailwind + shadcn/ui + React Router + Native Fetch foundation (`P2-04`, awaiting Phase 2 feature pages).
  - Root `/` infrastructure — `.github/` templates & PostgreSQL CI (`P2-03A`), `AGENTS.md` + `.agents/` runtime kit (`P2-05`; `DEC-AG-01..04, 06, 08, 10..12` `ACCEPTED`, while `DEC-AG-05, 07, 09` remain `PROPOSED`), `README.md`, `.gitignore`, `.vscode/`, and `docs/`.
- **Non-Negotiable Preservation Invariant:** Moving Django into `backend/` must preserve all domain models, Django app labels (`core`, `accounts`, `catalog`, `auctions`, `orders`), the 16 local / 34 total migrations, PostgreSQL schema/constraints, and all 47 existing tests.

### 2.2. Frontend Stack (`frontend/`)
- **Approved:** React, Vite, TypeScript, React Router, Tailwind CSS, shadcn/ui, React Hook Form, Native Fetch API, lightweight React hooks/context only when needed, Vitest, React Testing Library, and Playwright.
- **Explicitly Excluded:** Next.js, Redux, Zustand, TanStack Query, and any unapproved dependencies.

### 2.3. Backend Stack (`backend/`)
- **Approved:** Django `6.1.2`, PostgreSQL `17`, Django Views, Django Forms / ModelForms, `django.http.JsonResponse`, Django Authentication, Session Cookies, and CSRF protection.
- **Explicitly Excluded:** Django REST Framework (DRF).

### 2.4. Presentation & Design System
- React is the **exclusive** user-facing Marketplace interface.
- **No user-facing Marketplace Django Templates** will be implemented.
- Django's internal template engine (`DjangoTemplates`) **must remain enabled** in `config/settings.py` to support Django Admin (`django.contrib.admin`, `PB16`).
- Visual implementation is guided by Figma and the existing Design System via Figwright MCP (already connected and verified; do not reinstall).

### 2.5. Academic Phase Boundaries
- **Phase 2:** Core functionality — Django Views, URLs, Forms, JSON API (`JsonResponse`), React pages, test data, and full core flows across `accounts`, `catalog`, `orders`, and `auctions`. Basic Django Session Authentication and CSRF protection are included in Phase 2 as essential infrastructure for React-to-Django requests.
- **Phase 3:** Custom Managers, advanced Session/Cookie management, and extensive Logging.
- **Phase 4:** Email verification, extended testing, UI optimization, final reporting, and approved optional features.
- **Boundary Rule:** Do not pull Phase 3, Phase 4, or optional bonus features into Phase 2 solely because React is used.

### 2.6. Team & Governance
- **Team Roles (Confirmed):**
  - Abolfazl Rahmati (`rhmti01`): Project Lead, Final Decision Authority, Frontend DRI, Documentation Owner, GitHub Issues & Milestone Creator; Independent Tester & PR Reviewer for Sana's tasks.
  - Sana Salimi (`sanichi`): Backend DRI (`backend/`), Database Engineering, Backend Technical Review; Independent Tester & PR Reviewer for Abolfazl's tasks.
  - Mandatory cross-testing rule: `IMPLEMENTER != INDEPENDENT TESTER` (see [source-of-truth.md](../governance/source-of-truth.md)).
- **Workflow:** GitHub Issues and GitHub Projects serve as the single task-management source of truth. Work uses feature branches and Pull Requests targeting `main` with mandatory reciprocal human review before merge and **no stacked phase branches**. Both developers use Antigravity with the merged Agent Kit (`AGENTS.md`, `.agents/`).

---

## 3. Architectural Boundaries & Principles

### 3.1. Backend vs. Frontend Responsibilities
- **Backend (`backend/`) owns:**
  - All domain models, database integrity constraints, `Model.clean()`, PostgreSQL `transaction.atomic()` blocks, and row-level locking (`select_for_update()`).
  - Authoritative server-side validation via Django Forms / ModelForms and domain services.
  - Server-side authentication state (`request.user`), ownership (`seller`, `buyer`, `bidder`), authorization, server clock (`timezone.now()`), auction `finalized_at`, order amount derivation, and `JsonResponse` serialization.
  - Django Admin (`/admin/`).
- **Frontend (`frontend/`) owns:**
  - Client routing (React Router), Figma-aligned UI components (Tailwind CSS + shadcn/ui), and responsive UX.
  - Client-side form UX validation and server field-error display via React Hook Form.
  - HTTP transport via Native Fetch API (`credentials` cookie inclusion and CSRF header handling) and lightweight React state/hooks.
- **Boundary Rules:**
  - Client UI validation and hidden buttons never replace server-side authentication, ownership, or authorization, which remain strictly authoritative on the backend.
  - Browser-provided values are never authoritative by themselves: the client must never determine `seller`, `buyer`, `bidder`, `finalized_at`, or any `Order.amount`.
  - Direct purchase order price (`Order.amount` for `DIRECT`) must be derived exclusively from the server-side `Product.price`.
  - A bid amount (`Bid.amount`) is submitted by the user, but must be validated through Django Forms, domain rules (positive decimal, active server window, non-seller, `>= Product.price` for the first bid or `> MAX(Bid.amount)` thereafter), and transactional concurrency controls before acceptance.
  - Auction order amount (`Order.amount` for `AUCTION`) must be derived exclusively from the valid winning bid (`winning_bid.amount`).

### 3.2. Django Forms + `JsonResponse` Principles
- Django Views parse incoming JSON (or `multipart/form-data` for product image uploads) and bind data to Django `Form` / `ModelForm` classes so Django Forms remain the authoritative server-side form validation layer.
- Views return structured `JsonResponse` payloads with accurate HTTP status codes rather than HTML template renders or HTTP `302` template redirects.
- Sprint 1 API URL namespaces (`/api/v1/` with trailing slash `/`, `DEC-32`), `JsonResponse` envelopes (`DEC-31`), HTTP status/error mappings (`DEC-14`), and React Router conventions (`DEC-28`) are **`APPROVED`** (`2026-12-06`) and locked in [openapi.yaml](../contracts/openapi.yaml) for `OP-ACC-01..07`.

### 3.3. Session Authentication & CSRF Requirements
- Django's `SessionMiddleware`, `AuthenticationMiddleware`, and `CsrfViewMiddleware` remain active in Phase 2.
- State-changing requests (`POST`, `PUT`, `PATCH`, `DELETE`) from React must include a valid CSRF token (`X-CSRFToken`) and session cookies via Fetch.
- Local development origin/proxy topology (`DEC-33`) is **`APPROVED`** (`2026-12-06`): same-origin Vite dev proxy (`/api/v1`, `/media` to Django), explicit `CSRF_TRUSTED_ORIGINS` & cookie settings, `GET /api/v1/auth/csrf/` bootstrap, and `rotate_token` post-login.

### 3.4. Django Admin Template Exception
- `TEMPLATES` with `BACKEND = 'django.template.backends.django.DjangoTemplates'` and `'APP_DIRS': True` must remain configured in `config/settings.py` so `django.contrib.admin` functions normally. Removing Django's template engine is prohibited.

---

## 4. Course Track Separation (`CON-05` — Resolved)

The Django Templates requirement (`URL، View، Template و Formهای موردنیاز`) belongs to the **Web Programming** course track, which is developed separately on the isolated **`phase-2-demo`** branch without React. On **`main`**, this repository implements the **Software Engineering 2** course track using the owner-approved React SPA + Django `JsonResponse` monorepo architecture (`PB01`–`PB16`, Sprints 1–4). See [course-tracks.md](../governance/course-tracks.md) and `CON-05` in [docs/phase2/04-open-decisions.md](../phase2/04-open-decisions.md).

- **Recorded Conflict:** Tracked as `CON-05` in [docs/phase2/04-open-decisions.md](../phase2/04-open-decisions.md).
- **Compliance Discipline:**
  1. Never claim that React automatically satisfies the professor's Django Templates requirement.
  2. Preserve the professor's original phase requirements in scope and compliance references.
  3. Distinguish owner technical approval, documentation PR approval, and academic instructor/TA approval.
  4. Resolve `CON-05` explicitly with the instructor/TA prior to Phase 2 academic grading submission.

---

## 5. Alternatives Considered and Rejected

| Alternative | Reason Rejected |
|---|---|
| **User-facing Django Templates** | Rejected by project owner in favor of Figma Design System + React component UI and clean frontend/backend division of labor. |
| **Django REST Framework (DRF) + Token/JWT Auth** | Rejected as unnecessary overhead; pure Django Views, Django Forms, `JsonResponse`, and built-in Session/CSRF cookies align closer to course Django fundamentals. |
| **Next.js / Redux / Zustand / TanStack Query** | Rejected to prevent unnecessary framework complexity, SSR coupling, and state-management bloat in Phase 2. |
| **Separate Backend & Frontend Repositories** | Rejected; a single monorepo keeps shared API contracts, GitHub Issues/Projects, PRs, and CI atomic. |

---

## 6. Consequences and Migration Risks

### Positive Consequences
- Clear contract-first separation lets `rhmti01` prepare monorepo/frontend/design infrastructure while enabling smooth backend developer onboarding.
- Preserves 100% of Phase 1 PostgreSQL models, constraints, migrations, and existing 47 tests.
- Enforces server-side Django Form + PostgreSQL transaction integrity without DRF boilerplate.

### Risks & Mitigations
1. **Course Track Separation (`CON-05`):** Resolved by strictly isolating `phase-2-demo` (Web Programming, Pure Django Templates, 4 Phases) from `main` (Software Engineering 2, React SPA + Django `JsonResponse`, Scrum `PB01`–`PB16`). Retain `DjangoTemplates` on `main` solely for `/admin/`.
2. **Local Dev Cookie/CSRF Friction:** Vite dev server and Django run on separate ports locally, which can break session cookies or CSRF if misconfigured. *Mitigation:* `DEC-33` is `APPROVED` (same-origin Vite dev proxy + `GET /api/v1/auth/csrf/` + `rotate_token` post-login) without disabling `CsrfViewMiddleware`.
3. **Ad-hoc JSON Payloads Without DRF:** Manually built `JsonResponse` payloads can drift across apps/developers. *Mitigation:* `DEC-14`, `DEC-28`, `DEC-31`, `DEC-32`, and `DEC-36` are `APPROVED` and locked for Sprint 1 in [openapi.yaml](../contracts/openapi.yaml).
4. **Monorepo File Move Breakage (`backend/`):** Completed and verified in `P2-02` (`46df0c6`).
5. **Remaining Sprint 2–4 Contract Risk:** Monorepo foundations (`backend/`, `frontend/`, `.github/`, `.agents/`) are merged, and Sprint 1 decisions are `APPROVED`, while Sprint 2–4 domain decisions (`DEC-05..13`, `DEC-16..20`, `DEC-23..27`, `DEC-29..30`, `DEC-35`, `AUD-06`) remain `OPEN`. *Mitigation:* Enforce `pre-task-gate` (`BLOCKED_BY_DECISION`) on Sprint 2–4 tasks until their decision gates close.

---

## 7. Related References

- **Conflicts:** `CON-01` (PostgreSQL baseline completed at `648b864`/`71f4d3f`), `CON-05` (React vs. Django Templates academic compliance).
- **Architecture-Impacted Decisions:** `APPROVED` (`DEC-01`–`04`, `14`, `15`, `21`, `22`, `28`, `31`–`34`, `36`, `37`, `DEC-PWD-01`, `MCR-001`); remaining `OPEN` decisions: `DEC-05`–`13`, `16`–`20`, `23`–`27`, `29`–`30`, `35`, `AUD-06`, `CON-05` in [04-open-decisions.md](../phase2/04-open-decisions.md).
- **Governance & Master Docs:** [00-master-spec.md](../phase2/00-master-spec.md), [16-agent-execution-rules.md](../phase2/16-agent-execution-rules.md), [architecture.md](../architecture.md), [project-scope.md](../project-scope.md).
