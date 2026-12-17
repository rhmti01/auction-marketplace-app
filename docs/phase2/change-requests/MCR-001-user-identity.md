# MCR-001: `accounts.User` Identity Contract & Strategy A Design Record

- **Change Request ID:** `MCR-001`
- **Status:** `APPROVED` & **IMPLEMENTED IN SPRINT 1** (Design Approved on `2026-12-06` by Project Lead `rhmti01` in [04-open-decisions.md](../04-open-decisions.md); implemented in `PR #60` [`S1-PB01-MODEL-01`], `PR #62` [`S1-PB01-DB-01`], `PR #63` [`S1-PB01-ADM-01`], and `PR #66` [`S1-PB02-BE-01`])
- **Target App & Model:** `backend/apps/accounts/models.py` (`accounts.User`)
- **Governance Authority:** [05-database-contract.md](../05-database-contract.md) §6, [04-open-decisions.md](../04-open-decisions.md) (`DEC-01`, `DEC-03`, `DEC-21`, `DEC-22`, `DEC-PWD-01`, `MCR-001`)
- **Baseline Preserved & Post-MCR Count:** Phase 1 baseline `main` (`3896faa` / `4a5d399`), `34` historical applied migrations (`accounts` `0001`–`0002`), `29` Phase 1 PostgreSQL constraints, `47` baseline tests preserved untouched; `MCR-001` forward delivery (`PR #60` `0003` + `PR #62` `0004`) brings codebase totals to **`36` migrations** (`accounts` `0001`–`0004`) and **`31` domain PostgreSQL constraints** (`+2` on `accounts_user`).

> **Scope Notice:** This document is a **formal design and schema-change record**. It does **not** implement model, form, backend, or migration changes in Stage 2.

---

## 1. Original Schema Problem

In the Phase 1 baseline ([backend/apps/accounts/models.py](../../../backend/apps/accounts/models.py)):
1. `accounts.User` inherits `AbstractUser` with `USERNAME_FIELD = "username"`, requiring a user-facing `username` during registration, login, and `createsuperuser`.
2. `email` is unique (`0002_alter_user_email.py`), but lacks an enforced trim + lowercase normalization contract (`DEC-21`).
3. `phone_number` is `CharField(max_length=15, blank=True, null=True, unique=True)`, allowing optional/blank values and inconsistent formats rather than the approved required 11-digit ASCII mobile contract (`DEC-22`).
4. `first_name` and `last_name` are optional in default `AbstractUser`, whereas the approved product identity contract requires both to be mandatory and non-empty (`DEC-03`).

---

## 2. Approved Strategy A

Project Lead (`rhmti01`) approved **Strategy A**:
- **Retain `django.contrib.auth.models.AbstractUser`** as the base class for `accounts.User`.
- **Set `USERNAME_FIELD = "email"`** and `REQUIRED_FIELDS = ["first_name", "last_name", "phone_number"]`.
- **Auto-generate internal-only `username`** in a custom `UserManager` (`CustomUserManager`) so `AbstractUser`'s database column remains populated and unique without user-facing exposure.
- **Authenticate via `EmailOrPhoneBackend`**, accepting a single `identifier` (trimmed/lowercased `email` or 11-digit ASCII `phone_number`).
- **Preserve Django `Groups`, `Permissions`, and all existing ForeignKey relationships** (`Product.seller`, `Bid.bidder`, `Order.buyer`).
- **Use forward-only migrations** (`0003` in design record; delivered sequentially in Sprint 1 as `0003_alter_user_managers.py` [`PR #60`] and `0004_user_check_user_phone_number_format_and_more.py` [`PR #62`]) and **preserve historical migrations `0001` and `0002` untouched**.

---

## 3. Technical Rationale

1. **Zero Destructive Migration Risk:** Retaining `AbstractUser` preserves the `accounts_user` table structure, `PermissionsMixin`, `Groups`, `user_permissions`, and all foreign keys across `catalog`, `auctions`, and `orders` without rewriting `0001_initial.py` or `0002_alter_user_email.py`.
2. **Product Alignment:** Eliminates user-facing `username` across registration, login, profile views, and API payloads while satisfying Django's internal `AbstractUser` invariants.
3. **Clean Authentication Separation:** Isolating email-or-phone lookup inside `EmailOrPhoneBackend` keeps authentication deterministic, case-insensitive for email, and non-leaking on failures.

