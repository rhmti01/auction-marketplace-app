## Linked GitHub Issue & Task Metadata

- **GitHub Issue:** `Closes #<issue-number>` *(only when ALL AC of that Sub-issue pass; use `Related #<issue-number>` / `Part of #<pb-issue>` for partial work or Parent PB)*
- **Task ID:** `S<sprint>-PB<nn>-<WS>-<seq>` *(e.g. `S1-PB01-BE-01`)*
- **Tested By (Independent PR Reviewer):** `rhmti01 | sanichi` *(`IMPLEMENTER != INDEPENDENT TESTER`)*
- **Feature / Page IDs:** `...` *(or `Governance / CI`)*
- **Business Rule IDs (`BR-*` / `INT-*`):** `...`
- **Owner Scope:** `backend | frontend | shared-contract | governance`
- **Branch Model:** Single feature/chore branch off `main` (no stacked phase branches)

## Summary of Changes

- <!-- Concise summary of changes and exact modified files -->

---

## Mandatory Governance & Technical Checklists

### 1. Issue Scope, Decisions & Academic Compliance
- [ ] **Linked Issue & Scope:** PR links to a GitHub Issue, matches `Task-ID` / `Feature-IDs`, and changes only files within `Allowed-Files`. Any scope expansion is explicitly authorized and documented.
- [ ] **Decision Clearance:** Reviewed both authoritative decision registers:
  - `docs/phase2/04-open-decisions.md` for project `DEC-*`, `AUD-*`, and `CON-*`.
  - `docs/engineering/agent-system/decision-register.md` for `DEC-AG-*`.
  No implementation depends on an `OPEN`, `PROPOSED`, or otherwise unapproved decision. Any decision resolved by this PR has explicit Project Lead approval recorded before implementation.
- [ ] **`CON-05` Academic Compliance:** Preserved Django Admin (`DjangoTemplates`), preserved course baseline requirements, and did **not** claim or present `CON-05` as approved by the course Instructor/TA without explicit documentation.

### 2. Approved Stack & Excluded Dependencies (`ADR-001`)
- [ ] **Backend Exclusions:** No Django REST Framework (`DRF`) added; Django Views + Django Forms/ModelForms + `JsonResponse` + Session/CSRF only; **PostgreSQL only (no SQLite fallback)**.
- [ ] **Frontend Exclusions (`frontend/`):** No `Next.js`, `Redux`, `Zustand`, or `TanStack Query`; React/Vite/TypeScript/React Router/Tailwind/shadcn/RHF/Native Fetch only.

### 3. Database & Migration Integrity (`05-database-contract.md`)
- [ ] Phase 1 domain models and all **34 applied migrations** remain unchanged (`Database-Impact: NONE`), **OR** an approved **Model Change Request** (`05-database-contract.md` §6) is linked and forward-only migrations were verified without `--fake`, `flush`, `reset_db`, or squashing.

### 4. Security & Authorization Review
- [ ] Server-authoritative identity (`request.user`), ownership checks (`seller`/`buyer`/`bidder`), server clock (`timezone.now()`), and server-derived `Order.amount` / `Auction.finalized_at` enforced (where code is touched).
- [ ] Session Cookie + CSRF protections preserved for unsafe state-changing requests (and JSON auth/CSRF errors return JSON, not HTML redirects, for API endpoints).
- [ ] Zero secrets, `.env` files, private keys, or real/un-sanitized database dumps committed.

---

## Observed Verification Evidence

> Record only directly executed commands and observed outputs. Never fabricate or extrapolate results.

**Environment:**
- Python: 3.14
- Database: PostgreSQL 17

**Executed Commands:**

```text
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py showmigrations
python manage.py migrate --noinput
python manage.py test --verbosity 2
```

**Observed Results:**

- Django Check:
- Migration Consistency:
- Migration Status:
- Database Migration:
- Test Results:

**Backend CI (`PostgreSQL Backend Checks`):**

- Status: Pending / Passed
- Run URL:

**Additional Verification:**

- N/A or observed command output
