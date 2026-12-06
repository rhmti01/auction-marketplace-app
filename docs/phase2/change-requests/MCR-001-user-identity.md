# MCR-001: `accounts.User` Identity Contract & Strategy A Design Record

- **Change Request ID:** `MCR-001`
- **Status:** `APPROVED` (Design Approved on `2026-12-06` by Project Lead `rhmti01` in [04-open-decisions.md](../04-open-decisions.md); implementation deferred to Sprint 1 Backend task `S1-PB01-BE-01` under `model-change-check` + `django-verify`)
- **Target App & Model:** `backend/apps/accounts/models.py` (`accounts.User`)
- **Governance Authority:** [05-database-contract.md](../05-database-contract.md) §6, [04-open-decisions.md](../04-open-decisions.md) (`DEC-01`, `DEC-03`, `DEC-21`, `DEC-22`, `DEC-PWD-01`, `MCR-001`)
- **Baseline Preserved:** `main` (`3896faa` / `4a5d399`), `34` applied migrations (`accounts` `0001`–`0002`), `29` PostgreSQL constraints, `47` baseline tests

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
- **Use forward-only migration `0003`** and **preserve historical migrations `0001` and `0002` untouched**.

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

## 7. Migration `0003` & Historical Migration Preservation Policy

- **Preserve `0001_initial.py` and `0002_alter_user_email.py` untouched:** Never edit, delete, or squash existing migrations.
- **Forward-only Migration `0003` (`accounts/migrations/0003_*.py`):**
  - Aligns `phone_number` field definition (`max_length=11` or `15` with `^[0-9]{11}$` validator, `unique=True`, non-null/required for new records while safely handling any pre-existing Phase 1 superuser record without silent data loss).
  - Adds any `CheckConstraint` / validator metadata approved during `S1-PB01-BE-01` without breaking existing `34` baseline migrations or `29` PostgreSQL constraints.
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
  5. Forward-only migration `0003` applies cleanly on PostgreSQL 17 with `0001`/`0002` untouched, passing `model-change-check` and `django-verify`.
- **Approval Provenance:**
  - Approved by Project Lead **Abolfazl Rahmati (`rhmti01`)** on **`2026-12-06`** in [04-open-decisions.md](../04-open-decisions.md) (`MCR-001`, `DEC-01`, `DEC-03`, `DEC-21`, `DEC-22`, `DEC-PWD-01`).
  - Pending Backend implementation & reciprocal review by **Sana Salimi (`sanichi`)** and **Abolfazl Rahmati (`rhmti01`)** in Sprint 1.
