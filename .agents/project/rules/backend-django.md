---
trigger: glob
globs: "backend/**/*.py, backend/requirements.txt, backend/.env.example"
---

# Project Rule: Backend Django & PostgreSQL (`backend-django`)

- **Identity & Purpose:** Layer 2 Project Rule governing backend application changes for `auction-marketplace-app` under `.agents/project/profile.yaml` and `ADR-001`. Detailed execution flows and review formats reside in `components.workflow_specs` and `components.roles`.
- **Applicability & Priority:** Active for all edits or reviews matching `backend/**/*.py`, `backend/requirements.txt`, or `backend/.env.example`. Subordinate to Core Hard Invariants (`security-boundaries.md`), `04-open-decisions.md`, `database-integrity.md`, and `api-contracts-and-auth.md`.

## Deterministic Enforcement Conditions
1. **Execution Context & Engine:** Run backend commands strictly from `backend/` using `backend/.venv/` against PostgreSQL (`test_auction_marketplace_db` for tests; `DEC-34`, `CON-01`).
2. **Dependency & Import Hygiene:** Import local modules via `apps.<app>` (`accounts`, `catalog`, `auctions`, `orders`, `core`). Any `backend/requirements.txt` addition requires explicit human approval and `0` matches in `profile.yaml:forbidden_dependencies.backend`.
3. **Stage & App Isolation:** Respect `profile.yaml:workflow_order` (`accounts -> catalog -> orders -> auctions`) and single-issue `Allowed-Files` bounds.

## Allowed & Forbidden Behaviors
- **Allowed:** Django Views, Django Forms/`ModelForms`, `JsonResponse` handlers, and domain service helpers using `transaction.atomic()`, `select_for_update()`, `full_clean()`, `request.user`, `timezone.now()`, and server-derived amounts/timestamps; preserving all `47` baseline tests while adding positive/negative/concurrency tests; preserving `DjangoTemplates` exclusively for `/admin/`.
- **Forbidden:** Adding Django REST Framework (`djangorestframework`) or SQLite fallbacks (`sqlite3`); reading/printing/committing `backend/.env`; modifying `backend/config/settings.py` or `urls.py` outside approved `Allowed-Files`; client-supplied ownership, price, buyer/seller/bidder, or `finalized_at`; raw ORM saves that bypass `Model.clean()` invariants; building storefront `DjangoTemplates` views or misrepresenting `CON-05` as instructor-approved; pulling Phase 3/4 scope (`CON-02` email verification, unapproved managers/logging, payment/shipping/wallet models) into Phase 2; cross-app edits without approved integration scope.

## Conflict Resolution, Stop Conditions & Sources
- **Conflict Resolution:** `security-boundaries.md` > `04-open-decisions.md` > `database-integrity.md` & `api-contracts-and-auth.md` > `backend-django.md`. When prose docs conflict with existing `backend/` code or applied schema state, actual source code + PostgreSQL baseline establish current reality; halt and report discrepancies rather than guessing.
- **Stop Conditions & Escalation:** Emit `BLOCKED_BY_DECISION: <ID>` on open `DEC-*`/`AUD-06`, `BLOCKED_BY_DEPENDENCY` on incomplete upstream gates, `BASELINE_MISMATCH` on code/doc drift, `SCOPE_VIOLATION` on out-of-scope/prohibited packages, `UNVERIFIED_RESULT` if PostgreSQL checks cannot run, or `DATA_RISK` on unsafe DB commands. Escalate to Backend Owner (`Sana Salimi`) and Project Lead (`rhmti01`).
- **Authoritative Sources:** `.agents/project/profile.yaml`, `docs/adr/ADR-001-monorepo-react-django-architecture.md`, `docs/phase2/02-business-rules.md`, `03-roles-permissions.md`, `04-open-decisions.md`, `05-database-contract.md`, `10-cross-app-contracts.md`, `15-implementation-roadmap.md`, `16-agent-execution-rules.md`.
