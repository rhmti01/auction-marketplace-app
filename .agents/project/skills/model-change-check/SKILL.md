---
name: model-change-check
description: >-
  Enforce docs/phase2/05-database-contract.md §6 Model Change Request governance, protect the 34 baseline applied migrations and 29 PostgreSQL constraints, validate forward-only migration safety, and block unauthorized model or schema edits.
---

# Model & Migration Change Check (`model-change-check`)

## 1. Identity and Description
- **Canonical Skill ID:** `model-change-check`
- **Layer:** Project Profile (`profile.yaml:verification_entrypoints.schema`)
- **Governance & Lifecycle Links:** Grounded in [05-database-contract.md](../../../../docs/phase2/05-database-contract.md), [database-integrity.md](../../rules/database-integrity.md), [schema-change-lifecycle.md](../../../base/workflow-specs/schema-change-lifecycle.md), and [contract-change.yml](../../../../.github/ISSUE_TEMPLATE/contract-change.yml); delegates runtime suite execution to [django-verify](../django-verify/SKILL.md).

## 2. Purpose and Invocation Conditions
Protect Phase 1 PostgreSQL schema integrity while governing strictly authorized forward-only schema evolution.
Invoke whenever:
- Inspecting or proposing any change to `backend/apps/*/models.py`, `backend/apps/*/migrations/*.py`, DB constraints, or `docs/phase2/05-database-contract.md`,
- Auditing `Database-Impact` containment during [pre-task-gate](../../../base/skills/pre-task-gate/SKILL.md) or [pr-preflight](../../../base/skills/pr-preflight/SKILL.md),
- Executing or reviewing an approved Model Change Request (`05-database-contract.md` §6).

## 3. Required Inputs
- Diff or proposed change touching `models.py` or `migrations/` (plus `Database-Impact` field from the assigned task).
- Referenced Model Change Request (`.github/ISSUE_TEMPLATE/contract-change.yml` or tracked issue comment) including FR/PB/BR justification, backward compatibility, legacy-row impact, admin/test/`docs/data-model.md` updates, rollback plan, and dual human approval.
- Relevant `04-open-decisions.md` IDs (`DEC-13, 20, 21, 22, 23, 24, 30, AUD-06`).

## 4. Preconditions
- Verify `git diff` across `backend/apps/*/migrations/` before proposing or applying edits.
- Never execute destructive DB commands or edit any of the `34` historical applied migrations (`accounts`: 2, `catalog`: 5, `auctions`: 5, `orders`: 4, plus 18 Django built-in migrations).

## 5. Execution Procedure
1. **Enforce Default `Database-Impact: NONE` Gate:** If the active task is a normal feature or bugfix (`Database-Impact: NONE`), confirm zero deltas in `models.py` and `migrations/`. Stop with `SCOPE_VIOLATION` if schema changes were made or are needed without an approved Model Change Request.
2. **Validate Model Change Request Completeness (`05-database-contract.md` §6):** Confirm documented rationale, backward compatibility, existing data impact, migration strategy, admin impact, test impact, `docs/data-model.md` update scope, rollback plan, closed `04-open-decisions.md` dependencies, and explicit approval from both Project Lead (`rhmti01`) and Backend Owner (`Sana Salimi`).
3. **Verify Schema Boundary Exclusions:** Confirm the change does **not** add redundant `Auction.highest_bid`, separate `UserRole` tables, out-of-scope `Payment`/`Delivery`/`InventoryQuantity`/`Complaint` tables, SQLite fallbacks, or weaken existing `29` domain PostgreSQL constraints / `PROTECT` / `OneToOne` guards.
4. **Verify Historical Migration Immutability:** Compare existing migration filenames and contents against `HEAD`/`main` to verify zero historical migrations were deleted, edited, renumbered, or squashed.
5. **Inspect Forward Migration & Generated SQL:** When a new forward migration is created for an approved request, inspect `<venv-python> manage.py sqlmigrate <app> <migration_name>` from `backend/` to verify safe DDL, defaults, and lock impact, and ensure `LegacyMigrationTests` and `OrderIntegrityMigrationTests` (`backend/apps/core/test_migrations.py`) remain green.
6. **Run Backend Verification Suite:** Delegate to [django-verify](../django-verify/SKILL.md) to verify `check`, `makemigrations --check --dry-run`, `showmigrations --plan`, and `test --keepdb --verbosity 2` against PostgreSQL.

## 6. Expected Outputs
- Schema integrity verdict (`PASS | BLOCKED | SCOPE_VIOLATION | DATA_RISK | FAILED`) detailing:
  - `Model Change Request` approval status and checked `DEC-*` / `AUD-06` IDs,
  - Verification that all `34` applied baseline migrations and `29` constraints remain intact,
  - Forward migration file paths + `sqlmigrate` inspection summary (or `NONE` if `Database-Impact: NONE`),
  - Post-final-edit outputs from `django-verify`.

## 7. Stop and Escalation Conditions
- Emit `SCOPE_VIOLATION` immediately if `models.py` or `migrations/` are edited without an approved Model Change Request.
- Emit `BLOCKED_BY_DECISION: <DEC-ID>` if schema behavior relies on open `DEC-*` or `AUD-06`.
- Emit `DATA_RISK` if any historical migration is altered/deleted/squashed, unsafe destructive DDL appears, or `--fake`/`flush`/`reset_db` is attempted. Escalate to Project Lead (`rhmti01`) and Backend Owner (`Sana Salimi`).

## 8. Security Boundaries
- Never delete existing records silently to force a migration (`05-database-contract.md` `DB-G06`).
- Never relax `CheckConstraint`, `PROTECT`, or `Model.clean()` checks to mask test failures.
- This skill enforces verification and blocks unapproved changes; it never authorizes or approves a Model Change Request on behalf of human owners.

## 9. Verification Requirements
- `git diff` confirms `0` changes to historical baseline migration files.
- Inside `backend/`, `<venv-python> manage.py makemigrations --check --dry-run` exits `0` (`No changes detected`), `sqlmigrate` output is reviewed for any new forward migration, and `django-verify` full PostgreSQL test suite passes post-final-edit.
