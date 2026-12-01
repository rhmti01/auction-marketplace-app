---
trigger: model_decision
description: "Apply whenever designing, implementing, or reviewing Django JSON endpoints, Forms, Session/CSRF auth, error envelopes, URL routes, or React API clients."
---

# Project Rule: API Contracts, Auth & Decision Locks (`api-contracts-and-auth`)

- **Identity & Purpose:** Layer 2 Project Rule enforcing contract-first interface locks, Session/CSRF/authorization invariants, and `04-open-decisions.md` compliance across backend producers and client consumers. Cross-stack execution stages live in `components.workflow_specs/contract-change-lifecycle.md`.
- **Applicability & Priority:** Activated whenever designing, implementing, or reviewing HTTP routes, Django JSON Views, Forms, error payloads, authentication, CSRF/CORS/proxy topology, serialization, or API client code. Subordinate to Core Hard Invariants (`security-boundaries.md`) and `04-open-decisions.md`; overrides implementation defaults whenever an interface decision is `OPEN` or spec status is `DRAFT`.

## Deterministic Enforcement Conditions
1. **Open-Decision Lock Check:** Before finalizing or implementing API behavior, check `04-open-decisions.md` for `DEC-14` (HTTP/error codes), `DEC-16` (datetime/timezone serialization), `DEC-27` (pagination/sorting), `DEC-28` (Django & React routes), `DEC-31` (`JsonResponse` envelopes), `DEC-32` (URL prefix/`APPEND_SLASH`/auth routes), `DEC-33` (Vite proxy vs CORS/CSRF topology), `DEC-35` (direct-purchase retry policy), and privacy locks (`DEC-03, 10, 12, 25, 26`).
2. **Spec Approval Check:** Distinguish `DRAFT` planning specs (`docs/phase2/*`) from `APPROVED` Layer 2 contract locks (`16-agent-execution-rules.md` §2). Never execute endpoint/client wiring against `DRAFT`-only docs.
3. **Dual Co-Ownership Gate:** Contract changes affecting both backend and frontend require explicit dual co-owner review and aligned `Allowed-Files`.

## Allowed & Forbidden Behaviors
- **Allowed:** Read-only analysis and clearly labeled `PROPOSED` contract drafts for human selection without picking defaults; implementing explicitly `APPROVED` contracts within scoped `Allowed-Files` with JSON error envelopes (never HTML login redirects or HTML 403 pages on API endpoints), CSRF rotation on login, safe read-only `GET`, server-authoritative identity/amounts/timestamps, and automated negative auth/CSRF/validation parity tests.
- **Forbidden:** Inventing HTTP paths, prefixes, trailing-slash behaviors, HTTP statuses, `JsonResponse` keys (`data`/`error`/`field_errors`), auth/CSRF headers, CORS/Vite proxy configs, or pagination schemas while required `DEC-*` are `OPEN`; executing state mutations on `GET`; auto-replaying failed state-changing requests after re-auth without approved policy; disclosing masked bidder/winner/seller contact info (`DEC-10, 12, 25, 26`); unilateral shared-contract edits; adding prohibited libraries (`profile.yaml:forbidden_dependencies`).

## Conflict Resolution, Stop Conditions & Sources
- **Conflict Resolution:** `security-boundaries.md` > `04-open-decisions.md` (`OPEN` always halts implementation) > `APPROVED` Layer 2 contracts > `backend-django.md` or client defaults. Ambiguities between producer and consumer classify as `BLOCKED` pending dual human resolution.
- **Stop Conditions & Escalation:** Emit `BLOCKED_BY_DECISION: <DEC-ID>` immediately when any API, envelope, auth/CSRF, route, or privacy decision is `OPEN` or spec is `DRAFT`; emit `SCOPE_VIOLATION` on unilateral cross-stack edits or prohibited dependencies. Escalate jointly to Project Lead (`rhmti01`) and Backend Owner (`Sana Salimi`).
- **Authoritative Sources:** `.agents/project/profile.yaml`, `docs/adr/ADR-001-monorepo-react-django-architecture.md`, `docs/phase2/04-open-decisions.md`, `10-cross-app-contracts.md`, `11-pages-forms-routes.md`, `12-validation-errors.md`, `16-agent-execution-rules.md`, `components.workflow_specs/contract-change-lifecycle.md`.
