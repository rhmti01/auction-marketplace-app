# Workflow Specification: Design-to-UI Foundation Lifecycle (`design-to-ui-lifecycle`)

> **Layer:** Universal Base (`MANIFEST.yaml` -> `components.workflow_specs` -> `design-to-ui-lifecycle.md`)
> **Portability:** Runtime-neutral, project-agnostic workflow specification consuming `.agents/MANIFEST.yaml` and `.agents/project/profile.yaml`. Not an Antigravity `.agents/workflows/` file, skill recipe, or runtime adapter binding.

---

## 1. Identity, Purpose, and Invocation Trigger

- **Canonical Workflow ID:** `design-to-ui-lifecycle`
- **Workflow Title:** Design-Grounded UI Foundation and Client Component Lifecycle (Strict API-Isolation Mode Supported)
- **Resolved Profile Contract:** `.agents/MANIFEST.yaml` -> `components.project_profile` (`profile.yaml`)
- **Primary Upstream Roles:** `ui-implementer`, `code-reviewer`, `contract-auditor` (`components.roles`), and mandatory **Human Approvers** (`UI/Design Lead` + `Peer Co-Owner`)
- **Purpose:** Translate finalized visual design specifications, design tokens, component mappings, and approved client route/shell specs into accessible, type-safe, responsive, component-tested UI primitives and screens while strictly isolating UI presentation foundations from unapproved backend transport, auth, or API assumptions.
- **Invocation Trigger:** Triggered when UI scaffolding foundations are established, visual design system frames and tokens are finalized, and client UI routing and layout scope decisions are approved — either in strict **UI-Foundation Mode** (`UI-ONLY / NO-API-WIRING`, while backend or API transport decisions remain open) or **Contract-Wired UI Mode** (only after paired [contract-change-lifecycle.md](./contract-change-lifecycle.md) locks are `APPROVED`).
- **Deferred Capability Notice:** When `profile.yaml:verification_entrypoints.frontend` is `null` (or project design-to-UI rules/skills are still deferred), live skill-automated design workflows must not be fabricated; only explicitly authorized workspace checks inside `Allowed-Files` apply.

---

## 2. Required Inputs and Preconditions

### Required Design & Task Inputs
- **Tracked UI Issue / Task Reference:** Unique Task ID, UI scope (`Page-ID` / component shell targets), `Allowed-Files`, `Forbidden-Files`, and explicit `UI Scope Mode` (`ui-foundation-only | mock-contract-ui | live-contract-integrated`).
- **Authoritative Visual Design Inputs:** Finalized design source context (design tokens, reusable component inventory, icon mappings, structured layout/spacing/typography specs, motion specs, and verified raster assets — never ungrounded visual guesses).
- **Decision & Contract Clearance:**
  - Closed UI layout/navigation/display decisions checked against `profile.yaml:decision_gate.registry_path` (no relied-upon UI/route decision holding `blocking_status`),
  - If `Scope Mode` is `live-contract-integrated`, locked `APPROVED` contract specs from [contract-change-lifecycle.md](./contract-change-lifecycle.md) (`UI-Foundation Mode` forbids API/CSRF/proxy wiring).

### Mandatory Preconditions
1. **Design Grounding Precondition:** Layout structure, spacing, color tokens, typography, and assets must derive from authoritative design sources/tokens; guessing spacing from flattened preview images or inventing brand styling is prohibited.
2. **UI-vs-API Boundary Precondition:** While transport, authentication, CSRF, CORS/proxy, or payload decisions remain `blocking_status`, the workflow **must reject** any backend API URL guessing, Fetch credential flags, CSRF header wiring, or dev-server proxy fabrication (`<decision_gate.stop_token>: <ID>`).
3. **Zero Backend Mutation Precondition:** `design-to-ui-lifecycle` operates strictly on client workspace paths inside `Allowed-Files`; zero backend code, models, migrations, or server templates may be altered.
4. **Approved Stack Compliance:** Zero packages listed in `profile.yaml:forbidden_dependencies` (prohibited UI frameworks, state stores, or data-fetching libraries) may be added or imported.

