# Open Questions, Contract Blockers & Decision Proposals

> **Governance Invariant (`AGENTS.md`, `04-open-decisions.md`, `16-agent-execution-rules.md`):** Zero open decisions or unconfirmed assignments are resolved silently here. Any implementation task referencing an `OPEN` ID below **fails Definition of Ready (`BLOCKED`)** until explicit Project Lead sign-off (`rhmti01`, or Instructor/TA for `CON-05`) is recorded.

---

## 1. Critical Pre-Sprint & Governance Blockers

| ID | Category | Issue & Repository Evidence | Required Project Lead Decision | Scope Blocked |
|---|---|---|---|---|
| **OQ-TEAM-01** *(**CLOSED** — `01A`/`01B`/`01C` Resolved `2026-12-06`)* | **Team Ownership, GitHub Handle & Cross-Testing** | **Resolved (`2026-12-06`, `rhmti01`):**<br>1. **`OQ-TEAM-01A` (`CLOSED`):** **Sana Salimi** is **Backend DRI**.<br>2. **`OQ-TEAM-01B` (`CLOSED`):** GitHub username **`sanichi`** is explicitly confirmed by Project Lead.<br>3. **`OQ-TEAM-01C` (`CLOSED`):** Two-person reciprocal Cross-Testing (`IMPLEMENTER != INDEPENDENT TESTER`) approved (`rhmti01` <-> `sanichi`). Zero external or `TBD` testers.<br>*Note:* Legacy `TBD` rows in `task-register.csv` and `sprints/sprint-01..04.md` are flagged for Stage 3 Sprint Planning remediation. | **Resolved (`CLOSED`).** Apply `rhmti01` <-> `sanichi` reciprocal assignment when remediating Sprint plans in Stage 3 and creating GitHub Issues. | Unblocked for Stage 2–3 planning |
| **DEC-36** *(**APPROVED**)* | **Contract Format SSoT** | Approved by Project Lead: **Static OpenAPI 3.1** paired with [10-cross-app-contracts.md](../phase2/10-cross-app-contracts.md) (`C1`–`C4`, `ORD-07`) is the canonical Layer 2 HTTP SSoT (zero DRF/runtime deps). Minimal valid OpenAPI 3.1.0 scaffold created at [docs/contracts/openapi.yaml](../contracts/openapi.yaml) (`paths: {}`). | **Resolved (`APPROVED`).** Populate endpoints only inside `S1-PB01-INT-01`..`S4-PB14-INT-01` as each Sprint's `DEC-*` gates close ([sprint-01-decision-brief.md](sprint-01-decision-brief.md)). | Unblocked on format; endpoints wait on Sprint `DEC-*` gates |
| **DEC-37** *(**APPROVED** `2026-12-06`)* | **Issue Template & Single-DRI Sync** | Existing `.github/ISSUE_TEMPLATE/feature-task.yml` uses `P2-<APP>-<NNN>` IDs and lacks Parent PB, Single DRI, `OP-*` contract IDs, `Dependencies`, `Provisional Estimate`, and explicit DoR checklist. | **Resolved (`APPROVED`, `rhmti01`):** Update `.github/ISSUE_TEMPLATE/*.yml` in the GitHub governance stage before bulk-creating Parent PB Issues & Child Task Issues. | GitHub Issue rollout ([github-workflow-governance.md](github-workflow-governance.md)) |
| **OQ-PM-01** | **Sprint 2 ↔ 3 Coupling** | `PB06` ("direct-sale or auction method"), `PB07`, `PB09` live in Sprint 2; `PB11` (*Auction Setup*, `FR-10`, `C1` atomic `Product+Auction`) lives in Sprint 3. `Product(AUCTION)` without `Auction` violates `BR-22`. | Confirm staged `C1` execution: Sprint 2 ships `DIRECT` end-to-end + `AUCTION` hooks (`rejecting orphan AUCTION saves`), and Sprint 3 `S3-PB11-*` activates `C1` atomic save & `AUC-P01`. | `S2-PB06-BE-01`, `S2-PB06-FE-01`, `S3-PB11-BE-01` |
| **OQ-PM-02** | **G09-T03.pdf & M2.02 Gate** | `G09-T03.pdf` is external to the repo. For Agent Kit M2.02, MSYS `PyYAML 6.0.4` executed real `yaml.safe_load()`, duplicate-key, schema, and path validation on `MANIFEST.yaml` and `profile.yaml` (`PASS`). Live host tool introspection (`agy -p --output-format stream-json`) remains `NOT VERIFIED` (`Eligibility check failed:`) and is deferred to M2.06 Runtime Adapter gate (`tools:` allowlists). | Confirm `PB01`–`PB16` match external `G09-T03.pdf`; run live host tool introspection cleanly when executing M2.06. | External baseline verification; M2.06 Runtime Adapter gate |
| **OQ-ACAD-01 (`CON-05`)** | **Academic Compliance** | Course instructions require Django Templates in Phase 2/4, whereas `ADR-001` uses React SPA (`frontend/`) with `DjangoTemplates` retained only for `/admin/`. | Pursue explicit Instructor/TA approval prior to academic grading; never misrepresent React as auto-satisfying Django Templates. | Academic Phase 2 sign-off (`GATE-PHASE2`) |