---

## 4. Approved User Identity Contract

| Field | Registration (`OP-ACC-02`) | Profile Read (`OP-ACC-05`) | Profile Update (`OP-ACC-06`) | Persistence / Validation Rule |
|---|---|---|---|---|
| `first_name` | **Required**, non-empty | Returned | **Required**, non-empty (editable) | Trimmed non-empty string (`max_length=150`) |
| `last_name` | **Required**, non-empty | Returned | **Required**, non-empty (editable) | Trimmed non-empty string (`max_length=150`) |
| `email` | **Required**, unique | Returned | **Read-only** (not editable until verification) | Trimmed & lowercased (`DEC-21`) before uniqueness check & save |
| `phone_number` | **Required**, unique | Returned | **Read-only** (not editable until verification) | Exact 11 ASCII digits `^[0-9]{11}$` (`DEC-22`); reject whitespace, non-ASCII digits, letters, invalid lengths; no country-code normalization |
| `password` | **Required** | Never returned | Separate `OP-ACC-07` (`DEC-04`) | Validated by all 4 existing Django `AUTH_PASSWORD_VALIDATORS` (`DEC-PWD-01`); extra custom complexity rules remain `DEFERRED` |
| `password_confirmation` | **Required** | Never returned | Separate `OP-ACC-07` (`DEC-04`) | Validated against `password`; **never persisted** |
| `username` | **Prohibited / Not exposed** | **Never returned** | **Prohibited / Not exposed** | Auto-generated internal-only value in `CustomUserManager` |

---

## 5. Internal `username` Restrictions

- `username` must **never** appear in:
  - Public registration, login, profile, or password-change Django Forms.
  - OpenAPI 3.1 request or response schemas (`docs/contracts/openapi.yaml`).
  - Frontend React Hook Form fields, UI labels, or error messages.
  - Public `JsonResponse` payloads (`SafeUser`, seller/buyer/bidder summaries) or error envelopes.
  - User-facing Django Admin creation/change forms (Admin staff management uses `email`, `phone_number`, `first_name`, `last_name`).
- `User.__str__()` should return `self.email` (or safe non-username representation) rather than exposing the auto-generated internal `username`.

---

## 6. `CustomUserManager` & `EmailOrPhoneBackend` Requirements

1. **`CustomUserManager` (inherits `BaseUserManager` / `UserManager`):**
   - `create_user(email, phone_number, first_name, last_name, password=None, **extra_fields)`:
     - Normalizes `email` (trim + lowercase) and validates required `email`, `phone_number`, `first_name`, `last_name`.
     - Auto-generates a unique internal `username` (e.g., deterministic/UUID-backed internal token within `max_length=150`) if not supplied internally.
     - Sets `is_staff=False`, `is_superuser=False` by default, hashes password via `set_password()`.
   - `create_superuser(email, phone_number, first_name, last_name, password=None, **extra_fields)`:
     - Sets `is_staff=True`, `is_superuser=True`, `is_active=True` cleanly with auto-generated internal `username`.
2. **`EmailOrPhoneBackend` (configured in `AUTHENTICATION_BACKENDS`):**
   - Accepts `identifier` (or `username` kwarg mapped from `identifier` for Django auth compatibility) and `password`.
   - If `identifier` contains `@` (or matches email normalization), trims and lowercases it and queries `User.objects.get(email__iexact=...)` / normalized `email`.
   - Otherwise, if `identifier` matches `^[0-9]{11}$`, queries `User.objects.get(phone_number=identifier)`.
   - Verifies `user.check_password(password)` and `user_can_authenticate(user)` (`is_active=True`), returning `None` neutrally on any mismatch without leaking account existence.

---

## 7. Forward-Only Migrations (`0003` & `0004`) & Historical Migration Preservation Policy

