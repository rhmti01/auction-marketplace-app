# ADR-001: Decoupled Monorepo Architecture (React SPA + Django Views/Forms/JsonResponse with Session & CSRF Auth)

- **ADR ID:** `ADR-001`
- **Status:**
  - **Owner-Approved Technical Architecture:** `APPROVED` (by project owner `rhmti01`)
  - **Documentation Status:** `DRAFT` (Layer 1 architecture docs merged at PR #1 `9df6432`; Layer 2 API/UI contracts remain pending)
  - **Backend Directory Migration (`P2-02`):** `MERGED TO main` (`chore/p2-02-backend-monorepo`, PR #2 at commit `46df0c6`; `frontend/` and remaining monorepo/Agent Kit runtime infrastructure remain planned and not yet implemented)
  - **Academic Compliance Approval (Instructor/TA):** `PENDING / UNRESOLVED` (tracked as `CON-05`)
- **Date:** `2026-11-28`
- **Historical Baseline:** Git `71f4d3f` (`main`), Django `6.1.2`, PostgreSQL `17.12`, `34` applied migrations, `47` previously verified passing tests
- **Scope Boundary:** Originally authored as the Phase 2 architecture specification (which did not itself move code); the approved Backend directory migration into `backend/` (`backend/apps/`) has been merged into `main` via PR #2 (`46df0c6`, `chore/p2-02-backend-monorepo`), while `frontend/`, remaining shared monorepo infrastructure, final API routes/schemas, and `OPEN` decisions remain unimplemented.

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
- **Planned Monorepo Structure (not yet implemented):**
  - `frontend/` — New React application (not yet created).
  - Root `/` remaining infrastructure — `.github/` workflows/templates and the runtime Agent Kit (architecture blueprint merged in PR #3 `b219b9d` / PR #4 `2f73b26`; runtime files including shared repository entry point, Rules, Agent Skills, portable Workflow Specs, hooks, and Antigravity bindings remain planned, not yet created, and subject to pending `DEC-AG-*` approvals; `README.md`, `.gitignore`, `.vscode/`, and `docs/` remain at the repository root).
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
- **Team Roles:**
  - `rhmti01`: Project Lead, Frontend, UI/UX, Figma, and Design System; leads initial architecture documentation and monorepo baseline preparation before onboarding the second developer.
  - Second developer: Backend, Django, PostgreSQL, APIs, and application services (onboarded after monorepo structure and initial contracts are ready).
  - Shared ownership: architecture, API contracts, integration, CI, and code review.
- **Workflow:** GitHub Issues and GitHub Projects serve as the single task-management source of truth. Work uses feature branches and Pull Requests targeting `main` with mandatory human review before merge and **no stacked phase branches**. Both developers use Antigravity, supported by a planned Agent Kit (`P2-03B` blueprint architecture merged at `b219b9d`/`2f73b26`; runtime files covering shared entry point proposal, Rules, Agent Skills, portable Workflow Specs, hooks, and Antigravity bindings are not yet created and remain subject to pending `DEC-AG-*` approvals).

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
- Exact API URL namespaces, trailing-slash conventions, JSON response/error envelopes, and HTTP status mappings remain **OPEN** (`DEC-14`, `DEC-28`, `DEC-31`, `DEC-32`) until explicitly designed and approved in Layer 2 contracts.

### 3.3. Session Authentication & CSRF Requirements
- Django's `SessionMiddleware`, `AuthenticationMiddleware`, and `CsrfViewMiddleware` remain active in Phase 2.
- State-changing requests (`POST`, `PUT`, `PATCH`, `DELETE`) from React must include a valid CSRF token (`X-CSRFToken`) and session cookies via Fetch.
- Local development origin/proxy topology (e.g., Vite proxy vs CORS/trusted origins) remains **OPEN** (`DEC-33`) until explicitly approved prior to `frontend/` integration.

### 3.4. Django Admin Template Exception
- `TEMPLATES` with `BACKEND = 'django.template.backends.django.DjangoTemplates'` and `'APP_DIRS': True` must remain configured in `config/settings.py` so `django.contrib.admin` functions normally. Removing Django's template engine is prohibited.

---

## 4. Critical Academic Compliance Conflict (`CON-05`)

The professor's course instructions explicitly specify Django Templates in Phase 2 (`URL، View، Template و Formهای موردنیاز`) and Template optimization in Phase 4. While the project owner has approved React (`frontend/`) as the exclusive user-facing UI, **React has not yet been approved by the course instructor or TA as an academic substitute for user-facing Django Templates.**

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
1. **Academic Compliance Risk (`CON-05`):** Grading rubric references Django Templates. *Mitigation:* Retain Django Admin templates, keep `CON-05` open/visible, and obtain explicit instructor/TA sign-off before Phase 2 evaluation.
2. **Local Dev Cookie/CSRF Friction:** Vite dev server and Django run on separate ports locally, which can break session cookies or CSRF if misconfigured. *Mitigation:* Resolve `DEC-33` explicitly before `frontend/` auth wiring without disabling `CsrfViewMiddleware`.
3. **Ad-hoc JSON Payloads Without DRF:** Manually built `JsonResponse` payloads can drift across apps/developers. *Mitigation:* Close `DEC-14`, `DEC-28`, `DEC-31`, and `DEC-32` before Layer 2 technical specs and enforce contract tests.
4. **Monorepo File Move Breakage (`backend/`):** Moving `Apps/`, `config/`, `.env`, `venv`, and `media/` can break `manage.py`, `BASE_DIR`, `.vscode/settings.json`, or `.gitignore`. *Mitigation:* Completed and verified in `P2-02` (merged into `main` via PR #2 at `46df0c6`) by checking `check`, `makemigrations --check --dry-run`, `showmigrations`, `/admin/`, and all `47` tests post-move.
5. **Layer 1 Aligned / Remaining Layer 2 Contract Risk:** Layer 1 alignment across the Phase 2 documentation suite (`P2-01A` `fcc85f5`, `P2-01B.1` `cc26446`, `P2-01B.2` `4759fa4`, `P2-01C` merged via PR #1 at `9df6432`) and the `backend/` migration (`P2-02`, merged via PR #2 at `46df0c6`) are complete (and `P2-03B` agent architecture blueprint merged via PR #3 `b219b9d` / PR #4 `2f73b26`), while `frontend/`, `.github/`, runtime Agent Kit files, and Layer 2 contracts remain future work. *Mitigation:* Keep all Phase 2 docs in `DRAFT`, treat `ADR-001` + `00-master-spec.md` + `04-open-decisions.md` (`DEC-01`–`DEC-35` and `CON-05`) as controlling, and do not begin feature implementation until remaining monorepo setup (CI, runtime Agent Kit), open decision closures, and `APPROVED` Layer 2 technical specs.

---

## 7. Related References

- **Conflicts:** `CON-01` (PostgreSQL baseline completed at `648b864`/`71f4d3f`), `CON-05` (React vs. Django Templates academic compliance).
- **Architecture-Impacted Decisions:** `DEC-34` (`APPROVED` for `P2-02` backend migration); remaining `OPEN` decisions: `DEC-04`, `DEC-11`, `DEC-14`, `DEC-15`, `DEC-16`, `DEC-24`, `DEC-27`, `DEC-28`, `DEC-29`, `DEC-30`, `AUD-06`, and integration/API-contract decisions `DEC-31`, `DEC-32`, `DEC-33`, `DEC-35` in [04-open-decisions.md](../phase2/04-open-decisions.md).
- **Governance & Master Docs:** [00-master-spec.md](../phase2/00-master-spec.md), [16-agent-execution-rules.md](../phase2/16-agent-execution-rules.md), [architecture.md](../architecture.md), [project-scope.md](../project-scope.md).
