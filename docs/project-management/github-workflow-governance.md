# GitHub Issues Architecture, DoR / DoD & Pull Request Governance

**Authoritative Governance Baseline:**
- Repository Templates: [.github/ISSUE_TEMPLATE/product-backlog.yml](../../.github/ISSUE_TEMPLATE/product-backlog.yml), [.github/ISSUE_TEMPLATE/feature-task.yml](../../.github/ISSUE_TEMPLATE/feature-task.yml), [.github/ISSUE_TEMPLATE/contract-change.yml](../../.github/ISSUE_TEMPLATE/contract-change.yml), [.github/ISSUE_TEMPLATE/bug-report.yml](../../.github/ISSUE_TEMPLATE/bug-report.yml), [.github/pull_request_template.md](../../.github/pull_request_template.md)
- CI Workflow: [.github/workflows/backend-ci.yml](../../.github/workflows/backend-ci.yml) (`PostgreSQL Backend Checks`)
- Live GitHub Ruleset Verified (`gh api` `ruleset_id: 28402872`, `protect-main`): Active on `~DEFAULT_BRANCH` (`main`), `deletion` blocked, `non_fast_forward` blocked, `pull_request` required (`required_approving_review_count: 1`, `require_code_owner_review: false`, `dismiss_stale_reviews_on_push: false`, `required_review_thread_resolution: false`, `allowed_merge_methods: ["merge", "squash", "rebase"]`), `required_status_checks`: `["PostgreSQL Backend Checks"]` (`strict_required_status_checks_policy: false`), `bypass_actors: []`.
- `.github/CODEOWNERS`: Verified **absent** (`False`).

---

## 1. Operational Status Source of Truth Rule

> [!IMPORTANT]
> **No Competing Status Sources:** Repository files ([task-register.csv](task-register.csv) and `sprints/sprint-01..04.md`) capture initial pre-import readiness state only. **Immediately once the GitHub Issues & Sprint Milestones are created on GitHub, GitHub Issues + GitHub Projects becomes the single operational status source of truth.** Never dual-maintain live ticket states inside `task-register.csv`.

---

## 2. GitHub Issues Execution Hierarchy

1. **Four Sprint Milestones (Exact Approved 2-Week Schedule):**
   - `Sprint 1: Identity and Account Management` (`PB01`–`PB04`)
   - `Sprint 2: Product Catalog and Product Management` (`PB05`–`PB09`)
   - `Sprint 3: Direct Transactions and Auction Participation` (`PB10`–`PB13`)
   - `Sprint 4: Auction Settlement, Order History, and Administration` (`PB14`–`PB16`)

2. **Parent Product Backlog Issues (`type:parent-pb`):**
   - Created per approved PB (`[PB01]`–`[PB04]` in current Sprint 1 rollout; `[PB05]`–`[PB16]` deferred until each Sprint begins) using `product-backlog.yml`, assigned to its fixed Sprint Milestone, tracking aggregate acceptance (`FR-*`, `AC-*`), linked child tasks via **Native GitHub Sub-issues**, and parent PB-level gates. Parent `Assignee` (`rhmti01`) acts strictly as **Product Owner / Parent Backlog Coordinator**, never as Child Implementer. Never auto-close a Parent PB on a single child PR.
