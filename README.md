# auction-marketplace-app

Monorepo for the auction marketplace platform (`rhmti01/auction-marketplace-app`), supporting direct sales and online auctions.

## Development setup (Backend)

All Django backend source files live in `backend/`. Run all backend setup, Django management, Admin, and test commands from inside `backend/`.

Use Python 3.14 (CPython 3.14 series). Django 6.1.2 supports the Python 3.14 series. `backend/requirements.txt` pins:

- `Django==6.1.2`
- `Pillow==13.0.0` (product image handling)
- `psycopg[binary]==3.3.9` (PostgreSQL 17 adapter)
- `python-dotenv==1.2.4` (environment configuration loading from `backend/.env`)

From the repository root in Windows PowerShell, enter `backend/`, create and activate `backend/.venv/`, and install the pinned dependencies:

```powershell
cd backend
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If using Git Bash, ensure your terminal is inside `backend/` (run `cd backend` first if starting from the repository root), then activate the same environment with:

```bash
source .venv/Scripts/activate
```

## Environment & PostgreSQL configuration

`backend/config/settings.py` reads configuration from `backend/.env` (via `python-dotenv`) and connects Django exclusively to PostgreSQL (`django.db.backends.postgresql`). SQLite is discontinued and no SQLite fallback is configured. Historically, the PostgreSQL transition was configured on `2026-11-24` (commit `648b864`), verified on `2026-11-26` on the `8b1446a` code/test/dependency baseline, and finalized in documentation commit `71f4d3f`.

1. Copy `backend/.env.example` to `backend/.env` (i.e., `.env.example` to `.env` when inside `backend/`) and set local values (never commit `backend/.env` or real credentials; `backend/.env` is ignored by Git):

   - `DJANGO_SECRET_KEY`: non-empty secret key for local development
   - `DJANGO_DEBUG`: `True` for local development (`False` by default if omitted)
   - `POSTGRES_DB`: `auction_marketplace_db`
   - `POSTGRES_USER`: `auction_marketplace_user`
   - `POSTGRES_PASSWORD`: local password for `auction_marketplace_user`
   - `POSTGRES_HOST`: `127.0.0.1`
   - `POSTGRES_PORT`: `5432`

2. Ensure PostgreSQL 17 is running and that `auction_marketplace_db` exists and is owned by `auction_marketplace_user`.

## Django verification, migrations, and administration

Stay inside `backend/` (if starting in a new terminal at the repository root, run `cd backend` first) with `backend/.venv` active and `backend/.env` configured, then verify Django configuration and apply all migrations (`34` Phase 1 historical baseline migrations; `36` migrations total post-Sprint 1 `MCR-001` across Django built-in apps and `accounts`, `catalog`, `auctions`, `orders`):

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py showmigrations
python manage.py migrate
python manage.py createsuperuser
```

Follow the prompts to create the administrator account (Phase 1 baseline prompts for username, email, and password; under approved `MCR-001` Strategy A for Phase 2, `email` serves as `USERNAME_FIELD` with `first_name`, `last_name`, and `phone_number` while `username` is internal-only). The password is not displayed while typing, and the account is stored in `auction_marketplace_db`. Do not add administrator credentials or `.env` files to the repository.

From inside `backend/`, start the development server:

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/admin/` and sign in with the administrator account. Stop the server with `Ctrl+C`.

## Running tests safely on PostgreSQL

Django tests run against the separate test database `test_auction_marketplace_db` (derived from `POSTGRES_DB`) and never modify `auction_marketplace_db`. Historically, on `2026-11-26`, all `47` Phase 1 baseline tests (`29` domain model/constraint tests across `accounts`, `catalog`, `auctions`, and `orders`, plus `18` tests in `core`) passed against `test_auction_marketplace_db` on commit `8b1446a`. Following Sprint 1 (`PR #59`–`#78`, verified on `2026-12-17`), the expanded backend suite runs **`84` tests** (`accounts`, `catalog`, `auctions`, `orders`, `core`) against `test_auction_marketplace_db`.

If `auction_marketplace_user` does not have PostgreSQL `CREATEDB` privilege (least-privilege setup), have a PostgreSQL superuser pre-create the dedicated test database once (`CREATE DATABASE test_auction_marketplace_db OWNER auction_marketplace_user;`) and run the test suite from inside `backend/` (run `cd backend` first only if opening a new terminal at the repository root) with `--keepdb`:

```powershell
python manage.py test --keepdb --verbosity 2
```

If `auction_marketplace_user` has `CREATEDB` permission in your local PostgreSQL instance, you can also run `python manage.py test --verbosity 2` from inside `backend/`. Never substitute SQLite for PostgreSQL constraint/migration verification.

## Project documentation

- [ADR-001: Monorepo React + Django Architecture](docs/adr/ADR-001-monorepo-react-django-architecture.md) *(owner-approved Phase 2 architecture; `backend/`, `frontend/`, `.github/`, and `.agents/` merged to `main`)*
- [Project scope and requirements](docs/project-scope.md)
- [Application architecture and business rules](docs/architecture.md)
- [Data model specification and ERD](docs/data-model.md)
- [Phase 1 delivery checklist](docs/phase1-checklist.md)
- [Direct purchase process](docs/processes/direct-purchase.md)
- [Auction bidding process](docs/processes/place-bid.md)
- [Auction finalization and winner selection](docs/processes/finalize-auction.md)
- [Phase 2 specifications overview](docs/phase2/README.md)