---

## 2. Project Decisions (`04-open-decisions.md`: `34` `OPEN` `DEC-*` + `AUD-06`) Mapped by Sprint Blocker Gate

### Batch 1 — Sprint 1 HTTP & Accounts Decisions (**APPROVED `2026-12-06` by `rhmti01`**; Ready for Stage 2 Contract & Spec Alignment)

> **Project Lead Approval Brief Ready:** All 12 Sprint 1 blockers below are prepared with exact repository evidence, recommended options, tradeoffs, and post-approval edit checklists in [sprint-01-decision-brief.md](sprint-01-decision-brief.md).

| `DEC` ID | Blocking Scope | Required Choice for Contract Lock |
|---|---|---|
| **`DEC-31`** *(**APPROVED**)* | Global `JsonResponse` Envelopes | Uniform `{data, meta, error}` / `{data: null, error, field_errors}` envelope + Django Form `errors.get_json_data()` schema |
| **`DEC-32`** *(**APPROVED**)* | API Prefix & URL Conventions | `/api/v1/` prefix, explicit no-`APPEND_SLASH`-redirect policy on Fetch `POST`/`PATCH`, isolated from `/admin/` and `/media/` |
| **`DEC-33`** *(**APPROVED**)* | Session Cookie, CSRF & Dev Origin | Same-origin Vite dev proxy (`/api/v1`, `/media`), explicit `CSRF_TRUSTED_ORIGINS` & cookie settings, CSRF bootstrap endpoint, `rotate_token` post-login |
| **`DEC-14`** *(**APPROVED**)* | Global HTTP Statuses & Errors | Standard HTTP statuses (`400`/`401`/`403`/`404`/`409`/`500`) mapped to non-leaking codes (`AUTH_REQUIRED`, `AUTH_INVALID`, `PERMISSION_DENIED`, `RESOURCE_NOT_FOUND`, `FIELD_INVALID`, `CONCURRENT_CONFLICT`, `DATABASE_FAILURE`) |
| **`DEC-28`** *(**APPROVED**)* | Client & Server Path Naming | React Router paths (`/`, `/login`, `/register`, `/profile`, `/products/:id`, etc.) + Django `app_name` patterns under `/api/v1/`; `/admin/` retains `DjangoTemplates` |
| **`DEC-15`** *(**APPROVED**)* | Homepage `/` Layout | Root `/` renders catalog list (`CAT-P01`) directly; no separate landing page |
| **`DEC-01`** *(**APPROVED**)* | Login Identifier (`PB02`) | Single `identifier` field accepting normalized `email` OR 11-digit `phone_number` (`EmailOrPhoneBackend`); no user-facing `username` (`MCR-001` Strategy A) |
| **`DEC-02`** *(**APPROVED**)* | Post-Signup Behavior (`PB01`) | Redirect to `/login` (`ACC-P02`); no auto-login after signup |
| **`DEC-03`** *(**APPROVED**)* | Profile Editable Fields (`PB04`) | `first_name` and `last_name` mandatory and non-empty at signup and profile update (only editable fields); `email` and `phone_number` read-only until ownership verification; no user-facing `username` |
| **`DEC-04`** *(**APPROVED**)* | Password Change/Reset (`PB04`) | Authenticated password change included in Phase 2 (Django Form + JSON + React); self-service forgot/reset deferred |
| **`DEC-21`** *(**APPROVED**)* | Email Normalization (`PB01/04`) | Required unique `email`, trimmed and normalized to lowercase before uniqueness check, persistence, and lookup |
| **`DEC-22`** *(**APPROVED**)* | Phone Number Policy (`PB01/04`) | Required unique `phone_number` with exact 11 ASCII digits (`^[0-9]{11}$`); reject whitespace, non-ASCII digits, letters, invalid lengths; no country-code normalization (`MCR-001` forward-only `0003`) |
| **`DEC-PWD-01`** *(**APPROVED**)* | Password & Confirmation (`PB01`) | Mandatory `password` and `password_confirmation` (validated, never stored); retains all 4 existing Django validators; extra custom complexity rules remain DEFERRED |
| **`MCR-001`** *(**APPROVED**)* | `accounts.User` Identity Strategy | **Strategy A:** Preserve `AbstractUser`, `USERNAME_FIELD = "email"`, unique `email` & `phone_number`, auto-generated internal `username` via `CustomUserManager`, `EmailOrPhoneBackend`, forward-only `0003` (design approved; implementation deferred to backend stage) |