- **Preserve `0001_initial.py` and `0002_alter_user_email.py` untouched:** Never edit, delete, or squash existing migrations.
- **Forward-only Migrations (`accounts/migrations/0003_*.py` & `0004_*.py` — Implementation Reconciliation):** While the Stage 2 design predicted a single `0003` migration, Sprint 1 separated `S1-PB01-MODEL-01` (`PR #60`) and `S1-PB01-DB-01` (`PR #62`), producing two sequential forward-only migrations while preserving `0001_initial.py` and `0002_alter_user_email.py` untouched:
  - **`0003_alter_user_managers.py` (`PR #60` / `S1-PB01-MODEL-01`):** `-- (no-op)` SQL DDL registering `CustomUserManager`; model validation enforces required 11-digit ASCII `phone_number` (`^[0-9]{11}$`), normalized unique `email`, and mandatory `first_name`/`last_name` for new records.
  - **`0004_user_check_user_phone_number_format_and_more.py` (`PR #62` / `S1-PB01-DB-01`):** Adds PostgreSQL `CheckConstraint`s `check_user_phone_number_format` (`Q(phone_number__isnull=True) | Q(phone_number__regex=r"^[0-9]{11}$")`, safely preserving pre-existing Phase 1 `NULL` records without silent data loss) and `check_user_email_normalized` (`Q(email=Lower("email"))`), leaving all `34` baseline migrations and `29` existing constraints intact (bringing codebase totals to `36` migrations and `31` domain constraints).
  - Must pass `python manage.py makemigrations --check --dry-run`, `migrate --noinput`, and `model-change-check`.

---

## 8. Django Admin & Existing Test Compatibility

- **Django Admin (`CustomUserAdmin` in `backend/apps/accounts/admin.py`):**
  - Update `ordering`, `list_display`, `search_fields`, `fieldsets`, and `add_fieldsets` to use `email`, `phone_number`, `first_name`, and `last_name` instead of requiring user-facing `username` input.
  - Preserve `DjangoTemplates` for `/admin/` and existing `Groups` / `user_permissions` administration.
- **Existing `47` Baseline Tests (`backend/apps/accounts/tests.py`, `apps/core/test_*.py`, etc.):**
  - Update test user factories that previously passed `username` without `first_name`/`last_name`/`phone_number` only as authorized in `S1-PB01-BE-01`, while preserving all domain constraint assertions across `catalog`, `auctions`, `orders`, and `core`.

---

## 9. Acceptance Criteria & Approval Provenance

- **Acceptance Criteria:**
  1. `accounts.User` uses `USERNAME_FIELD = "email"` with auto-generated internal `username` via `CustomUserManager`.
  2. Registration requires `first_name`, `last_name`, normalized unique `email`, unique 11-digit ASCII `phone_number` (`^[0-9]{11}$`), `password`, and `password_confirmation` (never stored).
  3. Login authenticates via `EmailOrPhoneBackend` using `identifier` (email or 11-digit phone) + `password`.
  4. Internal `username` never appears in public API payloads, forms, or UI.
  5. Forward-only migrations `0003_alter_user_managers.py` (`PR #60`) and `0004_user_check_user_phone_number_format_and_more.py` (`PR #62`) apply cleanly on PostgreSQL 17 with `0001`/`0002` untouched, passing `model-change-check` and `django-verify` (`84` tests passing on `test_auction_marketplace_db`; local dev DB `auction_marketplace_db` requires explicit migration authorization before applying `0003`/`0004`).
- **Approval Provenance:**
  - Approved by Project Lead **Abolfazl Rahmati (`rhmti01`)** on **`2026-12-06`** in [04-open-decisions.md](../04-open-decisions.md) (`MCR-001`, `DEC-01`, `DEC-03`, `DEC-21`, `DEC-22`, `DEC-PWD-01`).
  - Implemented and independently reviewed across `PR #60` (`rhmti01`), `PR #62` (`rhmti01`), `PR #63` (`rhmti01`), and `PR #66` (`rhmti01`) by **Sana Salimi (`sanichi`)** and **Abolfazl Rahmati (`rhmti01`)** in Sprint 1.
