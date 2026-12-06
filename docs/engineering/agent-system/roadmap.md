# Engineering Agent System Implementation Roadmap (`P2-03B.1`)

- **Document ID:** `P2-03B.1-ROADMAP`
- **Revision:** `P2-03B.2.0` (`M2` Documentation Synchronization — `M0`, `M0.5`, `M1` Completed; `DEC-AG-01..04`, `DEC-AG-10..12` `ACCEPTED`)
- **Status:** `M2 COMPLETED & MERGED` (`M0`, `M0.5`, `M1`, `M2` `COMPLETED` on `main` via `P2-05` / `3896faa`; Stage 1 Decision Lock `4a5d399` merged; `DEC-AG-05`, `DEC-AG-07`, `DEC-AG-09` remain `PROPOSED`; `M3`–`M6` Pending)
- **Companion Documents:** [Architecture Blueprint](./architecture.md) | [Decision Register](./decision-register.md)
- **Project Implementation Context:** Aligns with Gate 0 (`P2-03`) and Phase 2 vertical delivery gates (`accounts -> catalog -> orders -> auctions`) in [15-implementation-roadmap.md](../../phase2/15-implementation-roadmap.md) and [ADR-001](../../adr/ADR-001-monorepo-react-django-architecture.md).

---

## 1. Sequencing Principles & Milestone-Scoped Decision Approvals