## Implemented vs. planned repository layout

### Implemented repository layout (`main`)

- **`backend/` (implemented through Sprint 1):** Contains the active Django 6.1.2 + PostgreSQL 17 backend (`backend/apps/`, `backend/config/`, `backend/manage.py`, `backend/requirements.txt`, `backend/.env.example`) along with local ignored runtime artifacts (`backend/.env`, `backend/.venv/`, `backend/media/`, local logs). All local Django apps live inside `apps` (`apps.accounts`, `apps.catalog`, `apps.auctions`, `apps.orders`, `apps.core`) with unchanged app labels (`accounts`, `catalog`, `auctions`, `orders`, `core`), preserving the `34` historical Phase 1 baseline migrations, `29` Phase 1 PostgreSQL constraints, and `47` baseline tests, plus Sprint 1 `MCR-001` forward migrations `accounts/0003_alter_user_managers.py` (`PR #60`) and `accounts/0004_user_check_user_phone_number_format_and_more.py` (`PR #62`) and `OP-ACC-01..07` auth/profile APIs (**`36` migrations**, **`31` domain constraints**, **`84` passing backend tests** on `test_auction_marketplace_db`).
- **`frontend/` (foundation + Sprint 1 auth UI merged):** React 19, Vite, TypeScript, React Router, Tailwind CSS, shadcn/ui, React Hook Form, Native Fetch API (`frontend/src/lib/http.ts`), Vitest, React Testing Library, and Playwright (**no Next.js, Redux, Zustand, or TanStack Query**), including Sprint 1 `AppShell`, Vite `/api/v1` proxy, `AuthProvider`/route guards, `/register`, `/login`, `/profile`, password change, logout, `35` Vitest tests, and live `GATE-ACC` Playwright E2E (`PR #78`). Run frontend checks (`npm run typecheck`, `npm run lint`, `npm run test`, `npm run build`, and `npm run test:e2e`) from inside `frontend/`.
- **`.github/` & `.agents/` (merged):** GitHub Issue/PR templates, PostgreSQL Backend CI (`.github/workflows/backend-ci.yml`), and the Antigravity Agent Kit (`AGENTS.md`, `.agents/MANIFEST.yaml`, `.agents/project/profile.yaml`, Rules, Skills, Workflow Specs, and Antigravity adapters — no duplicate `GEMINI.md` or legacy `.agents/workflows/`).
- **Root `/` (implemented):** Shared governance and specification documentation (`README.md`, `AGENTS.md`, `docs/`, including [Source of Truth](docs/governance/source-of-truth.md) and [OpenAPI 3.1 Sprint 1 Contract](docs/contracts/openapi.yaml)), `.gitignore`, and `.vscode/`.

### Pending Phase 2 product implementation

- **Backend Phase 2 Sprint 2–4 feature endpoints (`backend/`):** `catalog`, `orders`, and `auctions` Django Views, Forms/ModelForms (server-side validation), transactional services (`C1`–`C4`), periodic finalization command/scheduler, `SEED-01..15`, and PostgreSQL concurrency tests (`DB-G08`) remain pending Sprint 2–4 decisions (**no DRF**, Django Admin `/admin/` remains on `DjangoTemplates`; `accounts` `MCR-001` & `OP-ACC-01..07` are delivered in Sprint 1).
- **Frontend Phase 2 Sprint 2–4 pages & deferred CI gates (`frontend/`, `.github/`, `.agents/`):** Catalog, Order, and Auction UI pages await Sprint 2–4 decisions and contracts (Sprint 1 `ACC-P01..05` pages are merged); Frontend CI (`frontend-ci.yml`), OpenAPI 3.1 CI, Agent Kit CI (`G7`), and Agent M3 lifecycle hooks (`G8`, `DEC-AG-05/07/09` `PROPOSED`) remain deferred to later sprints.
- **Course Track Separation (`main` vs. `phase-2-demo`):** This `main` branch belongs exclusively to the **Software Engineering 2 (مهندسی نرم‌افزار ۲)** course track (`ADR-001` React SPA + Django `JsonResponse` + Scrum `PB01`–`PB16` across Sprints 1–4). The separate **Web Programming (برنامه‌نویسی وب)** pure Django Templates track lives exclusively on the isolated **`phase-2-demo`** branch (4 course phases, without React or Scrum `PB`/`Sprint` terminology); see [Course Track Separation Policy](docs/governance/course-tracks.md) (`CON-05` resolved by track separation).
- **Workflow:** GitHub Issues and GitHub Projects serve as the task-management source of truth, using feature branches and PRs targeting `main` with human review (no stacked phase branches).

## Shared timestamp model

From inside `backend/`, import the abstract base with:
```python
from apps.core.models import TimeStampedModel
```
