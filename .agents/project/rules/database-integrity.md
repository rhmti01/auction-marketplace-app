---
trigger: glob
globs: "backend/apps/*/models.py, backend/apps/*/migrations/*.py, docs/phase2/05-database-contract.md"
---

# Project Rule: Database & Migration Integrity (`database-integrity`)

- **Identity & Purpose:** Layer 2 Project Rule protecting the frozen Phase 1 PostgreSQL schema baseline (`34` applied migrations, `29` domain PostgreSQL constraints, `6` concrete models: `accounts.User`, `catalog.Category`, `catalog.Product`, `auctions.Auction`, `auctions.Bid`, `orders.Order`, plus abstract `core.TimeStampedModel`). Schema execution stages live in `components.workflow_specs/schema-change-lifecycle.md`.
- **Applicability & Priority:** Active on all reads, reviews, or edits touching `backend/apps/*/models.py`, `backend/apps/*/migrations/*.py`, or `docs/phase2/05-database-contract.md`. Subordinate to Core Hard Invariants (`security-boundaries.md`) and `04-open-decisions.md`; supersedes default feature coding rules whenever persistent schema is affected.

## Deterministic Enforcement Conditions
1. **Default Schema Freeze:** All normal Phase 2 feature and bugfix tasks carry `Database-Impact: NONE` and must leave models, DB constraints, and all `34` migrations untouched.
2. **Model Change Request Gate:** Any edit to `models.py` or `migrations/` requires an approved formal `Model Change Request` (`05-database-contract.md` §6), closed dependent `DEC-*` gates, and explicit dual human approval (`Allowed-Files` naming target model/migration files).
3. **Zero-Drift Check:** Safe read-only checks (`manage.py check`, `manage.py makemigrations --check --dry-run`, `manage.py showmigrations`, `manage.py test --keepdb`) must show `0` pending model drift on PostgreSQL before and after authorized schema edits.

## Allowed & Forbidden Behaviors
- **Allowed:** Read-only schema/constraint/migration inspection; forward-only new migrations backed by an approved `Model Change Request`, migration SQL (`sqlmigrate`) inspection, clean PostgreSQL test migration verification, constraint-failure tests, and preservation of all `47+` tests (`DB-G08` concurrency proofs in Phase 2).
- **Forbidden:** Mutating `models.py` or generating migrations without an approved `Model Change Request`; modifying, deleting, reordering, or squashing any of the `34` applied baseline migrations; running `--fake`, `flush`, `sqlflush`, `reset_db`, `dropdb`, or SQLite fallbacks; removing DB `CheckConstraint`/`PROTECT`/`OneToOne` guards to silence test errors; adding redundant `Auction.highest_bid`, separate `UserRole` tables, or unapproved `Payment`/`Delivery`/`InventoryQuantity`/`Complaint` tables; treating `Product.is_available=False` as sold without checking `Order` and `Auction.finalized_at`.

## Conflict Resolution, Stop Conditions & Sources
- **Conflict Resolution:** `security-boundaries.md` > `04-open-decisions.md` > approved `Model Change Request` > `05-database-contract.md` + actual `backend/apps/*/models.py` baseline > feature/UI convenience requests. Actual source code governs current schema facts; target changes require human approval.
- **Stop Conditions & Escalation:** Emit `SCOPE_VIOLATION` if no approved `Model Change Request` exists; emit `BLOCKED_BY_DECISION: <ID>` if schema design relies on open decisions (`DEC-13, 20, 21, 22, 23, 24, 30, AUD-06`); emit `BASELINE_MISMATCH` on unapproved model drift; emit `DATA_RISK` on destructive DDL or data loss. Escalate to Project Lead (`rhmti01`) and Backend Owner (`Sana Salimi`) for mandatory dual review.
- **Authoritative Sources:** `.agents/project/profile.yaml`, `docs/phase2/05-database-contract.md`, `docs/data-model.md`, `docs/phase2/04-open-decisions.md` (`CON-01`, `DEC-34`), `docs/phase2/16-agent-execution-rules.md`, `components.workflow_specs/schema-change-lifecycle.md`.