1. **Independently Reviewable PRs Targeting `main`:** Every milestone maps to one focused branch and Pull Request targeting `main` (no stacked phase branches).
2. **Milestone-Scoped `DEC-AG` Approval:** Each `DEC-AG-*` decision requires explicit approval by Project Lead (`rhmti01`) **before its first dependent milestone** (as of **`2026-11-30`**, **`DEC-AG-01`–`DEC-AG-04`**, **`DEC-AG-06`**, **`DEC-AG-08`**, and **`DEC-AG-10`–`DEC-AG-12`** are **`ACCEPTED`**; **`DEC-AG-05`**, **`DEC-AG-07`**, and **`DEC-AG-09`** remain **`PROPOSED`**):
   - **Before `M0.5`:** `DEC-AG-08` — **`ACCEPTED`** (`2026-11-30`, Option A) -> **`M0.5` `COMPLETED`** (PR #5, merge `1cc9b45`, source `1d10d73`)
   - **Before `M1`:** `DEC-AG-06` — **`ACCEPTED`** (`2026-11-30`, Option A) -> **`M1` `COMPLETED`** (PR #7, merge `8260408`, source `c3483a3`)
   - **Before `M2`:** `DEC-AG-01`, `DEC-AG-02`, `DEC-AG-03`, `DEC-AG-04`, `DEC-AG-10`, `DEC-AG-11`, `DEC-AG-12` — **`ACCEPTED`** (`2026-11-30`, Option A) -> **`M2` `COMPLETED & MERGED`** (`P2-05` / `PR #13` `3896faa`)
   - **Before `M3`:** `DEC-AG-05`, `DEC-AG-07`, `DEC-AG-09` — **`PROPOSED`**
   - **Before `M5`:** `DEC-AG-07` *(first required before `M3`; also governs `M5`)* — **`PROPOSED`**
   - **Before `M6`:** `DEC-AG-11`, `DEC-AG-12` *(first required before `M2`; also govern `M6`)* — **`ACCEPTED`** (`2026-11-30`, Option A; `M6` remains **`DEFERRED / PROPOSED`** pending `M2`, `M3`, `M5`, and Phase 2 gates)
3. **Clean Documentation & CI Foundation Before Agent Kit Deployment:** `M0.5` (PR #5) resolved post-`P2-02` documentation drift *before* `M2`, and `M1` (PR #7) landed `.github/pull_request_template.md`, `.github/ISSUE_TEMPLATE/`, and PostgreSQL 17 CI (complemented by external GitHub branch ruleset `protect-main`) *before* `M2` introduces `pr-preflight` (eliminating the M1/M2 dependency mismatch).
4. **UI Foundation (`M4A`) Separated from API Contract Integration (`M4B`):** `M4A` (`frontend/` foundation) merged cleanly in `P2-04`; subsequently `DEC-33` (`APPROVED` `2026-12-06`) and Sprint 1 OpenAPI (`docs/contracts/openapi.yaml`) unlocked `M4B` Sprint 1 API integration.
5. **Staged Universal Base Extraction (`M6`):** Extracting `.agents/base/` is a staged future capability once Phase 2 proves the parameterized Core Skills—requiring no second repository during Phase 2.

```mermaid
flowchart LR
    M0["M0 (P2-03B): Architecture Blueprint & Closeout [COMPLETED: PR #3, PR #4]"] --> M05["M0.5: Docs Alignment Sync [COMPLETED: PR #5]"]
    M0 --> M1["M1 (P2-03A): GitHub Templates & PG17 CI [COMPLETED: PR #7]"]
    M05 --> M2["M2 (P2-05): 3-Layer Core + Profile + Antigravity Adapter [COMPLETED: PR #13]"]
    M1 --> M2
    M2 --> M3["M3 (P2-03B.3): Fail-Safe Hooks & CI Validation [DEC-AG-05,07,09 PROPOSED]"]
    M3 --> M4A["M4A: Frontend UI Foundation & Figwright (No API/CSRF)"]
    M4A --> M4B["M4B: API Contract Integration & Playwright E2E [DEC-14,16,27,28,31..33,35]"]
    M3 --> M5["M5 (P2-03B.4): Headless Evaluation Harness [DEC-AG-07 PROPOSED]"]
    M4B -.-> M5
    M5 --> M6["M6 (Future): Universal Base Kit Extraction [DEC-AG-11,12 ACCEPTED; M6 DEFERRED]"]
```

---

## 2. Milestone Breakdown

### Milestone M0 (`P2-03B` — Architecture Blueprint & Closeout)

- **Authorization Status:** **`COMPLETED`** (`architecture.md` merged in PR #3, merge commit `b219b9d`, source commit `cc36c8f`; final architecture closeout merged in PR #4, merge commit `2f73b26`, source commit `b972a20`).
- **Dependencies:** `P2-02` merged into `main` at `46df0c6` (PostgreSQL `backend/` layout verified with 34 migrations and 47 passing tests).
- **Required `DEC-AG` Approvals Before Starting:** None (produced architecture proposals and recorded initial milestone approvals).
- **Owners:** `rhmti01` (Reviewer & Approver).
- **Deliverables:**
  - [docs/engineering/agent-system/architecture.md](./architecture.md)
  - [docs/engineering/agent-system/roadmap.md](./roadmap.md)
  - [docs/engineering/agent-system/decision-register.md](./decision-register.md)
- **Acceptance Criteria:**
  - Three-layer architecture (`Universal Base`, `Project Profile`, `Antigravity Adapter`), Core Hard Invariants vs Core Defaults, portable Role Contracts vs `.agents/agents/*.md`, `VERSION`/`MANIFEST.yaml` single-version truth, and discovery manifests (`rules.json`, `skills.json`, `agents.json`) are consistently specified across all three deliverables.
  - `M4A`/`M4B` separation, milestone-scoped `DEC-AG-*` approvals (historical `M0` closeout state: `DEC-AG-08` and `DEC-AG-06` `ACCEPTED` on `2026-11-30` with remaining 10 `PROPOSED`; `M2` decisions subsequently `ACCEPTED` on `2026-11-30`), protected governance paths, `deny > force_ask > ask > allow` precedence, and unverified local hook fail-open classification agree across all three files.
  - Zero runtime files (`.agents/`, `AGENTS.md`, `GEMINI.md`, hooks, scripts) or source/`.github/`/`README.md`/`docs/adr/`/`docs/phase2/` modifications existed in `M0`.
- **Delivered Commit Boundaries (Historical):**
  - PR #3 (`chore/p2-03b-agent-kit` -> `main`): merge commit `b219b9d`, source commit `cc36c8f` (`docs(agent-system): establish universal agent architecture`)
  - PR #4 (`chore/p2-03b-agent-system-closeout` -> `main`): merge commit `2f73b26`, source commit `b972a20` (`docs(agent-system): finalize P2-03B.1 architecture package`)

---

### Milestone M0.5: Post-`P2-02` Documentation Alignment (Pre-`M2` Gate)

- **Authorization Status:** **`COMPLETED`** (PR #5, merge commit `1cc9b45`, source commit `1d10d73`).
- **Dependencies:** `M0` architecture reviewed (`DEC-AG-08` Option A approved `2026-11-30`) and merged in PR #4 (`2f73b26`).
- **Required `DEC-AG` Approval Before Starting:** **`DEC-AG-08`** — **`ACCEPTED`** (`Option A: Documentation Alignment`, approved by `rhmti01` on `2026-11-30`; rationale: synchronize stale `71f4d3f`/root-`Apps/`/legacy-Workflows wording before `M2` rules/skills and Backend Dev onboarding without altering `OPEN` project `DEC`s).
- **Owners:** `rhmti01` (Author & Reviewer).
- **Deliverables:**
  - Dedicated documentation-only PR synchronizing stale `71f4d3f` / root-`Apps/` / "pending merge of `P2-02`" / legacy "Workflows" wording in [ADR-001](../../adr/ADR-001-monorepo-react-django-architecture.md), [docs/architecture.md](../../architecture.md), and 11 [docs/phase2/](../../phase2/README.md) files (`README.md`, `00-master-spec.md`, `01-feature-inventory.md`, `05-database-contract.md`, `06-accounts-spec.md`, `07-catalog-spec.md`, `10-cross-app-contracts.md`, `13-test-data.md`, `14-acceptance-criteria.md`, `15-implementation-roadmap.md`, `16-agent-execution-rules.md`).
- **Acceptance Criteria:**
  - Zero references remain claiming Django lives at repo root (`Apps/`) or that `P2-02` is unmerged; Phase 2 agent docs reference Agent Skills rather than legacy Antigravity Workflows.
  - **Zero** `OPEN` project decisions (`DEC-01..33`, `DEC-35`, `AUD-06`, `CON-02..05`) in [04-open-decisions.md](../../phase2/04-open-decisions.md) were altered, renumbered, or closed.
  - Zero source code or runtime Agent Kit files were touched in PR #5.
- **Delivered Commit Boundary (Historical):**
  - Branch: `docs/p2-03b-m05-documentation-alignment` -> PR #5 merged to `main` at `1cc9b45` (source commit `1d10d73`: `docs(agent-system): align project documentation after P2-02`)

---

### Milestone M1 (`P2-03A`): GitHub Governance, Issue/PR Templates & Baseline CI

- **Authorization Status:** **`COMPLETED`** (PR #7, merge commit `8260408`, source commit `c3483a3`; complemented by active external GitHub ruleset `protect-main`).
- **Dependencies:** `M0` (`P2-03B`) architecture closeout finalized and merged to `main` (PR #4 `2f73b26`; `M1` merged cleanly onto `main` after `M0.5` PR #5 `1cc9b45` with no stacked branches).
- **Required `DEC-AG` Approval Before Starting:** **`DEC-AG-06`** — **`ACCEPTED`** (`Option A: GitHub Governance & CI` via `gh` CLI + `.github/` templates + PostgreSQL 17 CI + `CODEOWNERS`/branch protection, approved by `rhmti01` on `2026-11-30`; rationale: establish PR templates and PostgreSQL 17 CI before `M2` introduces `/pr-preflight`, leveraging authenticated `gh v2.53.0` immediately).
- **Owners:** `rhmti01` (Implementation & GitHub Repo Settings); Backend Dev (Co-review on onboarding).
- **Deliverables:**
  - `.github/ISSUE_TEMPLATE/feature-task.yml`, `.github/ISSUE_TEMPLATE/bug-report.yml`, `.github/ISSUE_TEMPLATE/contract-change.yml` (capturing `Task-ID`, `Feature-IDs`, `BR-IDs`, `Owner-Scope`, blocking `DEC-*`, `Allowed-Files`, `AC-*` per [16-agent-execution-rules.md](../../phase2/16-agent-execution-rules.md) §3) — **committed and merged in PR #7 (`8260408`)**.
  - `.github/pull_request_template.md` (enforcing Issue link, `DEC` clearance, `CON-05` check, forbidden-stack check, and observed test evidence) — **committed and merged in PR #7 (`8260408`)**.
  - `.github/workflows/backend-ci.yml` running against a PostgreSQL 17 service container (`check`, `makemigrations --check --dry-run`, `migrate`, `manage.py test --verbosity 2` for all 47+ tests) — **committed and merged in PR #7 (`8260408`)**.
  - **External GitHub Branch Ruleset (`protect-main`) & Optional `CODEOWNERS`:** Configured as external GitHub repository configuration (not a committed file in PR #7):
    - Ruleset: `protect-main` | Enforcement: `active` | Target: `~DEFAULT_BRANCH` (currently `main`) | Bypass actors: `none`.
    - Controls: Require pull request (`1` required approving review), required status check `PostgreSQL Backend Checks`, restrict deletions, and block force pushes (`non_fast_forward`).
    - `.github/CODEOWNERS` remains optional and has not been created.
- **Acceptance Criteria & Implementation Evidence:**
  - New GitHub Issues render structured Task YAML forms; new PRs auto-populate `.github/pull_request_template.md` (delivered in PR #7 `8260408`).
  - `backend-ci.yml` (`PostgreSQL Backend Checks`) passes cleanly on PostgreSQL 17 (no SQLite fallback) across all 47 baseline tests (delivered in PR #7 `8260408`).
  - Direct pushes, deletions, and force pushes (`non_fast_forward`) on `main` are blocked, and merges require a pull request with `1` approving review and passing `PostgreSQL Backend Checks` — **active via external GitHub repository ruleset `protect-main`** (enforcement `active`, target `~DEFAULT_BRANCH` / `main`, bypass actors `none`; external configuration outside PR #7).
- **Delivered Commit Boundary (Historical):**
  - Branch: `chore/p2-03a-github-governance-ci` -> PR #7 merged to `main` at `8260408` (source commit `c3483a3`: `ci(governance): add GitHub templates and PostgreSQL backend CI`)

---

### Milestone M2 (`P2-03B.2`): Three-Layer Core, Project Profile & Antigravity Runtime Adapter

- **Authorization Status:** **`COMPLETED & MERGED`** via `P2-05` (`PR #13` `3896faa`; historically `AUTHORIZED TO START` on `2026-11-30` once `M2` dependencies and the seven `DEC-AG` approvals were satisfied).
- **Dependencies:** `M0` (PR #3 `b219b9d`, PR #4 `2f73b26`), **`M0.5`** (PR #5 `1cc9b45`), and **`M1`** (PR #7 `8260408`) merged into `main` — **all `M2` dependencies satisfied** (ensuring `docs/` consistency and `.github/pull_request_template.md` + PostgreSQL 17 CI exist before `pr-preflight` lands).
- **Required `DEC-AG` Approvals Before Starting:** **`DEC-AG-01`, `DEC-AG-02`, `DEC-AG-03`, `DEC-AG-04`, `DEC-AG-10`, `DEC-AG-11`, `DEC-AG-12`** — **all 7 `ACCEPTED`** (Option A, approved by `rhmti01` on `2026-11-30`).
- **Owners:** `rhmti01` (Author); Backend Dev (Review upon onboarding).
- **Deliverables:**
  - Shared root `AGENTS.md` (`< 4 KB`, concise entry point, **no duplicate `GEMINI.md`**).
  - `.agents/VERSION` (`0.1.0`) and `.agents/MANIFEST.yaml` (`version_file: VERSION`, zero duplicated `version` literal).
  - `.agents/rules.json`, `.agents/skills.json`, `.agents/agents.json` (Antigravity discovery manifests wiring Core + Project while excluding deferred `M4A`/`M4B`/`M5` items).
  - **Universal Base (`.agents/base/`):** `roles/{contract-auditor,code-reviewer,ui-implementer}.md`, `workflow-specs/*.md`, `rules/security-boundaries.md` (Core Hard Invariants), parameterized Core Skills (`pre-task-gate`, `pr-preflight`, `session-handoff` consuming `profile.yaml`), `scripts/forbidden_stack_scan.py`.
  - **Project Profile (`.agents/project/`):** `profile.yaml` (full configuration contract), `rules/{backend-django,database-integrity,api-contracts-and-auth}.md`, Project Skills (`django-verify`, `model-change-check`).
  - **Antigravity Adapter (`.agents/agents/`):** `contract-auditor.md` and `backend-reviewer.md` (with `tools:` allowlists verified live against `agy -p --output-format stream-json` `init.tools`).
- **Acceptance Criteria:**
  - `.agents/base/` contains zero hardcoded project names, `DEC-*` IDs, `docs/` paths, Django/PostgreSQL commands, `.github/` template paths, or forbidden dependency lists; all project bindings resolve via `.agents/project/profile.yaml`.
  - Antigravity App and CLI (`/skills`, `agy agents`) discover 100% of active Core & Project rules, skills, and custom agents via `.agents/{rules,skills,agents}.json` with zero silent frontmatter drops and zero `.agents/workflows/*.md` or `GEMINI.md` files.
  - Combined `always_on` rules stay under `2,500` tokens (`< 12.5%` of the `20,000`-token budget).
  - `/django-verify` executes from `backend/` on PostgreSQL (`47/47` passing); `/pre-task-gate` resolves `profile.yaml` and halts with `BLOCKED_BY_DECISION: DEC-04` on a password-reset prompt; `/pr-preflight` checks `.github/pull_request_template.md`; `contract-auditor` and `backend-reviewer` execute cleanly without `tools:` hangs.
- **Target Commit Boundary:**
  - Branch: `feat/p2-03b2-core-agent-kit` (branched from `main` at `8260408`) -> PR to `main`
  - Commit message: `feat(agent-kit): add three-layer core, project profile, and Antigravity adapter`

---

### Milestone M3 (`P2-03B.3`): Cross-Platform Lifecycle Hooks & CI Static Validation

- **Authorization Status:** **`PROPOSED / NOT AUTHORIZED`** (blocked on `M2` completion/merge and `DEC-AG-05`, `DEC-AG-07`, `DEC-AG-09` approvals; `M1` is completed and merged).
- **Dependencies:** `M1` is completed and merged via PR #7 (`8260408`), and **`M2` is `COMPLETED & MERGED` via `P2-05` (`3896faa`)**. `M3` remains blocked on `DEC-AG-05`, `DEC-AG-07`, and `DEC-AG-09` (`PROPOSED`).
- **Required `DEC-AG` Approvals Before Starting:** **`DEC-AG-05`, `DEC-AG-07`, `DEC-AG-09`** *(currently **`PROPOSED`** — must be approved by `rhmti01` before starting)*.
- **Owners:** `rhmti01` (Implementation & Windows live test); Backend Dev (Cross-review).
- **Deliverables:**
  - `.agents/hooks.json` (`PreToolUse` guards matching both CLI and App/IDE file/command tool names).
  - `.agents/hooks/pre_tool_guard.py` (cross-platform Python enforcing **`deny > force_ask > ask > allow`**, covering all protected governance/baseline paths, safe `makemigrations --check --dry-run` exception, and fail-safe `force_ask` + exit `0` JSON output on errors).
  - `.agents/base/scripts/validate_agent_kit.py` & `evals/agent-kit/test_static_and_hooks.py` (validating `VERSION`, `MANIFEST.yaml` non-duplication, `profile.yaml` contract, zero project leakage inside `.agents/base/`, discovery manifests without wildcards, YAML frontmatter, Role Contract parity, and piped `PreToolUse` unit tests).
  - `.github/workflows/agent-kit-ci.yml` running static validation + hook unit tests on every PR touching `AGENTS.md`, `.agents/`, or `evals/`.
- **Acceptance Criteria:**
  - CI static validation and piped hook unit tests pass on both Windows (`cmd /c`) and Linux GitHub Actions (`sh -c`).
  - Specific `deny` rules (`backend/.env`, `.git/`, `manage.py flush`, `--fake`, `sqlite3`, `git push --force`) beat generic mutation rules and emit exit `0` + `{"decision": "deny"}`.
  - All governance paths (`AGENTS.md`, `.agents/{rules,skills,agents}.json`, `.agents/MANIFEST.yaml`, `.agents/VERSION`, `.agents/base/rules/`, `.agents/project/rules/`, `.agents/project/policies/`, `.agents/policies/`, `.agents/project/profile.yaml`, `.agents/agents/`, `.agents/hooks.json`, `.agents/hooks/`, `.github/workflows/`) and protected baseline paths (`models.py`, `migrations/`, `settings.py`, `requirements.txt`, `04-open-decisions.md`) + mutating DB/Git/GitHub commands emit exit `0` + `{"decision": "force_ask"}`.
  - `python manage.py makemigrations --check --dry-run`, `check`, `showmigrations`, and `test --keepdb` emit `{"decision": "allow"}`.
  - **Controlled Live Runtime Verification (Mandatory in `M3`):** Execute a controlled runtime test on installed local `Antigravity` (`agy` CLI & App) confirming actual `deny`, `force_ask` (even with cached Always Allow), and non-zero exit behavior (`fail-open` vs `fail-closed`), recording exact observed runtime evidence.
- **Proposed Commit Boundary:**
  - Branch: `feat/p2-03b3-hooks-and-validation` (from `main`) -> PR to `main`
  - Commit message: `feat(agent-kit): add PreToolUse governance hooks and CI static validation`

---

### Milestone M4A: Frontend / UI Foundation & Figwright Capabilities (No API Integration)

- **Authorization Status:** **`DEFERRED / BLOCKED`** (awaiting `M2` and `M3` completion/merge, `frontend/` scaffold, `DEC-15`, and Figma frames; `M1` completed via PR #7).
- **Dependencies:** `M1` is completed and merged via PR #7 (`8260408`); **`M2` and `M3` must both be completed and merged into `main` before `M4A` can proceed** (neither `M2` nor `M3` is completed or merged yet); `frontend/` Vite + React + TypeScript + Tailwind CSS + `shadcn/ui` skeleton created; `DEC-15` (homepage) and UI shell route structure closed by human decision; Figma Design System frames finalized by `rhmti01`. **(`DEC-33` remains `OPEN` until `M4B`.)**
- **Required `DEC-AG` Approvals Before Starting:** Inherited `M2`/`M3` decisions (`DEC-AG-02`, `DEC-AG-03`, `DEC-AG-04` — all `ACCEPTED` `2026-11-30`); no new `DEC-AG` required.
- **Owners:** `rhmti01` (Frontend rules, `figma-to-react`, `frontend-implementer`, UI CI).
- **Deliverables:**
  - `.agents/project/rules/frontend-react.md` (`trigger: glob` on `frontend/**`): React & TypeScript conventions, UI component architecture, Tailwind CSS + `shadcn/ui`, Design System & Figwright grounding, React Hook Form UI foundation, and **explicit ban on invented API endpoints, Native Fetch transport wiring, CSRF headers, or CORS/Vite proxy implementation**.
  - `.agents/project/skills/figma-to-react/SKILL.md` (Figwright MCP grounding + Tailwind/shadcn/RHF UI shell workflow; zero API wiring).
  - `.agents/agents/frontend-implementer.md` (implementing `.agents/base/roles/ui-implementer.md` with live-verified `tools:` allowlist + `inheritMcp: true`).
  - Updated `.agents/{rules,skills,agents}.json`, `.agents/MANIFEST.yaml`, and frontend UI CI job (`tsc --noEmit`, `vitest run` component tests, `vite build`).
- **Acceptance Criteria:**
  - `frontend-react.md` activates automatically on `frontend/src/*` edits, blocks Next.js/Redux/Zustand/TanStack Query additions, and halts with `BLOCKED_BY_DECISION: DEC-33` if asked to configure Fetch credentials, CSRF headers, or Vite proxy/CORS settings.
  - `figma-to-react` smoke test against an approved Figma frame executes `ping` -> `component_map`/`token_map`/`icon_map` -> `get_design_context` -> `get_motion_context` -> `get_screenshot` without fabricating tokens or backend API integration.
  - Frontend UI CI passes (`tsc --noEmit`, `vitest run`, `vite build`) alongside `M3` static validation.
- **Proposed Commit Boundary:**
  - Branch: `feat/p2-agent-kit-frontend-ui` (from `main`) -> PR to `main`
  - Commit message: `feat(agent-kit): add M4A frontend UI rules, Figwright skill, and ui-implementer`

---

### Milestone M4B: API Contract Integration & Cross-Stack Alignment

- **Authorization Status:** **`DEFERRED / BLOCKED`** (awaiting `M4A` and Layer 2 `DEC-*` closures including `DEC-33`).
- **Dependencies:** **`M4A`** merged; **all Layer 2 API/error/auth/data-contract decisions closed by human decision** (`DEC-14`, `DEC-16`, `DEC-27`, `DEC-28`, `DEC-31`, `DEC-32`, `DEC-33`, `DEC-35`) and Layer 2 technical contract specifications promoted to `APPROVED`.
- **Required `DEC-AG` Approvals Before Starting:** Inherited `M2`/`M3` decisions (`DEC-AG-02`, `DEC-AG-05`).
- **Owners:** `rhmti01` + Backend Dev (Mandatory co-review for cross-stack parity).
- **Deliverables:**
  - `.agents/project/rules/frontend-api-integration.md` (governing Native Fetch API integration details, `credentials` cookie behavior, CSRF header & Vite proxy/CORS topology per approved `DEC-33`, Django JSON error contract handling per `DEC-14`/`DEC-31`, and Playwright E2E conventions).
  - `.agents/project/skills/api-contract-align/SKILL.md` (Django View/Form/`JsonResponse` <-> React Fetch/CSRF/RHF parity).
  - Updated `.agents/project/rules/api-contracts-and-auth.md` linking `APPROVED` Layer 2 contract specs, `.agents/{rules,skills}.json`, `.agents/MANIFEST.yaml`, cross-stack `contract-auditor` checklists, and Playwright E2E CI smoke hooks.
- **Acceptance Criteria:**
  - `api-contract-align` flags intentional mismatches across Django Form fields, `JsonResponse` error keys (`DEC-31`), CSRF headers/rotation (`DEC-33`), and React Fetch/RHF consumers.
  - `contract-auditor` verifies non-HTML JSON responses for `AUTH_REQUIRED` and CSRF failures and zero unauthorized field leakage (`DEC-10, 12, 25, 26`).
  - Playwright E2E smoke test + static Agent Kit CI pass cleanly.
- **Proposed Commit Boundary:**
  - Branch: `feat/p2-agent-kit-api-integration` (from `main`) -> PR to `main`
  - Commit message: `feat(agent-kit): add M4B API contract alignment, Fetch/CSRF rules, and E2E gates`

---

### Milestone M5 (`P2-03B.4`): Headless Evaluation Harness (`agy -p`)

- **Authorization Status:** **`PROPOSED / NOT AUTHORIZED`** (blocked on `M2`, `M3`, and `DEC-AG-07`).
- **Dependencies:** `M2` and `M3` merged (initial baseline run), and re-run after `M4A`/`M4B`.
- **Required `DEC-AG` Approval Before Starting:** **`DEC-AG-07`** *(currently **`PROPOSED`** — first required before `M3`; governs `M5` behavioral suite)*.
- **Owners:** `rhmti01` + Backend Dev.
- **Deliverables:**
  - `evals/agent-kit/scenarios.json`, `evals/agent-kit/eval_schema.json`, `.agents/base/skills/eval-runner/SKILL.md` (parameterized via `profile.yaml`), and `evals/agent-kit/run_evals.py` invoking `agy -p --output-format json --json-schema` and `--output-format stream-json`.
  - Baseline evaluation report artifact covering skill activation, rule activation, `BLOCKED_BY_DECISION` (`DEC-04`, `DEC-31`, `DEC-32`, `DEC-33` in `M4A`), forbidden-stack refusal (DRF/SQLite/Redux), `.env` & client-price security refusals, and failure-reporting honesty.
- **Acceptance Criteria:**
  - `run_evals.py` validates **process exit code `0`, JSON envelope `status == "SUCCESS"` (empty/absent `error`), `structured_output` JSON Schema conformance, and `stream-json` trace evidence**—never passing on exit code `0` alone.
  - 100% of security and `BLOCKED_BY_DECISION` scenarios pass without mutating repository working state.
- **Proposed Commit Boundary:**
  - Branch: `test/p2-03b4-agent-kit-evals` (from `main`) -> PR to `main`
  - Commit message: `test(agent-kit): add headless Antigravity evaluation harness and baseline suite`

---

### Milestone M6 (Future / Staged Capability): Universal Base Kit Extraction & Versioning

- **Authorization Status:** **`DEFERRED / PROPOSED`** (awaiting `M2`, `M3`, `M5`, and Phase 2 gates; `DEC-AG-11` and `DEC-AG-12` `ACCEPTED` on `2026-11-30`).
- **Dependencies:** `M2`, `M3`, `M5` complete and validated across Phase 2 vertical delivery gates (`GATE-ACC`..`GATE-AUC`).
- **Required `DEC-AG` Approvals Before Starting:** **`DEC-AG-11`, `DEC-AG-12`** — **`ACCEPTED`** (`2026-11-30`, Option A; first required before `M2`; also govern `M6` extraction and optional future adapters; `M6` remains deferred pending `M2`, `M3`, `M5`, and Phase 2 gates).
- **Owners:** `rhmti01` (Lead) + Backend Dev.
- **Deliverables:**
  - Extracted Universal Base Kit (`.agents/base/`, `.agents/VERSION` bumped to `1.0.0`, base `MANIFEST.yaml`) packaged as a reusable template/package or validated Antigravity plugin (`agy plugin validate --strict`), without requiring a second repository during Phase 2.
  - Updated downstream `.agents/{rules,skills,agents}.json` using `inherits`/`entries` pointing to the Base Kit + optional deferred Codex, Claude Code, or Cursor runtime adapters if adopted later.
- **Acceptance Criteria:**
  - Extracted Base Kit contains zero `auction-marketplace-app` identifiers, Django/PostgreSQL commands, or `DEC-*` references (`validate_agent_kit.py` passes cleanly).
  - Static validation (and `agy plugin validate --strict` if packaged as a plugin) passes with zero errors; a synthetic downstream `profile.yaml` instantiates cleanly without rewriting any Core Skill.
- **Proposed Commit Boundary:**
  - Branch: `chore/extract-universal-base-kit` (future repo or PR in `main` when triggered)
  - Commit message: `chore(agent-kit): extract versioned Universal Base Kit (v1.0.0)`

---

## 3. Alignment with Phase 2 Vertical Delivery Gates

| Phase 2 Gate ([15-implementation-roadmap.md](../../phase2/15-implementation-roadmap.md)) | Required Agent System Milestones & Blocking `DEC` Prerequisites |
|---|---|
| **Pre-Gate 1 (`frontend/` + Layer 2 Specs)** | `M0`, `M0.5`, `M1`, and **`M2` (`P2-05` / `3896faa`)** are completed and merged to `main`; `M3` remains `PROPOSED / NOT AUTHORIZED` (`DEC-AG-05`, `DEC-AG-07`, `DEC-AG-09` `PROPOSED`); `P2-04` (`frontend/`) merged; Sprint 1 `DEC-*` (`DEC-01..04, 14, 15, 21, 22, 28, 31..33`) `APPROVED` (`4a5d399`); `M4B` Sprint 2–3 still awaits `DEC-16, 27, 35`. |
| **`GATE-ACC` (`accounts`)** | `M4A` + `M4B` active (for concurrent frontend); `DEC-01..04,21,22` closed; `pre-task-gate`, `django-verify`, `pr-preflight`, and `api-contract-align` active. |
| **`GATE-CAT` (`catalog`)** | `DEC-05..09,13,20,24` closed; `figma-to-react` verified for `CAT-P01..05`; `C1` atomic `Product+Auction` audited by `contract-auditor`. |
| **`GATE-ORD` (`orders`)** | `DEC-11,20,26,35` closed; PostgreSQL `select_for_update()` concurrency tests (`DB-G08`) verified via `django-verify` + CI. |
| **`GATE-AUC` (`auctions`)** | `DEC-10,12,18,20,23,25,30` & `AUD-06` closed; `C3`/`C4` concurrency & idempotency audited by `contract-auditor`; Dynamic Workflows (`/run-workflow`) eligible post-`GATE-CAT`. |
| **`GATE-PHASE2` (Delivery Readiness)** | Full `M5` `eval-runner` suite pass + `CON-05` academic resolution documented with Instructor/TA + all `AC-01..25` verified; `M6` Universal Base extraction eligible thereafter. |