---

## 3. Explicit Outputs and Completion Evidence

- **UI Implementation Artifacts (Strictly Inside UI `Allowed-Files`):**
  - Clean, modular, strongly typed client components, route shells, layout primitives, and token styles matching approved visual design context,
  - Accessible form UX (label association, keyboard focus management, pending submit disablement, structured validation feedback slots without faking server business rules),
  - Coverage of canonical UI states where applicable: `loading`, `empty`, `success`, `validation/field-error`, and `permission/not-found/conflict error` fallback without misleading confirmation messaging,
  - Deterministic unit/component tests covering rendered states, accessibility roles/headings, error-slot rendering, and clean `0`-prohibited-dependency usage.
- **Verification & Inspection Evidence (Post-Final-Edit):**
  - Static typecheck, linter, production client build, component unit test outputs (`exit 0`, `0` skipped/relaxed assertions),
  - Visual/design-token parity and browser/a11y smoke verification (console-error free where browser checks run; or explicitly labeled `NOT VERIFIED / DEFERRED` when deferred by milestone configuration),
  - `ui-implementer` `UI Implementation Report` (`components.roles/ui-implementer.md` Section 15),
  - `code-reviewer` (`PASS`) and read-only `contract-auditor` (`PASS`, `0` auditor mutations) reports,
  - PR checklist matching `git_governance.pr_template_path` ready for human peer review.

---

## 4. Participating Agent Roles and Separation of Duties

| Participant Role | Source Definition | Stage Ownership | Explicit Boundaries & Authority |
|---|---|---|---|
| **`ui-implementer`** | [ui-implementer.md](../roles/ui-implementer.md) | Stages 1, 2, 3 | Grounds implementation strictly in authoritative design context/tokens and approved scope; builds components, client UX validation slots, and component tests within UI `Allowed-Files`. **Cannot** modify backend or schema files, choose `OPEN` UX/route decisions, add `forbidden_dependencies`, or wire unapproved APIs, CSRF headers, or proxies. |
| **`code-reviewer`** | [code-reviewer.md](../roles/code-reviewer.md) | Stage 4 | Reviews TypeScript/component modularity, accessibility landmarks, all 5 UI state boundaries, form error/submit-lock safety, test strength, and verifies active non-destructive build/lint/test commands post-final-edit. |
| **`contract-auditor`** | [contract-auditor.md](../roles/contract-auditor.md) | Stage 5 *(read-only)* | Confirms UI-vs-API boundary isolation (`0` invented endpoints/CSRF/proxy hacks while decisions remain open), `Allowed-Files` containment, `0` `forbidden_dependencies`, closed UI decisions, and intact test assertions (`0` auditor writes). |
| **Human Approvers** | `UI/Design Lead` + `Peer Co-Owner` (`project.team_size`) | Stages 1, 2, 6 *(mandatory)* | Finalizes visual design tokens/frames, closes UI layout/route decisions, confirms visual acceptance against design intent, reviews PR evidence, and merges cleanly into `target_branch`. |

---

## 5. Execution Stages and Handoff Rules

### Stage 1 — Design Input, Decision Lock, and Mode Classification (Read-Only)
1. Load `.agents/MANIFEST.yaml` -> `profile.yaml` (`ssot_docs`, `decision_gate`, `forbidden_dependencies`, `verification_entrypoints`).
2. Confirm `UI Scope Mode` (`ui-foundation-only` vs. `live-contract-integrated`):
   - Inspect `decision_gate.registry_path` for UI layout/navigation/display decisions and transport/auth/CSRF decisions.
   - If scoped work asks for live API/auth/CSRF/proxy wiring while transport decisions hold `blocking_status`, halt immediately with `<decision_gate.stop_token>: <ID>`.
3. Verify visual design tokens, component inventory, icons, and design specs are present and unambiguous (return `BLOCKED` if design specs are missing rather than inventing layouts).
- **Stage 1 -> Stage 2 Handoff:** Verified `UI Scope Mode`, approved design token/component refs, closed UI decision IDs, and locked UI `Allowed-Files` / `Forbidden-Files`.

