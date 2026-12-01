---
name: django-verify
description: >-
  Run verified Django and PostgreSQL baseline checks inside backend/ matching .github/workflows/backend-ci.yml: ADR-001 engine/DRF guard, system check, missing-migration check, applied migration plan inspection, and PostgreSQL test suite execution.
---

# Django PostgreSQL Verification (`django-verify`)

## 1. Identity and Description
- **Canonical Skill ID:** `django-verify`
- **Layer:** Project Profile (`profile.yaml:verification_entrypoints.backend`)
- **Governance & Script Links:** Bound by [backend-django.md](../../rules/backend-django.md), [database-integrity.md](../../rules/database-integrity.md), [backend-ci.yml](../../../../.github/workflows/backend-ci.yml), and [ADR-001](../../../../docs/adr/ADR-001-monorepo-react-django-architecture.md); uses read-only guard [check_adr001_backend.py](./scripts/check_adr001_backend.py).

## 2. Purpose and Invocation Conditions
Provide deterministic, non-destructive verification of the Django + PostgreSQL backend after changes or during technical review (`code-reviewer`).
Invoke whenever:
- Backend code, Django settings/urls, requirements, or tests are added, reviewed, or modified,
- Checking migration drift or confirming baseline `47+` tests on PostgreSQL `test_auction_marketplace_db` (never SQLite),
- Collecting observed backend check evidence prior to running [pr-preflight](../../../base/skills/pr-preflight/SKILL.md).

## 3. Required Inputs
- Target scope (full `backend/` suite or targeted `apps.<app>` verification followed by full regression run before PR).
- Working PostgreSQL instance reachable via `backend/.env` (development) or CI environment variables (`POSTGRES_*`, `DJANGO_SECRET_KEY`).
- Python runtime inside `backend/.venv/` (`backend\.venv\Scripts\python.exe` on Windows, `backend/.venv/bin/python` or configured CI `python` on Linux).

## 4. Preconditions
- Never read, echo, or commit `backend/.env` values; Django loads settings cleanly via `python-dotenv` inside `backend/config/settings.py`.
- All Django commands execute with `backend/` as working directory (`DEC-34`).
- Do not modify `models.py` or `migrations/` unless cleared by [model-change-check](../model-change-check/SKILL.md).

## 5. Execution Procedure
1. **Change Into `backend/`:** Set working directory to `backend/` (`cd backend`). Select `backend/.venv` Python interpreter.
2. **Verify ADR-001 Stack Compliance:** Run `<venv-python> ../.agents/project/skills/django-verify/scripts/check_adr001_backend.py --backend-dir .` (and optionally run `.agents/base/scripts/forbidden_stack_scan.py` via a PyYAML-enabled Python). Confirm `django.db.backends.postgresql`, absence of `rest_framework`, and `DjangoTemplates` intact for `/admin/`.
3. **Run Django System Check:** Execute `<venv-python> manage.py check` and verify `0 issues (0 silenced)`.
4. **Verify Zero Pending Model Drift:** Execute `<venv-python> manage.py makemigrations --check --dry-run` and verify `No changes detected` (exit `0`). If unapproved model drift appears, stop immediately and invoke [model-change-check](../model-change-check/SKILL.md).
5. **Verify Applied Migrations (`34+` baseline):** Execute `<venv-python> manage.py showmigrations --plan` (non-mutating) and confirm baseline migrations remain intact.
6. **Execute PostgreSQL Test Suite:** Run `<venv-python> manage.py test --keepdb --verbosity 2` (or full test run on fresh CI database matching `.github/workflows/backend-ci.yml`). Confirm exit `0`, zero skipped/weakened baseline tests, and all `47+` tests passing.

## 6. Expected Outputs
- Observed post-final-edit command evidence table recording exact command strings, exit codes, migration drift status, and test counts (`Ran N tests ... OK`).
- Explicit note on test database target (`PostgreSQL` / `test_auction_marketplace_db`) and any environment-missing `NOT VERIFIED` blockers if PostgreSQL is unreachable.

## 7. Stop and Escalation Conditions
- Stop immediately (`DATA_RISK`) if prompted to run `flush`, `sqlflush`, `reset_db`, `dropdb`, `--fake`, or SQLite fallback tests.
- Stop with `BASELINE_MISMATCH` if `makemigrations --check --dry-run` fails unexpectedly on unmodified code or baseline tests `< 47`.
- Return `UNVERIFIED_RESULT` if PostgreSQL service or `backend/.venv` is unavailable; never infer `PASS` from reading code or running static syntax checks alone. Escalate environment/baseline failures to Backend Owner (`Sana Salimi`) and Project Lead (`rhmti01`).

## 8. Security Boundaries
- Never read or print `backend/.env` or database credentials during check setup.
- Never run `migrate`, `makemigrations` (without `--check --dry-run`), or `createsuperuser` implicitly inside verification unless explicitly executing an approved local setup/migration task.
- Never weaken assertions, skip failing tests, or switch engines to SQLite to pass a failing check.

## 9. Verification Requirements
- All commands (`check_adr001_backend.py`, `manage.py check`, `manage.py makemigrations --check --dry-run`, `manage.py test --keepdb`) must run *after the final backend edit* and exit `0`.
- When running PR preflight, pass these observed outputs directly into [pr-preflight](../../../base/skills/pr-preflight/SKILL.md).
