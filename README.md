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

Stay inside `backend/` (if starting in a new terminal at the repository root, run `cd backend` first) with `backend/.venv` active and `backend/.env` configured, then verify Django configuration and apply all migrations (34 migrations total across Django built-in apps and `accounts`, `catalog`, `auctions`, `orders`):

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py showmigrations
python manage.py migrate
python manage.py createsuperuser
```

Enter a username, a unique email address, and a password when prompted. The password is not displayed while typing, and the account is stored in `auction_marketplace_db`. Do not add administrator credentials or `.env` files to the repository.

From inside `backend/`, start the development server:

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/admin/` and sign in with the administrator account. Stop the server with `Ctrl+C`.

## Running tests safely on PostgreSQL

Django tests run against the separate test database `test_auction_marketplace_db` (derived from `POSTGRES_DB`) and never modify `auction_marketplace_db`. On `2026-11-26`, all 47 tests in the suite (`29` domain model/constraint tests across `accounts`, `catalog`, `auctions`, and `orders`, plus `18` tests in `core`) passed against `test_auction_marketplace_db` on baseline commit `8b1446a`.

If `auction_marketplace_user` does not have PostgreSQL `CREATEDB` privilege (least-privilege setup), have a PostgreSQL superuser pre-create the dedicated test database once (`CREATE DATABASE test_auction_marketplace_db OWNER auction_marketplace_user;`) and run the test suite from inside `backend/` (run `cd backend` first only if opening a new terminal at the repository root) with `--keepdb`:

```powershell
python manage.py test --keepdb --verbosity 2
```

If `auction_marketplace_user` has `CREATEDB` permission in your local PostgreSQL instance, you can also run `python manage.py test --verbosity 2` from inside `backend/`. Never substitute SQLite for PostgreSQL constraint/migration verification.

## Project documentation

- [ADR-001: Monorepo React + Django Architecture](docs/adr/ADR-001-monorepo-react-django-architecture.md) *(approved target architecture for Phase 2; backend migration implemented on `chore/p2-02-backend-monorepo` pending review/merge, frontend not yet created)*
- [Project scope and requirements](docs/project-scope.md)
- [Application architecture and business rules](docs/architecture.md)
- [Data model specification and ERD](docs/data-model.md)
- [Phase 1 delivery checklist](docs/phase1-checklist.md)
- [Direct purchase process](docs/processes/direct-purchase.md)
- [Auction bidding process](docs/processes/place-bid.md)
- [Auction finalization and winner selection](docs/processes/finalize-auction.md)
- [Phase 2 specifications overview](docs/phase2/README.md)

## Implemented vs. planned repository layout

### Implemented repository layout (`backend/` migration — `DEC-34`)

- **`backend/` (implemented):** Contains the active Django 6.1.2 + PostgreSQL 17 backend (`backend/apps/`, `backend/config/`, `backend/manage.py`, `backend/requirements.txt`, `backend/.env.example`) along with local ignored runtime artifacts (`backend/.env`, `backend/.venv/`, `backend/media/`, local logs). All local Django apps live inside `apps` (`apps.accounts`, `apps.catalog`, `apps.auctions`, `apps.orders`, `apps.core`) with unchanged app labels (`accounts`, `catalog`, `auctions`, `orders`, `core`), 34 migrations, PostgreSQL constraints, and 47 tests.
- **Root `/` (implemented):** Shared documentation (`README.md`, `docs/`), `.gitignore`, and repository-level `.vscode/` configuration.

### Planned Phase 2 layout (not yet implemented)

Per [ADR-001](docs/adr/ADR-001-monorepo-react-django-architecture.md) and `DEC-34`, the remaining monorepo components are planned for subsequent tasks and do not exist yet:

- **`frontend/` (planned, not yet created):** React, Vite, TypeScript, React Router, Tailwind CSS, shadcn/ui, React Hook Form, Native Fetch API, lightweight React state/hooks, Vitest, React Testing Library, and Playwright (**no Next.js, Redux, Zustand, or TanStack Query**), aligned with Figma and the existing Design System via Figwright MCP.
- **Backend Phase 2 implementation (`backend/`):** Django Views, Django Forms/ModelForms (server-side validation), `JsonResponse`, Session Cookies, and CSRF protection (**no DRF**), while keeping Django Admin's internal `DjangoTemplates` engine.
- **Root automation & governance (planned, not yet created):** `.github/` workflows/templates and Antigravity Agent Kit (`AGENTS.md`, `GEMINI.md`, Rules, Workflows, Skills).
- **Academic compliance tracking:** Replacing user-facing Django Templates with React is owner-approved (`ADR-001`) and explicitly tracked as an unresolved academic compliance item (`CON-05` in [docs/phase2/04-open-decisions.md](docs/phase2/04-open-decisions.md)) requiring explicit instructor/TA resolution.
- **Workflow:** GitHub Issues and GitHub Projects serve as the task-management source of truth, using feature branches and PRs targeting `main` with human review (no stacked phase branches).

## Shared timestamp model

From inside `backend/`, import the abstract base with:
```python
from apps.core.models import TimeStampedModel
```