3. **52 Executable Child Task Issues (`type:child-task`; `20` Sprint 1 Active Rollout + `32` Sprint 2–4 Future):**
   - Derived 1:1 from [task-register.csv](task-register.csv) as **Native GitHub Sub-issues** (`feature-task.yml`) with **Native GitHub Blocking / Blocked by** dependency links, organized cleanly across **Backend**, **Frontend**, **Integration**, **Testing**, and **Infrastructure**.
   - **Current Registration Policy:** Register **4 Sprint Milestones** (updating Milestone #1), **4 Parent Issues (`PB01`–`PB04`) + 20 Child Sub-issues** for Sprint 1; keep Sprint 2–4 as Milestones only until each Sprint begins.
   - **Mandatory Single-DRI & Reciprocal Testing Rule (`IMPLEMENTER != INDEPENDENT TESTER`):** Every task Issue carries **strictly one Directly Responsible Assignee (`Abolfazl Rahmati` [`rhmti01`, `28` tasks] or `Sana Salimi` [`sanichi`, `24` Backend tasks])**, with zero `TBD` or external testers. The Independent Tester is named in the Issue body and assigned as the GitHub PR Reviewer upon PR creation (`rhmti01` <-> `sanichi`), while testing and code-review checklists remain separate.

### Proposed GitHub Labels Taxonomy *(Not Yet Created on Remote)*
*(Currently only GitHub default labels exist on `rhmti01/auction-marketplace-app`: `bug`, `documentation`, `enhancement`, etc.)*
- **Hierarchy:** `type:parent-pb`, `type:child-task`, `type:contract`, `type:decision`
- **Workstream:** `ws:backend`, `ws:frontend`, `ws:integration`, `ws:testing`, `ws:infrastructure`
- **Sprint:** `sprint:01`, `sprint:02`, `sprint:03`, `sprint:04`
- **Readiness / Risk:** `status:blocked-dec`, `status:blocked-owner-tbd`, `status:blocked-dep`, `priority:critical`, `priority:high`, `priority:medium`

---

## 3. Audit & Recommended Improvements to `.github/ISSUE_TEMPLATE/`

Inspection of existing templates shows strong governance coverage (`Task ID`, `Feature/PB/FR/Page IDs`, `BR/INT IDs`, `Owner Scope`, `Blocking DEC/AUD/CON`, `Allowed Files`, `AC`, `Verification Evidence`, `CON-05`/`ADR-001` checkboxes), with **6 concrete planning-sync gaps** to improve when templates are next updated via PR:

1. **Task ID Naming Alignment:** `feature-task.yml` specifies `P2-<APP>-<NNN>` while planning uses Scrum IDs `S<sprint>-PB<nn>-<WS>-<seq>` (`S1-PB01-BE-01`). Support both (or link parent `PB` + Scrum Task ID explicitly).
2. **Missing Mandatory Fields in `feature-task.yml`:** Add structured inputs/fields for:
   - **Parent Product Backlog Issue (`#PB-issue`)**
   - **Directly Responsible Assignee (`DRI`) vs Mandatory Peer Co-Reviewer**
   - **Contract / Operation IDs (`OP-*` or explicit `NO-HTTP-API`)**
   - **Out-of-Scope / Explicit Exclusions**
   - **Provisional Estimate (Fibonacci `1,2,3,5,8`)**
   - **Upstream Blocking Task Issue IDs**
3. **Pre-Start `Definition of Ready` Gate Checklist:** Add explicit DoR checkbox verifying all linked `DEC-*` gates are `APPROVED` and HTTP contract (`openapi.yaml` / `api-contract-register.md`) is locked before changing Issue state to `Ready`.
4. **Separate Dedicated `Testing` Option in `owner_scope`:** `feature-task.yml` currently omits standalone `testing (PostgreSQL DB-G08 / E2E)` and `infrastructure` options cleanly.

---

## 4. Definition of Ready (DoR) — Mandatory Before Entering `Ready`

No task Issue may enter `Ready` or start feature coding unless **all 11 conditions** below hold:

1. **Approved Requirements:** Mapped unambiguously to `PB01`–`PB16`, `FR`/`NFR`, `BR-*`, and `AC-*` in [backlog-traceability.md](backlog-traceability.md) (zero invented scope).
2. **Confirmed Scope & Exclusions:** Bounded `Allowed-Files`, `Forbidden-Files`, `Database-Impact: NONE` (unless approved `Model Change Request`), and explicit exclusions (no payment gateway, shipping, SMS/email verify, native apps).
3. **Resolved Blocking Decisions:** Every referenced `DEC-*` and `AUD-06` gate in [04-open-decisions.md](../phase2/04-open-decisions.md) & [open-questions.md](open-questions.md) is **`APPROVED` / `CLOSED`** (exceptions: UI-only scaffolding `S1-PB01-INFRA-01` stays isolated from `DEC-33` API wiring per `M4A`; `Integration` tasks themselves exist specifically to close targeted `DEC-*` batches).
4. **Defined API Contract or `NO-HTTP-API` Classification:** For HTTP tasks, exact `OP-*` entry in [api-contract-register.md](api-contract-register.md) & canonical OpenAPI 3.1 `openapi.yaml` is approved (`method`, `path`, `headers`, `request/response/error schemas`, `HTTP statuses`, `nullable`, `Asia/Tehran` ISO-8601, `Decimal(12,2)`). Otherwise classified explicitly `NO-HTTP-API` (`PB05` write, `PB14`, `PB16`).
5. **Agreed Frontend Route & Interaction Behavior:** Logical `Page-ID` (`ACC-P01`..`AUC-P05`), React Router path (`DEC-28`), RHF fields, loading/success/empty/error states, and auth/redirect UX (`DEC-02`, `DEC-11`, `DEC-15`, zero mutation replay) are locked.
6. **Defined Backend Responsibilities:** Target Django app (`accounts`, `catalog`, `auctions`, `orders`, `core`), Forms/`ModelForms`, service layer, `transaction.atomic()` + `select_for_update()` row-lock target, and server derivations (`seller`, `buyer`, `bidder`, `amount`, `finalized_at`) are specified.
7. **Permission & Validation Rules Locked:** Actor matrix (`Guest`, `Owner`, `Non-Owner`, `Admin`, `Scheduler`), Django Form field bounds, and privacy/masking rules (`DEC-03`, `DEC-10`, `DEC-12`, `DEC-25`, `DEC-26`) are unambiguous.
8. **Error Handling Contract Explicit:** Conceptual error codes (`12-validation-errors.md`) mapped cleanly to `JsonResponse` (`DEC-14`, `DEC-31`), custom JSON auth/CSRF responses (zero HTML redirects/403s on APIs), and non-masked DB errors.
9. **Upstream Dependencies Resolved:** Every upstream Task ID in `Dependencies` is merged into `main` (or for parallel FE/BE feature coding, its `Integration` contract task + mocks are merged).
10. **Testable Acceptance Criteria & Test Plan:** Concrete verification cases (`AC-*`, unit, concurrency `DB-G08`, RTL, Playwright) written in the Issue body.
11. **Confirmed Directly Responsible Owner & Reciprocal Tester:** Single named owner (`rhmti01` or `sanichi`) and reciprocal Independent Tester confirmed (`OQ-TEAM-01A/B/C` `CLOSED`).

---

## 5. Definition of Done (DoD) — Mandatory Before PR Merge

A child Task Issue is `Done` only when **all 10 gates** pass:

1. **Implementation Minimal & Compliant:** Code resides strictly inside `Allowed-Files` on a clean branch from `main`, honors `ADR-001` (zero DRF, zero SQLite fallback, zero Next.js/Redux/Zustand/TanStack Query, `/admin/` `DjangoTemplates` untouched), preserves the `34` historical Phase 1 baseline migrations (plus approved forward-only `MCR-001` `accounts/0003` and `0004` = `36` total migrations), and includes zero out-of-scope features or committed secrets/handoff files.
2. **Automated Tests Added & Passing:** Relevant positive & negative tests execute and pass cleanly post-final-edit:
   - *Backend:* `python manage.py check`, `makemigrations --check --dry-run`, `migrate --noinput`, Django unit/API/Form/CSRF JSON error tests + 47 baseline tests + multi-threaded PostgreSQL 17 `DB-G08` concurrency proofs where applicable.
   - *Frontend:* `tsc --noEmit`, Vitest + RTL component tests (all loading/success/empty/error/permission states), `vite build`.
   - *Integration / Final:* Playwright E2E scenarios where scheduled.
3. **Contract Compliance Verified:** Actual request/response/status/error shapes match `openapi.yaml` / [api-contract-register.md](api-contract-register.md) verbatim (zero ad-hoc fields or unauthorized PII leaks).
4. **Frontend / Backend Integration Tested:** Cross-stack flows verify cookie session persistence, CSRF token headers/rotation (`DEC-33`), `AUTH_REQUIRED` navigation without auto-replaying mutations, and `CONCURRENT_CONFLICT` UI refresh cleanly.
5. **Code Quality & Maintainability:** Modular views/forms/services (business transactions inside Django services rather than fat Views or raw ORM bypassing validation), clean error isolation, concise docstrings, no duplicated logic.
6. **Documentation Synchronized:** Any approved decision closure (`04-open-decisions.md`), contract update (`openapi.yaml` / `10-cross-app-contracts.md`), or `SEED`/setup instruction update is included in or linked to the PR; `CON-05` never falsely marked Instructor-approved.
7. **GitHub Actions CI Green:** Required check `PostgreSQL Backend Checks` (and future Frontend/Contract CI workflows once added) exits `0` cleanly with no skipped/relaxed assertions.
8. **Independent Peer Review Completed:** Reviewed against security, server-authority, `BR-*`, and `AC-*` requirements by the peer team member (`Abolfazl Rahmati` <-> `Sana Salimi`; cross-stack Integration/Contract PRs require **both** owners' explicit sign-off).
9. **Pull Request Template & Approval Complete:** `.github/pull_request_template.md` populated honestly with observed command evidence, linked via `Closes #<issue>` / `Related #<issue>`, and **>= 1 GitHub approving review** granted per active `protect-main`.
10. **Merged to `main` & Issue Closed:** Merged cleanly into `main` via GitHub PR (`protect-main`), confirming remote CI green on `main` and closing the child Issue cleanly.

---

## 6. Pull Request, Branch & Merge Governance

| Control | Standard Policy | Current Live Repository Reality (`5d1003f` & Ruleset `28402872`) |
|---|---|---|
| **Branch Naming** | `feat/<ISSUE-NUMBER>-<task-id>`, `test/<ISSUE-NUMBER>-<task-id>`, `docs/<ISSUE-NUMBER>-<task-id>`, `chore/<ISSUE-NUMBER>-<task-id>`, `contract/<ISSUE-NUMBER>-<slug>`, `fix/<ISSUE-NUMBER>-<slug>` branched strictly from up-to-date `main`. Use real GitHub Issue numbers after manual registration; **zero `develop` or stacked phase branches**. | Active on `main` (`40ccb85`, PR #16). |
| **PR Title Format** | Conventional Commit style matching scope + linked ID, e.g. `feat(orders): implement atomic direct purchase (#25)` or `docs(contract): lock Sprint 1 Layer 2 auth API (#12)`. | Conventional commits practiced across PRs #1–#8. |
| **Issue Linking** | Every PR MUST specify `Closes #<child-issue>` (or `Related #<parent-pb>`) plus `Task ID`, `Feature/PB/Page IDs`, `BR/INT IDs`, and `Owner Scope` per `.github/pull_request_template.md`. | Enforced manually via template; not CI-enforced on branch creation. |
| **Review Boundaries** | - `Backend` PR (`Sana Salimi`): reviewed by `Abolfazl Rahmati`.<br>- `Frontend` / `Infrastructure` PR (`Abolfazl Rahmati`): reviewed by `Sana Salimi` *(once GitHub username `OQ-TEAM-01B` and repo collaborator permissions are verified; temporary self-lead governance applies only while collaborator access is pending)*.<br>- `Integration` / `Contract-Change` / `Model-Change` PR: **mandatory dual approval** by both `Abolfazl Rahmati` & `Sana Salimi` (see `contract-change.yml` line 116). | **`protect-main` requires `1` approving review** (`required_approving_review_count: 1`). Wait: note on GitHub PR author cannot self-approve own PR — confirming Sana Salimi's GitHub username and repo collaborator role (`OQ-TEAM-01B`) makes mutual `protect-main` approvals live! |
| **CI Status Gates** | All PRs must pass `PostgreSQL Backend Checks`. Frontend CI (`tsc`, `vitest`, `vite build`, Playwright) and Contract/Schema Validation CI (`openapi.yaml` lint + Agent Kit YAML validation) belong to Stage 4 (`G7`), which is **deferred to a later sprint** under fast-track Sprint 1 authorization; local validation + independent peer review remain mandatory. | **LIVE NOW:** Only `PostgreSQL Backend Checks` runs and is required by `protect-main`. Frontend CI & Contract CI are **deferred to a later sprint (Stage 4)** and not falsely marked completed. |
| **`protect-main` & Merge Policy** | Target `~DEFAULT_BRANCH` (`main`), `deletion` blocked, force push (`non_fast_forward`) blocked, zero bypass actors (`bypass_actors: []`), merge via Squash or Merge commit after `>= 1` approving review + green CI. Recommended enhancements (human GitHub setting change later): enable `dismiss_stale_reviews_on_push`, `required_review_thread_resolution`, and optionally add `.github/CODEOWNERS` + `require_code_owner_review` once Backend Owner is confirmed. | Verified live via `gh api`: `deletion`, `non_fast_forward`, `pull_request` (`1` approval), and `PostgreSQL Backend Checks` are **`active`** with `bypass_actors: []`. `dismiss_stale_reviews_on_push`, `required_review_thread_resolution`, `require_code_owner_review`, and `strict_required_status_checks_policy` are currently `false`; `.github/CODEOWNERS` does not exist (`False`). |