### Batch 2 — Sprint 2 Catalog Blockers (Closed via `S2-PB06-INT-01` & `S2-PB05-BE-01`)
| `DEC` ID | Blocking Scope | Required Choice for Contract Lock |
|---|---|---|
| **`DEC-05`** | Unavailable Items in Catalog (`PB08/09`) | Display closed products in `CAT-P01` with closed badge vs direct `CAT-P02` URL access only |
| **`DEC-06`** | Seller Product Deletion (`PB07`) | Prohibit deletion vs allow conditional delete prior to `Auction`/`Order`/`Bid` (`OP-CAT-06`) |
| **`DEC-07`** | Post-Trade Non-Price Edit Locks (`PB07`) | Freeze `title`/`description`/`image`/`category` alongside `price`/`sale_type` after `Order`/`Bid` |
| **`DEC-08`** | Pre-Bid Active Auction Edits (`PB07/11`) | Allow or lock edits once `start_at` passes while `0` bids exist |
| **`DEC-13`** | Multipart Image Validation (`PB06/07`) | Exact max file bytes, dimensions, allowed extensions/MIME (`Pillow`) under `backend/media/` |
| **`DEC-20`** | Toman Decimal Precision (`PB06/10/11/12`) | Allow `.00` fractional `Decimal(12,2)` input vs restrict user inputs to integer Toman |
| **`DEC-24`** | Category Slug Policy (`PB05/08`) | Auto-generate/freeze unicode `slug` in Admin, and filter `OP-CAT-02` by `slug` vs `id` |
| **`DEC-27`** | Pagination & Default Sort (`PB08/13/15`) | Page size, `?page=` query param, default ordering, and list metadata schema |

### Batch 3 — Sprint 3 Direct Purchase & Auction Blockers (Closed via `S3-PB10-INT-01` & `S3-PB11-INT-01`)
| `DEC` ID | Blocking Scope | Required Choice for Contract Lock |
|---|---|---|
| **`DEC-11`** | Direct Buy Confirmation UX (`PB10`) | Dedicated route vs modal/drawer step for `ORD-P01` displaying product summary + fixed price before `POST` (`G09-T03` p.11) |
| **`DEC-35`** | Direct Purchase Retry Policy (`PB10`) | Duplicate `POST` on ordered product rejects (`CONCURRENT_CONFLICT`) vs returns existing `Order` strictly if `buyer_id == request.user.id` |
| **`DEC-09`** | Auction `start_at` Past/Immediate (`PB11`) | Require strictly future `start_at > now` vs short grace window for "start immediately" |
| **`DEC-16`** | DateTime Wire Format & Jalali UI (`PB11/12/13/15`) | Strict ISO-8601 tz-aware (`Asia/Tehran`) JSON payloads + React Jalali vs Gregorian formatting |
| **`DEC-10` & `DEC-25`** | Bid History Privacy & Access (`PB13`, `CON-03`) | Masking policy (`User #N`) & visibility matrix across guest / non-participating users / bidders / seller |
| **`DEC-23`** | Equal-Amount / Timestamp Ordering (`PB12/13/14`) | Deterministic tie-breaker on anomalous legacy/equal timestamps (`-amount, created_at, id`) |

### Batch 4 — Sprint 4 Settlement, Orders & Admin Blockers (Closed via `S4-PB14-INT-01`)
| `DEC` / `AUD` ID | Blocking Scope | Required Choice for Contract Lock |
|---|---|---|
| **`DEC-18`** | Periodic Finalization Tech & Cadence (`PB14`) | Cron / OS timer / worker running `manage.py` command and target execution interval |
| **`DEC-12`** | Winner Identity Exposure (`PB15`) | Public displays status + winning amount only vs winner username (`AUC-P05`) |
| **`DEC-26`** | Seller/Buyer Contact Exposure (`PB09/15`) | Username only vs `first/last_name`/`phone_number` shown strictly to confirmed order counterparts |
| **`DEC-30` & `AUD-06`** | Inconsistent Settlement Recovery (`PB14`) | Idempotent behavior & alert logging when encountering inconsistent `Order`/`finalized_at`/`Bid` state |
| **`DEC-17`** | Admin Intervention Guardrails (`PB16`) | Exact staff vs superuser boundaries on overriding/canceling active auctions in `/admin/` |
| **`DEC-19`** | User Deactivation Policy (`PB16`) | Confirm soft deactivation (`is_active=False`) instead of delete for users with `PROTECT` trade records |
| **`DEC-29`** | Isolated Anomalous Test Fixture (`PB16`) | Whether a separate opt-in anomaly fixture (outside `SEED-01..15`) is required for recovery tests |