### Stage 2 — Design Grounding and Component Mapping Plan
1. Cut a single-purpose branch directly from up-to-date `profile.yaml:git_governance.target_branch`.
2. Inspect structured design context, component mappings, token maps, icon mappings, motion context, and existing UI component primitives so shared primitives and design tokens are reused cleanly rather than duplicated.
3. Extract only approved visual assets cleanly if required; record a concise component decomposition + state/test plan for human review.
- **Stage 2 -> Stage 3 Handoff:** Approved UI branch + component/token reuse plan + test matrix across applicable UI states (`loading`, `empty`, `success`, `validation/error`, `permission/fallback`).

### Stage 3 — UI Component Implementation and Local Verification (`ui-implementer`)
1. Implement components, responsive layout shells, local client UX forms, and accessible landmarks strictly inside UI `Allowed-Files`.
2. Reuse existing UI primitives and design tokens consistently; enforce pending submit disabling and explicit error/empty/fallback presentation without inventing unapproved widgets or analytics features.
3. Add deterministic component unit tests verifying all applicable UI states, form validation-error slot mapping, keyboard/accessibility roles, and zero prohibited libraries (`forbidden_dependencies`).
4. Run client typecheck, lint, component tests, and production bundle build post-final-edit (executing visual/browser verification where configured cleanly).
- **Stage 3 -> Stage 4 Handoff:** Completed `UI Implementation Report` (`ui-implementer.md` Section 15) + exact diff list + post-final-edit check outputs.

### Stage 4 — Technical & Visual Quality Review (`code-reviewer`)
1. `code-reviewer` audits component types, state boundaries (no misleading success banners on closed/unavailable states, no auto-replay of blocked actions), accessibility semantics, test strength, and zero `forbidden_dependencies`.
2. Verifies post-final-edit client build, typecheck, lint, and test suites pass (`exit 0`, zero skipped assertions), marking deferred checks transparently if `verification_entrypoints.frontend` is `null`/deferred.
- **Stage 4 -> Stage 5 Handoff:** `Technical Review & Verification Report` (`PASS`; defects return cleanly to Stage 3).

### Stage 5 — Read-Only Boundary & No-Invented-Contract Audit (`contract-auditor`)
1. `contract-auditor` inspects full UI diff and manifest/lockfile deltas to verify:
   - Zero unapproved API endpoints, status codes, Fetch credential assumptions, CSRF headers, or dev-server proxy edits,
   - Zero reliance on `blocking_status` UI or API decisions (`<decision_gate.stop_token>` honored cleanly),
   - `100%` containment inside UI `Allowed-Files` (`0` backend, schema, or governance touches),
   - `0` prohibited dependencies (`profile.yaml:forbidden_dependencies`) and intact test integrity.
- **Stage 5 -> Stage 6 Handoff:** `Contract Audit Report` (`PASS`, `Workspace Mutations by Auditor: NONE`).

### Stage 6 — Preflight, Visual Review, PR Submission, and Mandatory Human Merge
1. Run PR preflight check (`components.core_skills` `pr-preflight` when present) verifying `git_governance.pr_template_path`, clean diff, and uncommitted transient handoff compliance (`handoff_policy`).
2. Attach observed UI checks and visual verification evidence cleanly in the PR targeting `git_governance.target_branch`.
3. Complete human design & peer code review and CI checks prior to merge.

---

## 6. Applicable Governance Rules

1. **Strict Phase Isolation (`UI Foundation` vs. `API Integration`):** Never embed unapproved backend API contracts, auth cookies, CSRF headers, or CORS/proxy assumptions inside UI-foundation deliverables while transport decisions remain `blocking_status`.
2. **Presentation-Only Authority Boundary:** Client validation and conditional controls improve UX ergonomics only; they never enforce authorization, financial computation, or server persistence guarantees.
3. **Design-Token Fidelity:** Reuse centralized design tokens and UI primitive components; avoid arbitrary magic styles or unapproved UI dependencies (`profile.yaml:forbidden_dependencies`).
4. **Honest Browser / CI Reporting:** Record exact local vs. CI verification constraints transparently (e.g., if a specific browser runner or `verification_entrypoints.frontend` suite is deferred, classify it honestly rather than inferring full E2E pass from mocked unit tests).

