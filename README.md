# auction-marketplace-django
Django-based marketplace for direct sales and online auctions

## Development setup

Use CPython 3.14.10. Django 6.1.2 supports the Python 3.14 series. `requirements.txt` pins:

- `Django==6.1.2`
- `Pillow==13.0.0` (product image handling)
- `psycopg[binary]==3.3.9` (PostgreSQL 17 adapter)
- `python-dotenv==1.2.4` (environment configuration loading from `.env`)

On Windows, create and activate a virtual environment, then install the pinned dependencies:

```powershell
py -3.14 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

In Git Bash, activate the same environment with:

```bash
source venv/Scripts/activate
```

## Environment & PostgreSQL configuration

`config/settings.py` reads configuration from `.env` (via `python-dotenv`) and connects Django to PostgreSQL (`django.db.backends.postgresql`). The PostgreSQL transition was configured on `2026-11-24` (commit `648b864`), verified on `2026-11-26` on the `8b1446a` code/test/dependency baseline, and finalized in documentation commit `71f4d3f`.

1. Copy `.env.example` to `.env` in the repository root and set local values (never commit `.env` or real credentials; `.env` is ignored by Git):

   - `DJANGO_SECRET_KEY`: non-empty secret key for local development
   - `DJANGO_DEBUG`: `True` for local development (`False` by default if omitted)
   - `POSTGRES_DB`: `auction_marketplace_db`
   - `POSTGRES_USER`: `auction_marketplace_user`
   - `POSTGRES_PASSWORD`: local password for `auction_marketplace_user`
   - `POSTGRES_HOST`: `127.0.0.1`
   - `POSTGRES_PORT`: `5432`

2. Ensure PostgreSQL 17 is running and that `auction_marketplace_db` exists and is owned by `auction_marketplace_user`.

## Django verification, migrations, and administration

With the virtual environment active and `.env` configured, verify Django configuration and apply all migrations (34 migrations total across Django built-in apps and `accounts`, `catalog`, `auctions`, `orders`):

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py showmigrations
python manage.py migrate
python manage.py createsuperuser
```

Enter a username, a unique email address, and a password when prompted. The password is not displayed while typing, and the account is stored in `auction_marketplace_db`. Do not add administrator credentials or `.env` files to the repository.

Start the development server:

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/admin/` and sign in with the administrator account. Stop the server with `Ctrl+C`. (Any pre-existing local `db.sqlite3` file is legacy/ignored by Git and is no longer configured in `config/settings.py`.)

## Running tests safely on PostgreSQL

Django tests run against the separate test database `test_auction_marketplace_db` (derived from `POSTGRES_DB`) and never modify `auction_marketplace_db`. On `2026-11-26`, all 47 tests in the suite (`29` domain model/constraint tests across `accounts`, `catalog`, `auctions`, and `orders`, plus `18` tests in `core`) passed against `test_auction_marketplace_db` on baseline commit `8b1446a`.

If `auction_marketplace_user` does not have PostgreSQL `CREATEDB` privilege (least-privilege setup), have a PostgreSQL superuser pre-create the dedicated test database once (`CREATE DATABASE test_auction_marketplace_db OWNER auction_marketplace_user;`) and run the test suite with `--keepdb`:

```powershell
python manage.py test --keepdb --verbosity 2
```

If `auction_marketplace_user` has `CREATEDB` permission in your local PostgreSQL instance, you can also run `python manage.py test --verbosity 2`. Never substitute SQLite for PostgreSQL constraint/migration verification.

## Project documentation

- [ADR-001: Monorepo React + Django Architecture](docs/adr/ADR-001-monorepo-react-django-architecture.md) *(approved target architecture for Phase 2; migration not yet executed)*
- [Project scope and requirements](docs/project-scope.md)
- [Application architecture and business rules](docs/architecture.md)
- [Data model specification and ERD](docs/data-model.md)
- [Phase 1 delivery checklist](docs/phase1-checklist.md)
- [Direct purchase process](docs/processes/direct-purchase.md)
- [Auction bidding process](docs/processes/place-bid.md)
- [Auction finalization and winner selection](docs/processes/finalize-auction.md)
- [Phase 2 specifications overview](docs/phase2/README.md)

## Current layout vs. Phase 2 target architecture

### Current repository layout (verified baseline `71f4d3f`)

All local Django apps currently live inside the root `Apps` Python package (`Apps.accounts`, `Apps.catalog`, `Apps.auctions`, `Apps.orders`, `Apps.core`), and project configuration remains in `config/` at the repository root. Django app labels remain unchanged (`accounts`, `catalog`, `auctions`, `orders`, `core`). No `frontend/` application exists yet, so all commands in the sections above remain valid from the repository root until the dedicated monorepo migration task runs.

### Target Phase 2 monorepo architecture (planned, not yet implemented)

Per [ADR-001](docs/adr/ADR-001-monorepo-react-django-architecture.md), the project owner has approved transitioning to a single-repository monorepo while preserving all Django models, app labels, 34 migrations, PostgreSQL integrity constraints, and 47 existing tests:

- **Target layout:** `backend/` (existing Django project) + `frontend/` (new React app) + root documentation, GitHub workflows, and Antigravity Agent Kit (`AGENTS.md`, `GEMINI.md`, Rules, Workflows, Skills).
- **Backend (`backend/`):** Django 6.1.2, PostgreSQL 17, Django Views, Django Forms/ModelForms (server-side validation), `JsonResponse`, Session Cookies, and CSRF protection (**no DRF**). Django Admin keeps its internal `DjangoTemplates` engine.
- **Frontend (`frontend/`):** React, Vite, TypeScript, React Router, Tailwind CSS, shadcn/ui, React Hook Form, Native Fetch API, lightweight React state/hooks, Vitest, React Testing Library, and Playwright (**no Next.js, Redux, Zustand, or TanStack Query**), aligned with Figma and the existing Design System via Figwright MCP.
- **Academic compliance tracking:** Replacing user-facing Django Templates with React is owner-approved (`ADR-001`) and explicitly tracked as an unresolved academic compliance item (`CON-05` in [docs/phase2/04-open-decisions.md](docs/phase2/04-open-decisions.md)) requiring explicit instructor/TA resolution.
- **Workflow:** GitHub Issues and GitHub Projects serve as the task-management source of truth, using feature branches and PRs targeting `main` with human review (no stacked phase branches). Setup and run commands in this README will be updated to `backend/` and `frontend/` in the dedicated monorepo migration PR.

## Shared timestamp model

Import the abstract base with:
```python
from Apps.core.models import TimeStampedModel
```