---

## 7. Failure Handling, Stop Conditions, and Escalation

| Condition Detected | Stop Token / Terminal State | Mandatory Action | Escalation Target |
|---|---|---|---|
| Scoped UI view/route/API integration depends on `decision_gate.blocking_status` | `<decision_gate.stop_token>: <ID>` (`BLOCKED`) | Halt dependent UI/API coding immediately; build only explicitly authorized decision-free shell pieces or stop completely. | Human Project Lead / Design Owner |
| Required visual design frames, design tokens, or shared primitives are absent/ambiguous | `BLOCKED_BY_DEPENDENCY` (`BLOCKED`) | Cite exact missing design context/tokens; prohibit inventing visual designs from guesswork. | UI/Design Lead |
| Client code touches backend or schema files, adds `forbidden_dependencies`, or fabricates API, CSRF, or proxy config | `SCOPE_VIOLATION` (`FAILED`/`BLOCKED`) | Reject out-of-scope edits immediately; strip unapproved assumptions or route API work via `contract-change-lifecycle.md`. | `contract-auditor` & Human Reviewers |
| Typecheck, lint, bundle build, component tests, or runtime browser smoke fails | `FAILED` or `UNVERIFIED_RESULT` (`PARTIAL`) | Report exact command/error/console failure without hiding or relaxing assertions. | `ui-implementer` & Peer Reviewer |
| Missing `verification_entrypoints.frontend` or blocked external browser binary environment | `NOT VERIFIED / DEFERRED` (`PARTIAL` or scoped `PASS`) | Disclose unverified CI/browser dimension explicitly; prohibit presenting local unit mocks as full live integration E2E. | Project Lead / Peer Co-Owner |

---

## 8. Acceptance and Validation Criteria

A `design-to-ui-lifecycle` deliverable is ready for PR merge **only when every criterion verifies `PASS`**:
- [ ] Design layout, tokens, typography, and reusable primitives derive from verified design context/tokens (`0` fabricated visual tokens).
- [ ] All relied-upon UI decisions are closed; if in `ui-foundation-only` mode, `0` backend endpoints, auth/CSRF headers, or dev-proxy/CORS assumptions were invented.
- [ ] All canonical states applicable to the component (`loading`, `empty`, `success`, `validation/error`, `permission/fallback`) render accessibly with proper headings/labels/disabled pending submits.
- [ ] `100%` edited files sit inside UI `Allowed-Files`, with `0` backend or schema modifications and `0` packages matching `profile.yaml:forbidden_dependencies`.
- [ ] Typecheck, linter, production client build, component tests, and configured browser smoke checks pass post-final-edit (`exit 0`, zero console/page errors in browser runs, zero skipped/weakened tests), with deferred CI items transparently labeled.
- [ ] `ui-implementer` report, `code-reviewer` (`PASS`), and read-only `contract-auditor` (`PASS`, `0` auditor writes) are complete prior to human review and merge to `git_governance.target_branch`.

### Standard Workflow Output Summary
```markdown
## Design-to-UI Lifecycle Completion Summary (`design-to-ui-lifecycle`)
- **Status:** `PASS | PARTIAL | BLOCKED | FAILED`
- **Task / Issue Ref:** `<Issue/Task ID and UI branch>`
- **Scope Mode:** `ui-foundation-only | mock-contract-ui | live-contract-integrated`
- **Design Context & Decision Clearance:** `<Approved Design/Decision Refs or <stop_token>: <IDs>>`
- **Files Changed (Inside UI Allowed-Files):** `<exact list>`
- **Post-Final-Edit Client Checks:** `<typecheck, lint, build, component tests, browser smoke / deferred notes>`
- **Role Gate Verdicts:** `ui-implementer: <status>` | `code-reviewer: <status>` | `contract-auditor: <status>`
- **Escalations / Next Gate:** `<None | Human Design & Peer PR Review | exact blocker>`
```
