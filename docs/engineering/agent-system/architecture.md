# Engineering Agent System Architecture Blueprint (`P2-03B.1`)

- **Document ID:** `P2-03B.1-ARCH`
- **Revision:** `P2-03B.2.0` (`M2` Authorization Synchronization — `M0`, `M0.5`, `M1` Merged; `DEC-AG-01..04`, `DEC-AG-06`, `DEC-AG-08`, `DEC-AG-10..12` `ACCEPTED`)
- **Status:** `PARTIALLY APPROVED` (`M0`, `M0.5`, `M1` `COMPLETED` on `main`; `DEC-AG-01..04`, `DEC-AG-06`, `DEC-AG-08`, `DEC-AG-10..12` `ACCEPTED` on `2026-11-30`; `M2` `AUTHORIZED TO START`; `DEC-AG-05`, `DEC-AG-07`, `DEC-AG-09` remain `PROPOSED`)
- **Target Repository:** `rhmti01/auction-marketplace-app`
- **Primary Project Runtime:** Google Antigravity (`Antigravity App v2.35.0`, `Antigravity CLI agy v1.5.19`, `Antigravity IDE` verified locally on `2026-11-29`)
- **Canonical Architecture:** Three-Layer Universal Agent Architecture (`Universal Base` -> `Project Profile` -> `Runtime Adapters`; Antigravity adapter active, Codex / Claude Code / Cursor adapters deferred under `DEC-AG-11`)
- **Primary Author / Owner:** Abolfazl Rahmati (`rhmti01`) — Project Lead, Frontend & Design System
- **Co-Owner (Upcoming):** Second Developer — Backend, Django, PostgreSQL & Services
- **Sibling Deliverables:** [Implementation Roadmap](./roadmap.md) | [Decision Register](./decision-register.md)

> [!IMPORTANT]
> **Architecture & Synchronization Scope:** This document specifies the target Engineering Agent System for `auction-marketplace-app`. During `P2-03B.1` (`M0`, PR #3 `b219b9d` / PR #4 `2f73b26`), only the architecture package was created; subsequently, `M0.5` (PR #5 `1cc9b45`) synchronized existing architecture/Phase 2 docs and `M1` (PR #7 `8260408`) merged `.github/` governance templates and PostgreSQL 17 CI into `main`. As of `M2.01` documentation synchronization on `feat/p2-03b2-core-agent-kit`, no runtime Agent Kit files (`.agents/`, `AGENTS.md`, `GEMINI.md`, hooks, custom agents, or workspace MCP configs) have been created yet, and no existing backend code, models, migrations, settings, tests, ADRs, `README.md`, or `docs/phase2/` specifications are modified in this step.

---

## 1. Verified Baseline & Three-Layer Universal Architecture

### 1.1. Repository Baseline (`2026-11-29` Backend Verification; `2026-11-30` `M0`/`M0.5`/`M1` Merged Baseline at `8260408`)

Direct repository inspection on commit `46df0c6` (historical `P2-02` verification on `2026-11-29`) and current `main` at `8260408` (after `M0`, `M0.5`, and `M1` merges on `2026-11-30`) establishes the following exact baseline:

- **Git state:** PR #1 (`9df6432`, `docs/p2-01-architecture`), PR #2 (`46df0c6`, `chore/p2-02-backend-monorepo`), PR #3 (`b219b9d` / source `cc36c8f`, `M0` initial blueprint), PR #4 (`2f73b26` / source `b972a20`, `M0` architecture closeout), PR #5 (`1cc9b45` / source `1d10d73`, `M0.5` documentation alignment), and PR #7 (`8260408` / source `c3483a3`, `M1` GitHub governance templates and PostgreSQL 17 CI) are merged into `main`. Historical PostgreSQL and local tooling checks were executed on `chore/p2-03b-agent-kit` (`2026-11-29`); `M2` (`M2.01` documentation synchronization) starts on `feat/p2-03b2-core-agent-kit` branched from `8260408`.
- **Implemented backend (`backend/`):**
  - Python 3.14 (`backend/.venv/`), `Django==6.1.2`, `Pillow==13.0.0`, `psycopg[binary]==3.3.9`, `python-dotenv==1.2.4` ([requirements.txt](../../../backend/requirements.txt)).
  - PostgreSQL-only database configuration via `backend/.env` ([settings.py](../../../backend/config/settings.py), [`.env.example`](../../../backend/.env.example)); SQLite is discontinued with no fallback.
  - Five apps under `backend/apps/`: `core` (abstract `TimeStampedModel`, no migrations), `accounts` (`User` extending `AbstractUser` with unique `email` and nullable unique `phone_number`, 2 migrations), `catalog` (`Category`, `Product` with `CheckConstraint`s and `clean()`, 5 migrations), `auctions` (`Auction`, `Bid` with `CheckConstraint`s and `clean()`, 5 migrations), and `orders` (`Order` with `CheckConstraint`s and `clean()`, 4 migrations).
  - Total migrations: **34** (16 domain + 18 Django built-in), all `[X]` applied on `auction_marketplace_db`.
  - Admin configuration: `CustomUserAdmin`, `CategoryAdmin`, `ProductAdmin` (`is_available` read-only), `AuctionAdmin` (`finalized_at` read-only), and read-only `BidAdmin`/`OrderAdmin` (`has_add/change/delete_permission = False`), using Django's internal `DjangoTemplates` engine ([urls.py](../../../backend/config/urls.py) exposes `/admin/` only).
  - View layer: `backend/apps/{accounts,catalog,auctions,orders}/views.py` currently contain only default placeholder comments; zero user-facing views, forms, JSON endpoints, services, or seed scripts exist.
  - Historical automated baseline verification executed against PostgreSQL `test_auction_marketplace_db` (`2026-11-29`, prior to docs/CI-only merges):
    - `python manage.py check`: `0` issues (`0 silenced`).
    - `python manage.py makemigrations --check --dry-run`: `No changes detected`.
    - `python manage.py test --keepdb --verbosity 1`: **47/47 tests passing** (`accounts`: 5, `catalog`: 7, `auctions`: 7, `orders`: 10, `core`: 18).
- **Implemented GitHub Governance & CI (`.github/`, committed and merged via `M1` PR #7 `8260408`, source `c3483a3`):**
  - Structured YAML Issue Templates: [feature-task.yml](../../../.github/ISSUE_TEMPLATE/feature-task.yml), [bug-report.yml](../../../.github/ISSUE_TEMPLATE/bug-report.yml), [contract-change.yml](../../../.github/ISSUE_TEMPLATE/contract-change.yml).
  - Pull Request Template: [pull_request_template.md](../../../.github/pull_request_template.md).
  - PostgreSQL 17 CI Workflow: [backend-ci.yml](../../../.github/workflows/backend-ci.yml) (`check`, `makemigrations --check --dry-run`, `migrate`, `manage.py test --verbosity 2`; status check `PostgreSQL Backend Checks`).
- **Active External GitHub Branch Ruleset (`protect-main`, external repository configuration — not a committed file in PR #7):**
  - **Ruleset:** `protect-main` | **Enforcement:** `active` | **Target:** `~DEFAULT_BRANCH` (currently `main`) | **Bypass actors:** `none`.
  - **Enforced rules:** Require pull request (`1` required approving review), require status check `PostgreSQL Backend Checks`, restrict deletions, and block force pushes (`non_fast_forward`).
  - **`CODEOWNERS` status:** `.github/CODEOWNERS` remains optional and has not been created.
- **Planned / Not Yet Implemented:**
  - `frontend/` (React, Vite, TypeScript, React Router, Tailwind CSS, shadcn/ui, React Hook Form, Native Fetch API, Vitest, React Testing Library, Playwright).
  - Layer 2 technical API/UI specifications and resolution of `34` `OPEN` `DEC-*` items plus `AUD-06` and academic compliance conflict `CON-05` in [04-open-decisions.md](../../phase2/04-open-decisions.md).
  - Runtime Agent Kit (`AGENTS.md`, `.agents/`) — `M2` is `AUTHORIZED TO START` (not yet created in `M2.01`); `M3` hooks/static CI and `M5` behavioral evals remain pending.
  - Optional `.github/CODEOWNERS` (remains optional and has not been created; external `protect-main` ruleset is already active on GitHub).

### 1.2. Historical Pre-`M0.5` Documentation Drift (Resolved via `M0.5` PR #5)

- **Historical Pre-`M0.5` Observation (`2026-11-29`, at Git `46df0c6`):** Prior to `M0.5`, [ADR-001](../../adr/ADR-001-monorepo-react-django-architecture.md) and [docs/architecture.md](../../architecture.md) contained passages noting `chore/p2-02-backend-monorepo` as "pending review/merge" even after PR #2 (`46df0c6`) merged it, and [docs/phase2/README.md](../../phase2/README.md), [00-master-spec.md](../../phase2/00-master-spec.md), [01-feature-inventory.md](../../phase2/01-feature-inventory.md), [13-test-data.md](../../phase2/13-test-data.md), [15-implementation-roadmap.md](../../phase2/15-implementation-roadmap.md), and [16-agent-execution-rules.md](../../phase2/16-agent-execution-rules.md) contained `71f4d3f`/`P2-01` baseline passages referring to Django in the repo root (`Apps/`), pre-merge status, and legacy Antigravity "Workflows" rather than Skills.
- **Resolution (`M0.5` Completed via PR #5):** Following Project Lead approval of `DEC-AG-08` Option A (`2026-11-30`), **Milestone `M0.5` Documentation Alignment was completed and merged via PR #5** (`1cc9b45`, source `1d10d73`), synchronizing `ADR-001`, `docs/architecture.md`, and 11 `docs/phase2/` documents without altering any `OPEN` `DEC-*`, `AUD-06`, or `CON-*` item in [04-open-decisions.md](../../phase2/04-open-decisions.md).

The Agent System treats **actual source code + Git `main` + [README.md](../../../README.md) + `DEC-34`** as current filesystem reality (`backend/` is migrated and `.github/` governance/CI is active), while treating `docs/phase2/*` `DRAFT` domain specs as non-authoritative for code execution until Layer 2 approvals and `DEC-*` closures.

### 1.3. Three-Layer Universal Architecture & Four Operational Planes

The canonical architecture separates **portable engineering intelligence** from **project bindings** and **runtime-specific adapters**, anchored by a concise **shared repository entry point (`AGENTS.md`)** and keeping **Google Antigravity** as the active primary runtime for `auction-marketplace-app`:

1. **Layer 1 — Universal Base Architecture (`Core`, `.agents/base/`):** Runtime-neutral, project-agnostic **Core Hard Invariants**, **Core Defaults**, portable Agent Role Contracts, portable Workflow Specifications, portable parameterized Core Skills (`agentskills.io` standard) consuming `.agents/project/profile.yaml`, generic deterministic validators, and kit metadata (`.agents/VERSION`, `.agents/MANIFEST.yaml`). Contains **zero** project names, `DEC` IDs, `docs/` paths, Django/PostgreSQL commands, or GitHub template paths.
2. **Layer 2 — Project Profile (`auction-marketplace-app`, `.agents/project/` + `docs/` SSoT):** Declarative configuration (`.agents/project/profile.yaml`) and project-specific rules/skills/policies binding Core primitives to this repository's `docs/` (`ADR-001`, `04-open-decisions.md`, `05-database-contract.md`, `10/11/12/14/15/16`, `README.md`), two-developer ownership (`rhmti01` + Backend Dev), Django/PostgreSQL checks, React/Figwright UI grounding, and repository eval fixtures (`evals/agent-kit/`).
3. **Layer 3 — Runtime Adapters (Antigravity Active; Codex, Claude Code & Cursor Deferred):**
   - **Shared Repository Entry Point (`AGENTS.md` at repo root):** Concise, tool-readable repository entry point summarizing Core Hard Invariants, Project tech exclusions, and SSoT pointers (no duplicate `GEMINI.md` per `DEC-AG-01`).
   - **Antigravity Runtime Adapter (`.agents/` root bindings):** Native Antigravity discovery manifests (`.agents/rules.json`, `.agents/skills.json`, `.agents/agents.json`), Antigravity custom-agent YAML configs (`.agents/agents/*.md`), Antigravity lifecycle hooks (`.agents/hooks.json` + `pre_tool_guard.py`), and `agy -p` headless eval wiring.
   - **Deferred Runtime Adapters (`DEC-AG-11`):** Concrete Codex, Claude Code, and Cursor adapters are strictly deferred.

Cutting orthogonally across these three architectural layers are four preserved operational planes:

| Operational Plane | Layer 1: Universal Base (`Core`) | Layer 2: Project Profile (`auction-marketplace-app`) | Layer 3: Shared Entry & Antigravity Adapter |
|---|---|---|---|
| **A. Governance** | **Core Hard Invariants** (secret hygiene, evidence honesty, privacy, stop tokens) + **Core Defaults** (branch/PR/handoff patterns) + `VERSION` / `MANIFEST.yaml`. | `.agents/project/profile.yaml`, `ADR-001` stack locks, `04-open-decisions.md` (`DEC-01..35`, `AUD-06`, `CON-05`), `05-database-contract.md`, 2-dev PR/Issue ownership. | Shared root `AGENTS.md` (no `GEMINI.md`), `.agents/rules.json` loading `base/rules/` & `project/rules/`, GitHub Branch Protection + `CODEOWNERS` + `.github/`. |
| **B. Agent Intelligence** | Portable Role Contracts (`roles/*.md`), portable Workflow Specs (`workflow-specs/*.md`), parameterized Core Skills (`pre-task-gate`, `pr-preflight`, `session-handoff`, `eval-runner`). | Project Skills (`django-verify`, `model-change-check`, `M4A` `figma-to-react`, `M4B` `api-contract-align`) + `.agents/project/rules/*.md`. | `.agents/skills.json`, `.agents/agents.json`, `.agents/agents/*.md` bindings (live-verified `tools:` allowlists) + built-in `research` & `browser`. |
| **C. Automation** | Portable deterministic scripts (`base/scripts/`), hook policy contract schema, CI gate pattern. | Project `profile.yaml` bindings (`cd backend`, PostgreSQL 17, forbidden-deps list, Figwright MCP, `gh` CLI, M4A/M4B frontend checks). | `.agents/hooks.json` + `pre_tool_guard.py` (`deny > force_ask > ask > allow`, exit `0` JSON), Antigravity Permissions + Sandbox, GitHub Actions CI. |
| **D. Evaluation** | Frontmatter/manifest/version validator contracts, generic behavioral assertion schema. | Project scenario fixtures (`evals/agent-kit/`): `DEC-04` block, DRF/SQLite refusal, `.env`/client-price security tests, 47+ baseline tests. | `agy -p --output-format json --json-schema` verifying exit `0`, `status == "SUCCESS"`, `structured_output`, and `stream-json` traces. |

```mermaid
flowchart TB
    subgraph Shared["Shared Repository Entry Point (Runtime-Neutral Boundary)"]
        Entry["Root AGENTS.md (Concise Entry Point; NO GEMINI.md)"]
        DocsSSOT["Authoritative docs/ SSoT + GitHub Issues/Projects"]
    end

    subgraph L1["Layer 1: Universal Base Architecture (.agents/base/)"]
        BVer[".agents/VERSION + .agents/MANIFEST.yaml"]
        BInv["Core Hard Invariants + Core Defaults"]
        BRoles["roles/*.md (Portable Role Contracts)"]
        BWf["workflow-specs/*.md (Portable Workflow Specs)"]
        BSkills["skills/*/SKILL.md (Parameterized Core Skills) + scripts/"]
    end

    subgraph L2["Layer 2: Project Profile (.agents/project/)"]
        Prof["profile.yaml (Project Contract Values)"]
        PPol["project/rules/*.md + policies/ + evals/agent-kit/"]
        PSkills["project/skills/*/SKILL.md (django-verify, model-change-check, figma-to-react, api-contract-align)"]
    end

    subgraph L3["Layer 3: Antigravity Runtime Adapter (Active; Codex/Claude/Cursor Deferred)"]
        Manifests["Discovery Manifests: .agents/rules.json, skills.json, agents.json"]
        AgyAgents[".agents/agents/*.md (Verified Antigravity Bindings) + Built-ins (research, browser)"]
        AgyAuto[".agents/hooks.json (deny > force_ask > ask > allow) + Permissions/Sandbox + GitHub CI"]
    end

    DocsSSOT --> Entry
    DocsSSOT --> Prof
    L1 --> Prof
    Entry --> Manifests
    L1 --> Manifests
    L2 --> Manifests
    BRoles --> AgyAgents
    Manifests --> AgyAgents
    L3 --> AgyAuto
```

### 1.4. Policy Classification & Core vs. Project Ownership Boundaries

To ensure project customization never weakens universal safety, policies are stratified into four distinct tiers:

1. **Core Hard Invariants (Universal, Non-Overridable):** Universal safety and integrity rules that apply across all repositories. Project Policies **may strengthen** them, never weaken or bypass them:
   - Never read, print, exfiltrate, or commit `.env` files, credentials, private keys, or un-sanitized PII / production DB dumps.
   - Evidence honesty: never fabricate command execution, test passes, file contents, or compliance claims (including `CON-05`).
   - Privacy & authorization integrity: never expose unauthorized user data or bypass server-authoritative validation.
   - Stop discipline: halt with configured stop tokens (e.g., `BLOCKED_BY_DECISION`) rather than inventing missing requirements or decisions.
2. **Core Defaults (Overridable / Specializable by Project Profile):** Portable baseline conventions (e.g., default branch pattern, PR checklist structure, code review structure, session handoff format, eval cadence) that `.agents/project/profile.yaml` and Project Policies specialize.
3. **Project Policies (`.agents/project/` & `docs/` SSoT):** Domain- and stack-specific requirements for `auction-marketplace-app` (`ADR-001` forbidden dependencies, `DEC-01..35` / `AUD-06` / `CON-05` gates, `backend/` PostgreSQL-only execution, `M4A`/`M4B` boundaries, two-developer ownership). Bound by Core Hard Invariants.
4. **Runtime Enforcement (Technical Controls):** Enforceable mechanisms realizing the policies above inside and outside Antigravity (`PreToolUse` hooks `deny > force_ask > ask > allow`, Antigravity Permissions `Deny > Ask > Allow`, OS Terminal Sandbox, GitHub Branch Protection, `CODEOWNERS`, GitHub Actions CI).

| Boundary Area | Universal Base (`Core`) Owns | Project Profile (`auction-marketplace-app`) Owns | Shared Entry & Antigravity Adapter Own |
|---|---|---|---|
| **Policies & Invariants** | **Core Hard Invariants** + **Core Defaults** (parameterized via `profile.yaml` schema). | `profile.yaml` concrete bindings, `ADR-001` locks, `DEC-*`/`CON-05`/`AUD-06` gates, `docs/` SSoT links. | Root `AGENTS.md` entry point, Antigravity rule YAML `trigger` modes, `.agents/hooks.json`. |
| **Roles & Agents** | Portable Role Contracts (`roles/*.md`: capability class, non-goals, escalation, output schema). | Selecting the 3 lean roles for 2 devs (`contract-auditor`, `backend-reviewer`, `frontend-implementer`). | `.agents/agents/*.md` (`model`, `commandExecutionPolicy`, live-verified `tools:`), `.agents/agents.json`. |
| **Skills & Workflows** | Portable `workflow-specs/*.md`, Core Skills (`pre-task-gate`, `pr-preflight`, `session-handoff`, `eval-runner`), generic validators. | Project Skills (`django-verify`, `model-change-check`, `M4A` `figma-to-react`, `M4B` `api-contract-align`) + `evals/agent-kit/`. | `.agents/skills.json`, `/<skill>` slash discovery, optional post-`GATE-CAT` `/run-workflow` scripts. |
| **Precedence Guarantee** | Core Hard Invariants **cannot** be overridden downward. | Project Policies specialize Core Defaults and cannot weaken Core Hard Invariants. | Runtime Enforcement implements both without inventing policy decisions. |

### 1.5. Project Profile Contract, Discovery Manifests, `MANIFEST.yaml` & `VERSION`

#### Project Profile Configuration Contract (`.agents/project/profile.yaml`)
All Universal Base Core Skills (`pre-task-gate`, `pr-preflight`, `session-handoff`, `eval-runner`) and `.agents/base/workflow-specs/*.md` are written strictly against this Project Profile schema—never hardcoding `auction-marketplace-app` strings, `DEC-*` numbers, `docs/phase2/` paths, Django/PostgreSQL commands, `.github/` template paths, or forbidden dependency lists inside `.agents/base/`:

| Profile Contract Field | Type | Responsibility | Concrete `auction-marketplace-app` Binding |
|---|---|---|---|
| `project.name`, `project.team_size` | string, int | Project identity & collaboration scale | `auction-marketplace-app`, `2` (`rhmti01` + Backend Dev) |
| `ssot_docs` | map of paths | Authoritative architecture, domain, DB, and process docs | `docs/adr/ADR-001-...md`, `docs/phase2/04-open-decisions.md`, `05-database-contract.md`, `10..16`, `README.md` |
| `decision_gate` | object | Path to decision registry, blocking status value, required stop token | Registry: `docs/phase2/04-open-decisions.md`; block status: `OPEN`; stop token: `BLOCKED_BY_DECISION` |
| `workflow_order` | string[] | Ordered implementation stages / gates | `["accounts", "catalog", "orders", "auctions"]` |
| `git_governance` | object | Target branch, stacked-branch rule, commit style, PR template path | Target: `main`; `allow_stacked_branches: false`; Conventional Commits; `.github/pull_request_template.md` |
| `forbidden_dependencies` | map / string[] | Prohibited packages/patterns checked by `pr-preflight` scanner | Backend: `djangorestframework`, `sqlite3`; Frontend: `next`, `redux`, `zustand`, `@tanstack/react-query` |
| `verification_entrypoints` | map | Project-specific verification skills/commands invoked by generic gates | `backend: django-verify`, `schema: model-change-check`, `frontend: M4A/M4B suites` |
| `handoff_policy` | object | Storage mechanism & non-commit rule for session handoffs | `github_issue_comment_or_ephemeral_artifact`; `commit_handoff_files: false` |
| `evaluation_suite` | object | Path to project behavioral eval scenarios and schema | `scenarios: evals/agent-kit/scenarios.json`, `schema: evals/agent-kit/eval_schema.json` |

#### Antigravity Discovery Manifests (`rules.json`, `skills.json`, `agents.json`)
Official Antigravity discovery scans `.agents/rules/`, `.agents/skills/`, and `.agents/agents/` only **one level deep**, skipping nested directories unless explicitly declared in `.agents/rules.json`, `.agents/skills.json`, or `.agents/agents.json`. Using these native manifests connects the three layers cleanly:
- **`.agents/rules.json`:** Registers `entries` for `.agents/base/rules` and `.agents/project/rules` (1-level scan inside each, preserving YAML `trigger` frontmatter).
- **`.agents/skills.json`:** Registers `entries` for `.agents/base/skills` and `.agents/project/skills`, using exact `exclude` entries (no wildcards—Antigravity does not support `*` wildcards in manifests) for deferred skills prior to `M4A`, `M4B`, and `M5`.
- **`.agents/agents.json`:** Registers `.agents/agents` and selectively gates deferred agents (e.g., excluding `frontend-implementer.md` prior to `M4A`).
- **Transition to `M6`:** Once `.agents/base/` is extracted in `M6`, downstream manifests switch to `inherits` or external path `entries` without modifying `.agents/project/`.
- **Why `.agents/plugins.json` is deferred:** Workspace `.agents/` + `{rules,skills,agents}.json` operates natively across Antigravity App, CLI, and IDE without plugin-packaging overhead or `agy plugin validate` warnings on root `AGENTS.md`.

#### `VERSION` and `MANIFEST.yaml` Responsibilities (Single Version Source)
- **`.agents/VERSION` (Single Authoritative Version Source):** Plain-text file holding only the canonical SemVer string (e.g., `0.1.0` in `M2`, `1.0.0` at `M6` extraction). Placed inside `.agents/` so it versions the Agent Kit independently of the marketplace application.
- **`.agents/MANIFEST.yaml` (Declarative Kit Registry — NOT Runtime Auto-Loaded):** Records `kit_id`, `schema_version`, **`version_file: VERSION`** (pointer only; **never duplicates a literal `version:` key**), layer paths (`base`, `project`, `adapters.antigravity`), component inventories, and runtime targets (`antigravity_cli >= 1.5.19`, `antigravity_app >= 2.35.0`; `codex`/`claude_code`/`cursor` marked `status: deferred`). Antigravity does not auto-load `MANIFEST.yaml` or `VERSION`; CI validation (`M3`) enforces SemVer validity, absence of duplicate version keys, and path existence.

#### Staged Universal Base Kit Extraction (`M6`)
Extracting `.agents/base/`, `.agents/VERSION`, and base `MANIFEST.yaml` into a reusable standalone kit or validated Antigravity plugin (`agy plugin validate --strict`) is a **staged capability (`M6`)**, not an immediate requirement to create a second repository during Phase 2. Because Core Skills and Portable Workflow Specs consume `.agents/project/profile.yaml` via the Project Profile contract rather than hardcoding project identifiers, `M6` extraction requires **zero rewriting of Core Skills**.

#### Target Monorepo Agent System Layout (`.github/` Merged in `M1`; Runtime Agent Kit Pending `M2`–`M5`)

```text
auction-marketplace-app/
├── AGENTS.md                              # Shared concise repository entry point (< 4 KB; NO duplicate GEMINI.md) [M2]
├── .agents/
│   ├── VERSION                            # Single authoritative SemVer for the Agent Kit (M2)
│   ├── MANIFEST.yaml                      # Declarative kit registry referencing VERSION (M2; not auto-loaded)
│   ├── rules.json                         # Antigravity discovery manifest -> base/rules + project/rules (M2)
│   ├── skills.json                        # Antigravity discovery manifest -> base/skills + project/skills (M2)
│   ├── agents.json                        # Antigravity discovery manifest -> agents/ + selective gating (M2)
│   ├── hooks.json                         # Antigravity PreToolUse guards: deny > force_ask > ask > allow (M3)
│   ├── hooks/
│   │   └── pre_tool_guard.py              # Cross-platform Python stdin/stdout hook runner, always exit 0 (M3)
│   ├── base/                              # LAYER 1: Universal Base Architecture (future M6 extraction root)
│   │   ├── roles/                         # Portable Role Contracts (contract-auditor, code-reviewer, ui-implementer)
│   │   ├── workflow-specs/                # Portable Workflow Specs (NOT legacy Antigravity .agents/workflows/)
│   │   ├── rules/                         # Universal Core Hard Invariant & Core Default rules
│   │   ├── skills/                        # Parameterized Core Skills (pre-task-gate, pr-preflight, session-handoff, eval-runner[M5])
│   │   └── scripts/                       # Portable deterministic validators & profile-driven diff scanner
│   ├── project/                           # LAYER 2: Project Profile (`auction-marketplace-app`)
│   │   ├── profile.yaml                   # Project Profile configuration contract binding Core to docs/ & stacks (M2)
│   │   ├── policies/                      # Reserved optional project policy supplements (protected path in M3)
│   │   ├── rules/                         # Project rules (backend-django, database-integrity, api-contracts-and-auth, frontend-react[M4A], frontend-api[M4B])
│   │   └── skills/                        # Project skills (django-verify, model-change-check, figma-to-react[M4A], api-contract-align[M4B])
│   └── agents/                            # LAYER 3: Antigravity Custom Agent YAML bindings (implementing base/roles/)
│       ├── contract-auditor.md            # Verified read-only tools allowlist (M2)
│       ├── backend-reviewer.md            # Sandbox Django/PostgreSQL reviewer (M2)
│       └── frontend-implementer.md        # React/shadcn/Figwright UI specialist [Deferred to M4A]
├── .github/                               # Authoritative GitHub governance & CI [M1 — Merged in PR #7 (8260408)]
│   ├── ISSUE_TEMPLATE/                    # bug-report.yml, contract-change.yml, feature-task.yml [Merged in PR #7]
│   ├── pull_request_template.md           # PR checklist, DEC/CON-05 clearance, and test evidence [Merged in PR #7]
│   └── workflows/
│       └── backend-ci.yml                 # PostgreSQL 17 Django CI workflow [Merged in PR #7]
└── evals/                                 # Project Agent Kit static CI tests [M3] + headless agy -p evals [M5]
    └── agent-kit/
```

---

### 1.6. Component-by-Component Specification Matrix

| Component & Layer | Why Needed & Real Project Problem Solved | Native Antigravity Support | Exact Target Location | Dependencies | Verification Method | Timing (`Now` vs. `Deferred`) |
|---|---|---|---|---|---|---|
| **Root `AGENTS.md`** *(Shared Entry Point)* | Shared concise entry point enforcing Core Hard Invariants, `ADR-001` exclusions, `DEC` stop rule, and `docs/` SSoT pointers without duplicating `GEMINI.md`. | **Native (`always_on`)** — plain Markdown, no frontmatter. | `AGENTS.md` | `M0`, `M0.5`, `M1` (all merged), `DEC-AG-01` (**`ACCEPTED`** `2026-11-30`, Option A) | Inspect loaded rules in App/CLI; CI size/token budget check (`<= 4 KB` target, `< 24 KB` cap). | **Needed in `M2` (Authorized to Start)** |
| **`.agents/VERSION` & `.agents/MANIFEST.yaml`** *(Core Metadata)* | Single SemVer truth (`VERSION`) + declarative three-layer inventory (`MANIFEST.yaml` via `version_file: VERSION`) enabling CI checks and `M6` extraction without version drift. | **Declarative Only** — not auto-loaded by Antigravity. | `.agents/VERSION`, `.agents/MANIFEST.yaml` | `M0` (merged), `DEC-AG-12` (**`ACCEPTED`** `2026-11-30`, Option A) | CI validator checks valid SemVer, zero duplicate `version` key in `MANIFEST.yaml`, and all declared paths exist. | **Needed in `M2` (Authorized to Start)** |
| **`.agents/project/profile.yaml`** *(Project Profile Contract)* | Supplies project name, `docs/` SSoT paths, `DEC` registry rules, branch/PR conventions, forbidden dependencies, and verification entrypoints so Core Skills stay 100% portable. | **Consumed by Skills/Scripts** — not auto-injected into prompt. | `.agents/project/profile.yaml` | `M0`, `M0.5`, `M1` (all merged), `DEC-AG-02`, `DEC-AG-12` (**`ACCEPTED`** `2026-11-30`, Option A) | CI schema check verifies every referenced doc/template/skill path exists; Core Skill check confirms zero hardcoded project strings in `.agents/base/`. | **Needed in `M2` (Authorized to Start)** |
| **Discovery Manifests (`rules.json`, `skills.json`, `agents.json`)** *(Adapter)* | Wires two-level `.agents/base/` and `.agents/project/` folders past Antigravity's 1-level scan limit and excludes deferred `M4A`/`M4B`/`M5` items cleanly. | **Native Discovery Manifests** (`entries`, `inherits`, `include_only`, `exclude`). | `.agents/rules.json`, `.agents/skills.json`, `.agents/agents.json` | `M0` (merged), `DEC-AG-02` (**`ACCEPTED`** `2026-11-30`, Option A) | CI JSON schema + path existence + no-wildcard check; verify `/skills` and `/agents` list expected items. | **Needed in `M2` (Authorized to Start)** |
| **Core & Project Rules** *(Core + Project)* | Separates Core Hard Invariants (`security-boundaries.md`) from Project glob/model-triggered rules (`backend-django.md`, `database-integrity.md`, `api-contracts-and-auth.md`, `M4A` `frontend-react.md`, `M4B` `frontend-api-integration.md`), solving Antigravity's upward-only traversal. | **Native (`trigger: always_on \| glob \| model_decision`)** | `.agents/base/rules/*.md`, `.agents/project/rules/*.md` | `M0`, `M0.5` (merged), `rules.json` (`M4A`/`M4B` rules deferred) | CI YAML frontmatter check (`snake_case` `trigger`, string `globs`), `always_on` budget `< 2,500` tokens; test file-open activation. | **Core/Backend in `M2` (Authorized); Frontend UI in `M4A`; API in `M4B`** |
| **Portable Workflow Specs** *(Core)* | Runtime-neutral lifecycle specs consuming `profile.yaml` gates, distinct from deprecated legacy `.agents/workflows/*.md`. | **Conceptual / Docs** — not `.agents/workflows/*.md`. | `.agents/base/workflow-specs/*.md` | `M0` (merged), `DEC-AG-02` (**`ACCEPTED`** `2026-11-30`, Option A) | Referenced by Core Skills; CI verifies zero `.agents/workflows/*.md` files and zero hardcoded project IDs inside `base/`. | **Needed in `M2` (Authorized to Start)** |
| **Parameterized Core Skills (`pre-task-gate`, `pr-preflight`, `session-handoff`)** *(Core)* | Portable procedures reading `profile.yaml` for decision gates, PR template/forbidden-dep checks, and session handoffs without hardcoding project paths or Django commands. | **Native (`SKILL.md` + `/<name>`)** | `.agents/base/skills/*/SKILL.md` | `M0`, `M0.5`, **`M1`** (merged; `.github/pull_request_template.md` active), `DEC-AG-02`, `DEC-AG-10` (**`ACCEPTED`** `2026-11-30`, Option A) | CLI `/skills` check; `/pre-task-gate` reads `profile.yaml` -> stops with `BLOCKED_BY_DECISION: DEC-04`; `/pr-preflight` scans diff using `profile.yaml`. | **Needed in `M2` (Authorized to Start)** |
| **Backend Project Skills (`django-verify`, `model-change-check`)** *(Project)* | Houses project-specific Django/PostgreSQL commands (`cd backend`, `test_auction_marketplace_db`, `makemigrations --check --dry-run`) and `05-database-contract.md` §6 `Model Change Request` checks. | **Native (`SKILL.md` + `scripts/`)** | `.agents/project/skills/*/SKILL.md` | `M0`, `M0.5` (merged), `backend/.venv/` + PostgreSQL | Run `/django-verify` and confirm 47/47 tests + 0 pending migrations; verify `model-change-check` blocks unapproved schema edit. | **Needed in `M2` (Authorized to Start)** |
| **Frontend UI Skill (`figma-to-react`)** *(Project, `M4A`)* | Guides React/TS, Tailwind, shadcn/ui, Figwright Design System grounding, and React Hook Form UI foundation with **zero invented API/CSRF/CORS/proxy code**. | **Native (`SKILL.md`)** | `.agents/project/skills/figma-to-react/SKILL.md` | **M4A:** `M1` merged (PR #7); `M2` and `M3` must be completed and merged; `frontend/` scaffold, `DEC-15` (and `DEC-28` client UI routes if used), Figma frames | Smoke test against approved Figma frame (`ping` -> `component_map`/`token_map`/`icon_map` -> `get_design_context` -> `get_motion_context` -> `get_screenshot`) + confirm zero API/CSRF code invented. | **Deferred to M4A** |
| **API Contract Alignment Skill (`api-contract-align`)** *(Project, `M4B`)* | Aligns Django View/Form/`JsonResponse` with Native Fetch, `credentials`, CSRF headers/topology (`DEC-33`), Django JSON error mapping (`DEC-14`/`DEC-31`), and Playwright E2E. | **Native (`SKILL.md`)** | `.agents/project/skills/api-contract-align/SKILL.md` | **M4B:** `M4A` merged + `DEC-14,16,27,28,31..33,35` closed + `APPROVED` Layer 2 specs | Cross-stack parity test catching mismatched JSON error fields or missing CSRF headers + Playwright smoke test. | **Deferred to M4B** |
| **Portable Role Contracts** *(Core)* | Runtime-neutral contracts (`contract-auditor`, `code-reviewer`, `ui-implementer`) defining mandate, capability class, Core Hard Invariants, and output format. | **Conceptual / Portable** | `.agents/base/roles/*.md` | `M0` (merged), `DEC-AG-03` (**`ACCEPTED`** `2026-11-30`, Option A) | CI parity check ensuring every `.agents/agents/*.md` references a Portable Role Contract and respects Core Hard Invariants. | **Needed in `M2` (Authorized to Start)** |
| **Antigravity Custom Agents (`contract-auditor`, `backend-reviewer`, `frontend-implementer`)** *(Adapter)* | Concrete `.agents/agents/*.md` bindings using live-verified tool names (`agy` `init.tools`) + built-ins (`research`, `browser`). | **Native (`.agents/agents/*.md`)** | `.agents/agents/*.md` | `M2` (`contract-auditor`, `backend-reviewer`, `DEC-AG-03` **`ACCEPTED`** `2026-11-30`); `M4A` (`frontend-implementer`) + live `agy` check | `agy agents` listing + live smoke run confirming zero hangs on `tools:` allowlist. | **2 in `M2` (Authorized); 1 in `M4A`** |
| **Lifecycle Hooks (`.agents/hooks.json` + `pre_tool_guard.py`)** *(Adapter)* | Cross-platform Python `PreToolUse` guards enforcing deterministic `deny > force_ask > ask > allow` precedence across protected governance/baseline paths and commands, exiting `0` with valid JSON. | **Native (`.agents/hooks.json`, `type: "command"`)** | `.agents/hooks.json`, `.agents/hooks/pre_tool_guard.py` | `M1` (merged in PR #7) + `M2` (must be completed and merged), `DEC-AG-05`, `DEC-AG-09` (`PROPOSED`) | Pipe unit tests (`deny`, `force_ask`, `ask`, `allow`, safe `makemigrations --check --dry-run`) + **controlled live `M3` runtime test** on `agy` / Antigravity App. | **Needed in M3** |
| **GitHub Governance & CI** *(External Enforcement)* | Unbypassable platform enforcement: Issue Forms, PR template, PostgreSQL 17 `backend-ci.yml`, active external GitHub ruleset `protect-main` (`1` review + `PostgreSQL Backend Checks` + no deletions/force pushes, bypass `none`), optional `CODEOWNERS` (not created). | **GitHub Platform + `gh` CLI** | Committed in PR #7: `.github/ISSUE_TEMPLATE/*`, `.github/pull_request_template.md`, `.github/workflows/backend-ci.yml`; External GitHub config: ruleset `protect-main` | `M0` (`2f73b26`) + `M0.5` (`1cc9b45`) merged on `main`, `DEC-AG-06` (**`ACCEPTED`** `2026-11-30`, Option A) | PR template renders, `PostgreSQL Backend Checks` passes 47+ PostgreSQL tests, external `protect-main` ruleset active on `~DEFAULT_BRANCH` (`main`, bypass actors `none`). | **`COMPLETED` in `M1` (PR #7 `8260408`, source `c3483a3` committed `.github/` templates/CI; external ruleset `protect-main` `active`; optional `CODEOWNERS` not created)** |
| **Evaluation Harness (`evals/agent-kit/` + `eval-runner`)** *(Evaluation)* | CI static checks (`M3`) + parameterized headless `agy -p` behavioral evals (`M5`) asserting exit `0`, `status == "SUCCESS"`, `structured_output`, and `stream-json` traces. | **CI Python + Headless `agy -p`** | `evals/agent-kit/`, `.agents/base/skills/eval-runner/SKILL.md` | M2, `DEC-AG-07` (`PROPOSED`; required before `M3` static CI & `M5` behavioral suite) | CI passes static/hook suite (`M3`); `eval-runner` verifies behavioral JSON status, schema & traces (`M5`). | **Static in M3; Behavioral in M5** |
| **Universal Base Extraction (`M6`) & Deferred Adapters** *(Future)* | Extracts `.agents/base/`, `VERSION` (`1.0.0`), and base `MANIFEST.yaml` into a standalone kit/plugin and optionally adds Codex/Claude/Cursor adapters. | **Optional Plugin / Template (`agy plugin validate`)** | Future external kit / optional plugin | `M2`, `M3`, `M5`, Phase 2 gates, `DEC-AG-11`, `DEC-AG-12` (**`ACCEPTED`** `2026-11-30`, Option A) | `agy plugin validate --strict` (if plugin) + clean downstream `profile.yaml` instantiation test without rewriting Core Skills. | **Deferred to M6** |

---

## 2. Governance Architecture & Security Boundaries

### 2.1. Source of Truth (SSoT) and Documentation Ownership

Every category of truth retains **exactly one authoritative owner**. Neither Core nor Project Agent Kit files duplicate `docs/` tables or schemas; `.agents/project/profile.yaml` and Project rules cite canonical paths and IDs:

| Knowledge Domain | Single Source of Truth (Authoritative Owner) | Human Owner | Agent System Role |
|---|---|---|---|
| **Task Backlog, Priority & Assignment** | GitHub Issues & GitHub Projects | `rhmti01` (Lead) + Backend Dev | Read Issue ID/scope; never invent unscheduled tasks or mirror tasks in Linear. |
| **Approved Tech Stack & Exclusions** | [ADR-001](../../adr/ADR-001-monorepo-react-django-architecture.md) | `rhmti01` | Bound in `profile.yaml` (`forbidden_dependencies`); enforced via rules + `pr-preflight`. |
| **Database Schema & Baseline State** | `backend/apps/*/models.py`, migrations, & [05-database-contract.md](../../phase2/05-database-contract.md) (summarized in [data-model.md](../../data-model.md)) | Backend Dev + Lead review | Enforce `Model Change Request` via `database-integrity.md` & `model-change-check`. |
| **Open Decisions, Conflicts & Academic Compliance** | [04-open-decisions.md](../../phase2/04-open-decisions.md) (`DEC-01..35`, `AUD-06`, `CON-01..05`) | `rhmti01` (and Instructor/TA for `CON-05`) | Referenced via `profile.yaml` (`decision_gate`); enforced via `pre-task-gate` & `api-contracts-and-auth.md`. |
| **Domain Business Rules & Permissions** | [02-business-rules.md](../../phase2/02-business-rules.md), [03-roles-permissions.md](../../phase2/03-roles-permissions.md), [processes/](../../processes/direct-purchase.md) | Shared (Backend enforces, Frontend mirrors UX) | Cite `BR-*` / `FR-*` IDs; never duplicate rule prose into `.agents/`. |
| **Phase 2 App Specs & Acceptance Criteria** | `docs/phase2/06..14` + future Layer 2 contracts (once `APPROVED`) | Shared | Enforce `DRAFT` vs `APPROVED` gate (`16-agent-execution-rules.md` §2). |
| **Visual Design System & UI Screens** | Figma File(s) accessed via Figwright MCP (`get_design_context`, `component_map`, `token_map`) | `rhmti01` | Ground React UI components in Figwright outputs (`M4A` `figma-to-react`). |
| **Agent Architecture, Roadmap & Kit Metadata** | [architecture.md](./architecture.md), [roadmap.md](./roadmap.md), [decision-register.md](./decision-register.md), `.agents/VERSION`, `.agents/MANIFEST.yaml` | `rhmti01` | Govern three-layer separation, lifecycles, and versioning cleanly. |

### 2.2. Instruction Hierarchy & Precedence

1. **Authoritative Platform & Repository Controls (GitHub Branch Protection, `CODEOWNERS` / Peer PR Review, GitHub Actions CI):** Unbypassable server-side repository gates regardless of local editor or shell tooling.
2. **OS Terminal Sandbox & Antigravity Permission Engine (`Deny > Ask > Allow`):** Container/filesystem/network restrictions and explicit user permission lists.
3. **Deterministic Lifecycle Hooks (`.agents/hooks.json` `PreToolUse` with precedence `deny > force_ask > ask > allow`):** Synchronous workspace guards inspecting matching tool calls before execution.
4. **Core Hard Invariants (Universal, Non-Overridable):** Secret/PII protection, evidence honesty, privacy boundaries, and `BLOCKED_*` stop discipline—never weakened by any Project Policy or prompt.
5. **Human Decisions & Open Decision Locks ([04-open-decisions.md](../../phase2/04-open-decisions.md)):** An `OPEN` `DEC-*`, `AUD-06`, or `CON-05` item immediately halts dependent implementation (`BLOCKED_BY_DECISION`).
6. **Project Policies & Specializations (`.agents/project/profile.yaml`, `.agents/project/rules/*.md`, manifest `exclude`/`include_only`):** Specialize **Core Defaults** and enforce project-specific constraints (`ADR-001`, `M4A`/`M4B` boundaries) while honoring Core Hard Invariants.
7. **Always-On Entry Point & Universal Rules (`AGENTS.md`, `security-boundaries.md`):** Concise shared entry point (no duplicate `GEMINI.md`), kept `< 2,500` tokens total (`< 12.5%` of Antigravity's `20,000`-token `always_on` budget and well under the `24 KB` per-file cap).
8. **Contextual Rules (`.agents/{base,project}/rules/*.md` via `.agents/rules.json`):** Activated on demand by `glob` or `model_decision`.
9. **Antigravity Custom Agent Config (`.agents/agents/*.md` implementing `.agents/base/roles/*.md`):** Binds portable Role Contract to verified Antigravity tool allowlist and policy.
10. **On-Demand Skills (`SKILL.md` via `.agents/skills.json`):** Progressive disclosure (`name` + `description` upfront; body read on match or `/<skill>`).
11. **Turn Prompt & GitHub Issue Scope:** Immediate work inside `Allowed-Files`, constrained by all layers above.

### 2.3. Five-Layer Security Boundary Model, `deny > force_ask > ask > allow`, and Hook Verification Status

The architecture enforces defense-in-depth across five explicit boundaries—never pretending Markdown policies or Antigravity Hooks alone are unbypassable:

| Security Layer | Mechanism | What It Enforces | Known Limitation / Bypass Surface | Mitigation & Authoritative Backup |
|---|---|---|---|---|
| **1. Markdown Guidance** | `AGENTS.md`, `.agents/{base,project}/rules/*.md`, `SKILL.md` | Core Hard Invariants, `ADR-001` exclusions, `BLOCKED_BY_DECISION`, `M4A` no-API rule. | **Advisory only:** models can drift in long contexts; non-Antigravity tools ignore `.agents/`. | Keep `always_on` concise; back up every hard boundary with Hooks + CI + human PR review. |
| **2. Antigravity Runtime Permissions** | `Deny > Ask > Allow`, presets (`Request Review`, `Default`, `Auto`, `Turbo`) | Host-enforced action lists for `read_file`, `write_file`, `command`, `read_url`, `execute_url`, `download_url`, `mcp`. | Local workstation config; `Ask` respects cached "Always Allow"; `Turbo` disables prompts/sandbox. | Recommend `Default` or sandboxed `Auto` (`DEC-AG-09`) + standing `Deny` rules; use `force_ask` in hooks for non-cacheable gates. |
| **3. Lifecycle Hooks (`PreToolUse`)** | `.agents/hooks.json` -> `pre_tool_guard.py` | Repo-committed pattern checks enforcing `deny > force_ask > ask > allow` on tool arguments. | **Cannot prevent arbitrary shell-command bypasses** (e.g., obfuscated scripts/one-liners inside `run_command`), Antigravity-only, bypassed outside Antigravity. | Pair with OS Sandbox + GitHub CI/PR controls; verify fail-open behavior in `M3`. |
| **4. OS Terminal Sandbox** | Linux namespaces, macOS `sandbox-exec`, Windows AppContainer | Blocks `.env`/`~/.ssh`, isolates filesystem mounts, limits outbound network to `read_url` grants. | Windows sandbox requires Win 11 `24H2+` Aug 2026+ update (else `agy` falls back unsandboxed); unsandboxed host commands bypass container. | Never rely on sandbox alone for `.env` or DB integrity; enforce `.gitignore` + `PreToolUse` `deny`. |
| **5. GitHub Branch Protection & CI** | Active external ruleset `protect-main` on `~DEFAULT_BRANCH` (`main`: require PR, `1` approving review, `PostgreSQL Backend Checks`, restrict deletions, block `non_fast_forward`, bypass actors `none`), optional `CODEOWNERS` (not created), `.github/workflows/*.yml` | Unbypassable PR gate, PostgreSQL 17 tests, migration checks, static Agent Kit validation (`M3`). | Runs at PR/push boundary rather than blocking local edits in real time. | Mandatory human review + green `PostgreSQL Backend Checks` enforced by `protect-main` before any merge into `main`. |

#### Official Antigravity `PreToolUse` Decision Semantics & Precedence (`hooks.md`)
Deterministic evaluation order inside `pre_tool_guard.py` is strictly **`deny > force_ask > ask > allow`** (specific `deny` patterns evaluate before generic mutation patterns):
- **`deny`:** Hard blocks execution immediately (cannot be overridden by cached permissions or presets).
- **`force_ask`:** **Always prompts the user for explicit confirmation, ignoring cached "Always Allow" grants.** Required for every governance-critical path edit and state-mutating DB/Git/GitHub command so one cached click never authorizes silent future changes.
- **`ask`:** Prompts the user for confirmation unless previously covered by a cached "Always Allow" rule. Reserved for low-blast-radius, intentionally cacheable confirmations.
- **`allow`:** Permits execution to continue to remaining hooks / Antigravity's default permission preset (used for explicitly safe read-only verification exceptions such as `manage.py makemigrations --check --dry-run`).

> [!NOTE]
> **Hook Failure Evidence Classification (`P2-03B.1` Honesty Rule):** Official Antigravity plugin documentation (`docs/build-plugins.md`) states that plugin command hooks *"must exit with code `0` and write a JSON response object to `stdout` ... Any non-zero exit code is logged as a hook execution error and ignored (failing open)."* However, `docs/hooks.md` does not explicitly restate fail-open behavior for workspace `.agents/hooks.json`, and **live runtime hook behavior on installed `Antigravity App v2.35.0` / `agy v1.5.19` is UNVERIFIED during `P2-03B.1`** (since workspace `.agents/hooks.json` is forbidden in this stage). Milestone `M3` **requires a controlled live runtime verification test** confirming exact `deny`, `force_ask`, and non-zero exit behavior on local `Antigravity` before relying on hooks.

### 2.4. Two-Developer Ownership, Protected Governance Paths & Approval Matrix

- **Abolfazl Rahmati (`rhmti01` — Project Lead & Frontend/UI Owner):** Owns `frontend/` (React, Vite, TS, Tailwind, shadcn/ui, React Hook Form, Playwright), Figma Design System, Figwright MCP usage, Agent System architecture, `.github/` CI setup, and final merge governance on `main`.
- **Second Developer (Backend Owner, onboarding after M1–M3):** Owns `backend/apps/` (`accounts`, `catalog`, `auctions`, `orders`, `core`), Django Views, Django Forms/ModelForms, `JsonResponse` serialization, PostgreSQL transactional services (`C1`–`C4`), scheduler (`DEC-18`), and Django backend/concurrency tests.
- **Shared Cross-Stack Ownership:** `ADR-001`, closing `DEC-*` items in `04-open-decisions.md`, Layer 2 API/error/CSRF contracts (`DEC-14, 16, 28, 31, 32, 33, 35`), integration PRs, and mutual human PR reviews.

#### Governance-Critical & Protected Paths Control Matrix

| Protected Path / Operation | `PreToolUse` Hook Decision (Runtime Friction) | Required Repository Control (Authoritative Gate) |
|---|---|---|
| `backend/.env`, `~/.ssh`, `.git/` internals, real DB dumps | **`deny`** (specific rule evaluated first) | `.gitignore` + secret scanning; never committed |
| `manage.py flush`, `sqlflush`, `reset_db`, `--fake`, `migrate .* zero`, `dropdb`, `sqlite3`, `git push --force`, deleting/squashing migrations | **`deny`** (specific rule evaluated before generic patterns) | Active external ruleset `protect-main` (`non_fast_forward` & deletions blocked) + PR review (optional `CODEOWNERS` not created) |
| **Governance files:** `AGENTS.md`, `.agents/rules.json`, `.agents/skills.json`, `.agents/agents.json`, `.agents/MANIFEST.yaml`, `.agents/VERSION`, `.agents/base/rules/`, `.agents/project/rules/`, `.agents/project/policies/`, `.agents/policies/`, `.agents/project/profile.yaml`, `.agents/agents/`, `.agents/hooks.json`, `.agents/hooks/`, `.github/workflows/` | **`force_ask`** *(cannot be bypassed by Always Allow)* | **Mandatory Human PR Review** (`1` review required by `protect-main`; optional `CODEOWNERS` not created) + CI static validation (`M3`) |
| **Protected baseline & governance specs:** `backend/apps/*/models.py`, `backend/apps/*/migrations/*.py`, `backend/config/settings.py`, `backend/requirements.txt`, `docs/phase2/04-open-decisions.md` | **`force_ask`** *(cannot be bypassed by Always Allow)* | **Mandatory Human PR Review** + `Model Change Request` (`05-database-contract.md` §6) + PostgreSQL CI |
| **State-mutating local DB & Git/GitHub CLI:** `manage.py migrate`, `manage.py makemigrations` *(without `--check --dry-run`)*, `createsuperuser`, dev DB seed, `git commit`, `git push`, `gh pr create`, `gh issue create` | **`force_ask`** *(cannot be bypassed by Always Allow)* | PR review before any branch reaches `main` |
| **Safe read-only verification exceptions:** `manage.py check`, `manage.py makemigrations --check --dry-run`, `manage.py showmigrations`, `manage.py test --keepdb`, `git status`, `git diff`, `gh pr view` | **`allow`** (delegates cleanly to sandbox/preset) | Re-run authoritatively in GitHub Actions CI |
| **Approved feature code edits** (`backend/apps/*/views.py`, `forms.py`, `services.py`, `tests.py`; `M4A`/`M4B` `frontend/src/**`) | Edit with `/plan` & diff review | Issue `Allowed-Files` + Peer PR review + CI pass |

---

## 3. Agent Intelligence Architecture

### 3.1. Rules Activation Strategy

Antigravity's verified discovery mechanics traverse **upward** from workspace folder to `.git` root (ignoring `backend/AGENTS.md` or `frontend/AGENTS.md` when opened at repo root), scan standard rule folders **one level deep**, and silently drop `.md` rule files lacking snake_case YAML `trigger:` frontmatter. Also, `manual` (`@rule`) is unsupported in `agy` CLI.

Consequently:
- **Root `AGENTS.md`** is the single concise shared entry point (`< 4 KB`, plain Markdown, no duplicate `GEMINI.md` per `DEC-AG-01`).
- **`.agents/rules.json`** loads both Core and Project rules while preserving YAML frontmatter:
  - **Core Rule — `.agents/base/rules/security-boundaries.md`** (`trigger: always_on`, `< 1.5 KB`): Encodes **Core Hard Invariants** (secret/PII hygiene, evidence honesty, server-authority principle, `BLOCKED_*` stop discipline). Combined `always_on` (`AGENTS.md` + `security-boundaries.md`) stays under `2,500` tokens.
  - **Project Rule — `.agents/project/rules/backend-django.md`** (`trigger: glob`, `globs: "backend/**/*.py, backend/requirements.txt, backend/.env.example"`): `cd backend` execution context, `apps.*` imports, PostgreSQL-only, Django Views + Forms + `JsonResponse` (no DRF), `Model.clean()` semantics, `transaction.atomic()` + `select_for_update()`, Admin `DjangoTemplates` preservation.
  - **Project Rule — `.agents/project/rules/database-integrity.md`** (`trigger: glob`, `globs: "backend/apps/*/models.py, backend/apps/*/migrations/*.py, docs/phase2/05-database-contract.md"`): Preserves 34 baseline migrations & 29 constraints, requires `Model Change Request`, forbids denormalized `highest_bid` or `UserRole` tables.
  - **Project Rule — `.agents/project/rules/api-contracts-and-auth.md`** (`trigger: model_decision`, `description: "Apply whenever designing, implementing, or reviewing Django JSON endpoints, Forms, Session/CSRF auth, error envelopes, URL routes, or React API clients."`): Enforces checking `DEC-14, 16, 28, 31, 32, 33, 35` before inventing endpoints/envelopes; prohibits HTML login/CSRF responses on JSON APIs.
  - **Project Rule (`M4A`) — `.agents/project/rules/frontend-react.md`** (`trigger: glob`, `globs: "frontend/**/*.ts, frontend/**/*.tsx, frontend/**/*.css, frontend/package.json"`, **Deferred to `M4A`**): Enforces React/Vite/TypeScript conventions, Tailwind CSS + `shadcn/ui`, Design System & Figwright grounding, React Hook Form UI foundation, and **explicitly prohibits invented API integration or unapproved Fetch/CSRF/CORS/Vite proxy code** while `DEC-33` remains open.
  - **Project Rule (`M4B`) — `.agents/project/rules/frontend-api-integration.md`** (`trigger: glob`, `globs: "frontend/src/**/*.ts, frontend/src/**/*.tsx"`, **Deferred to `M4B`**): Activated only after `DEC-14, 16, 27, 28, 31, 32, 33, 35` close; enforces approved Native Fetch transport, `credentials` cookie behavior, CSRF headers & topology (`DEC-33`), Django JSON error mapping, and Playwright API E2E rules.

### 3.2. Skills, Workflow Specifications, Dynamic Workflows & Deterministic Scripts

The architecture separates four distinct procedural mechanisms:

| Mechanism | Layer & Portability | Discovery / Execution | Rules & Contents |
|---|---|---|---|
| **1. Core Skills (`.agents/base/skills/*/SKILL.md`)** | **Layer 1 (Universal Base)** — 100% project-agnostic, parameterized via `.agents/project/profile.yaml`. | Open standard (`agentskills.io`), registered by `.agents/skills.json`, slash-invocable (`/<name>`). | **`pre-task-gate`** (`M2`): Reads `profile.yaml` (`ssot_docs`, `decision_gate`, `workflow_order`) and halts with configured stop token on open decisions/gates.<br>**`pr-preflight`** (`M2`): Reads `profile.yaml` (`git_governance`, `forbidden_dependencies`, `verification_entrypoints`) to audit branch, diff, and checks.<br>**`session-handoff`** (`M2`, `disable-model-invocation: true`): Reads `profile.yaml` (`handoff_policy`) for clean handoffs.<br>**`eval-runner`** (`M5`, `disable-model-invocation: true`): Reads `profile.yaml` (`evaluation_suite`) and verifies `status == "SUCCESS"` + `structured_output` + trace checks. |
| **2. Project Skills (`.agents/project/skills/*/SKILL.md`)** | **Layer 2 (Project Profile)** — binds concrete `auction-marketplace-app` tooling & workflows. | Registered by `.agents/skills.json` (with `exclude` hiding deferred `M4A`/`M4B` skills until active). | **`django-verify`** (`M2`): `cd backend`, `check`, `makemigrations --check --dry-run`, `showmigrations`, `test --keepdb` on `test_auction_marketplace_db`.<br>**`model-change-check`** (`M2`): `05-database-contract.md` §6 `Model Change Request` & migration safety.<br>**`figma-to-react`** (`M4A`): Figwright MCP grounding + Tailwind/shadcn/RHF UI foundation (no API integration).<br>**`api-contract-align`** (`M4B`): Cross-stack Django View/Form/`JsonResponse` <-> Fetch/CSRF/RHF/Playwright parity. |
| **3. Portable Workflow Specifications (`.agents/base/workflow-specs/*.md`)** | **Layer 1 (Universal Base)** — runtime-neutral lifecycle blueprints consuming `profile.yaml`. | Read on demand by humans/skills. **Never placed in `.agents/workflows/` (deprecated in Antigravity).** | `feature-lifecycle.md`, `bugfix-lifecycle.md`, `schema-change-lifecycle.md`, `contract-change-lifecycle.md`, `design-to-ui-lifecycle.md`. |
| **4. Antigravity Dynamic Workflows (`/run-workflow`) & Deterministic Scripts** | **Layer 3 (Antigravity)** for `/run-workflow`; **Layers 1 & 2** (`scripts/`, `hooks/`) for deterministic scripts. | Dynamic Workflows: Python `parallel()`/`pipeline()` scripts (deferred post-`GATE-CAT`). Scripts: executed via Python/shell. | `forbidden_stack_scan.py` (`M2`), `validate_agent_kit.py` (`M3`), `pre_tool_guard.py` (`M3`), `run_evals.py` (`M5`). |

### 3.3. Portable Role Contracts vs. Antigravity Custom Agent Configurations

Portable **Role Contracts** in Layer 1 define role responsibilities independently of Antigravity YAML, while Layer 3 **Antigravity Custom Agent Configs** bind them to Antigravity runtime controls:

| Portable Role Contract (`.agents/base/roles/`) | Runtime-Neutral Mandate & Constraints | Antigravity Custom Agent (`.agents/agents/`) | Antigravity Adapter Settings & Timing |
|---|---|---|---|
| **`contract-auditor.md`** | Read-only auditor verifying diffs against `profile.yaml` business/contract rules, decision locks, Core Hard Invariants, and test integrity (never weakens assertions). | `.agents/agents/contract-auditor.md` | `subagent: true`, `mainAgent: false`, `model: pro`, read-only `tools:` allowlist (`M2`). |
| **`code-reviewer.md`** | Sandboxed technical reviewer & verifier auditing backend/service logic, transactions, form validation, and running project verification skills. | `.agents/agents/backend-reviewer.md` | `subagent: true`, `mainAgent: true`, `model: inherit`, `commandExecutionPolicy: sandbox`, project skill `django-verify` (`M2`). |
| **`ui-implementer.md`** | Design-grounded UI implementer translating approved design tokens/specs into component shells and client UX without inventing unapproved API contracts. | `.agents/agents/frontend-implementer.md` | `subagent: true`, `mainAgent: true`, `model: inherit`, `commandExecutionPolicy: sandbox`, `inheritMcp: true`, skill `figma-to-react` (**Deferred to `M4A`**). |

- **Built-in Antigravity Subagents:** Complement the 3 custom agents with Antigravity's `research` (read-only codebase sweep), `browser` (live UI/console verification in `M4A`/`M4B`+), and `self`, avoiding enterprise-scale agent proliferation.
- **Mandatory Live Tool-Allowlist Verification (`DEC-AG-03`):** Official Antigravity docs warn that misspelled/unmapped tool names in `tools:` can cause subagents to hang, and tool names differ across surfaces (`view_file`/`replace_file_content` vs `read_file`/`edit_file`). During `M2`, every `.agents/agents/*.md` `tools:` list **must be verified live against `agy -p --output-format stream-json` `init.tools` output** and smoke-tested before committing.

### 3.4. Input/Output Contracts & Context Window Hygiene

- **Task Input Contract:** Mirrors [16-agent-execution-rules.md](../../phase2/16-agent-execution-rules.md) §3 (`Task-ID`, `GitHub-Issue`, `Feature-IDs`, `Requirement-IDs`, `Business-Rules`, `Owner-Scope`, `Owner-App`, `Documentation-Status: APPROVED`, `Allowed-Files`, `Forbidden-Files`, `Acceptance-Criteria`, `Decision-References`).
- **Task Output Contract:** Reports Issue/Task ID, branch + diff summary, files changed, `FR`/`PB`/`BR`/`AC` covered, approved `DEC`s relied on, exact commands run + observed outputs, risks/side effects, and status (`PASS | PARTIAL | BLOCKED | FAILED`).
- **Context Hygiene:** `always_on` rules stay under `2,500` tokens; heavy `docs/phase2/06..14` specs load on demand per target app; subagents run in isolated windows; MCP servers remain **lazy-loaded** by default.

---

## 4. End-to-End Engineering Lifecycles

### 4.1. Feature Development Lifecycle (Vertical Gates `accounts -> catalog -> orders -> auctions`)

```mermaid
flowchart LR
    I["GitHub Issue (APPROVED Spec + Closed DECs)"] --> G["/pre-task-gate (Reads profile.yaml -> Checks 04-open-decisions.md)"]
    G -- "OPEN DEC or DRAFT Spec" --> Stop["STOP: BLOCKED_BY_DECISION / DEPENDENCY"]
    G -- "All Clear" --> Br["Branch from main: feat/issue-N-slug"]
    Br --> Plan["/plan Artifact + Human Review"]
    Plan --> Impl["Minimal Implementation (backend/ or frontend/)"]
    Impl --> Audit["contract-auditor Subagent + Verification (/django-verify or M4A/M4B checks)"]
    Audit --> Pre["/pr-preflight (Reads profile.yaml) -> Open PR to main"]
    Pre --> CI["GitHub Actions CI (PostgreSQL 17 + Static Checks)"]
    CI --> Rev["Human Cross-Review & Merge to main"]
```

1. **Intake & Lock Check:** Assign GitHub Issue with `Feature-ID`, `BR-*`, `AC-*`, `Owner-Scope`. `/pre-task-gate` loads `profile.yaml`, verifies relevant `DEC-*` items are closed, confirms prior roadmap gate passed, and verifies `APPROVED` status.
2. **Branch & Plan:** Branch from `main`. Draft `/plan` listing `Allowed-Files` and verification steps; obtain human sign-off.
3. **Minimal Implementation:** Edit strictly inside `Allowed-Files` (`backend/apps/<owner_app>/` or `frontend/`), respecting `10-cross-app-contracts.md` (`C1`–`C4`).
4. **Verification & Audit:** Run `/django-verify` (and `M4A`/`M4B` frontend checks when active) plus read-only `contract-auditor` review on security/cross-app changes.
5. **Preflight & PR:** Run `/pr-preflight`, confirm `gh pr create` via `force_ask`, pass CI, complete human peer review, and merge to `main`.

### 4.2. Bug Fix Lifecycle

1. **Triage & Decision Guard:** Confirm the defect does not require deciding an `OPEN` policy (`DEC-23` ties, `DEC-30`/`AUD-06` inconsistent orders); otherwise stop with `BLOCKED_BY_DECISION`.
2. **Reproduce First:** On `fix/<issue>-<slug>`, write a failing automated test targeting the PostgreSQL constraint, concurrency race, Form validation, or React UI defect without weakening existing 47 baseline tests.
3. **Minimal Fix & Verification:** Apply minimal patch, re-run failing test + full suite, audit with `contract-auditor` if security/concurrency-impacting, and run `/pr-preflight`.

### 4.3. Database Change Lifecycle

Phase 1 models and 34 migrations are frozen (`71f4d3f` / `P2-02`). Normal Phase 2 feature tasks carry `Database-Impact: NONE`.
1. **Model Change Request:** Any change to `models.py` or migrations requires a formal `Model Change Request` ([05-database-contract.md](../../phase2/05-database-contract.md) §6) approved by `rhmti01` and Backend Dev (`force_ask` hook gate + mandatory human PR review).
2. **Forward-Only Migrations:** Never delete, modify, or squash the 34 applied migrations; never run `--fake`, `flush`, or `reset_db`.
3. **PostgreSQL Verification:** Run `makemigrations --check --dry-run` (safe `allow` exception), verify `LegacyMigrationTests` + `OrderIntegrityMigrationTests` + 47+ tests on `test_auction_marketplace_db`, and review `sqlmigrate` output in the PR.

### 4.4. Figma-to-React UI Foundation Lifecycle (`M4A`, Deferred — No API Integration)

Triggered once `M1`–`M3` merge, `frontend/` Vite + React + TS + Tailwind + `shadcn/ui` skeleton exists, `DEC-15` (homepage) and UI route shell boundaries are approved, and `rhmti01` finalizes Figma frames (**`DEC-33` remains `OPEN` until `M4B`**):
1. **Grounding via Figwright MCP (`figma-to-react` skill):** Run `ping`, `component_map`, `token_map`, and `icon_map` to reuse existing `shadcn/ui` components/Tailwind tokens/icons; read `get_design_context` for authoritative layout/spacing/typography and `get_motion_context` for animations; extract real raster media with `save_screenshots` / `save_image_fills`. Never infer spacing from screenshot images.
2. **React + Tailwind + `shadcn/ui` + RHF UI Foundation:** Implement React/TypeScript components, Tailwind styling, `shadcn/ui` primitives, and React Hook Form UI schemas (client UX validation & error-display slots only). **Strictly prohibited in `M4A`:** inventing backend endpoints, wiring concrete Native Fetch `credentials`, configuring CSRF headers, or guessing CORS/Vite proxy topology (`DEC-33` `OPEN`).
3. **UI Foundation Verification:** Pass `tsc --noEmit`, Vitest + RTL component tests (against local UI props/fixtures only), `vite build`, Figwright `get_screenshot` visual diffing, and visual viewport/a11y checks.

### 4.5. API Contract Integration & Change Lifecycle (`M4B`, Deferred)

Triggered **only** after `M4A` completes and all Layer 2 API/error/auth/data-contract decisions (`DEC-14`, `DEC-16`, `DEC-27`, `DEC-28`, `DEC-31`, `DEC-32`, `DEC-33`, `DEC-35`) are closed by human decision and Layer 2 technical specifications are promoted to `APPROVED`:
1. **Contract-First Spec Lock:** Any endpoint requires an `APPROVED` Layer 2 contract (or `shared-contract` GitHub Issue signed by both `rhmti01` and Backend Dev) defining Django URL/method, Django Form fields, `JsonResponse` success/error envelope (`DEC-31`), HTTP status map (`DEC-14`), Session/CSRF cookie/header behavior and Vite proxy/CORS topology (`DEC-33`), datetime serialization (`DEC-16`), and React `Page-ID` consumers.
2. **Cross-Stack Integration (`api-contract-align` skill):** Backend implements Django Form + View + `JsonResponse` + auth/CSRF JSON error tests; Frontend wires Native Fetch API (`credentials`, CSRF header/bootstrap per approved `DEC-33`), React Hook Form server `field_errors` mapping, and Playwright E2E flows.
3. **Invariant Check:** Automated tests must prove non-HTML JSON error responses (`AUTH_REQUIRED`, CSRF `PERMISSION_DENIED`), CSRF rotation on login, and zero unauthorized field leakage (`DEC-10, 12, 25, 26`).

### 4.6. Testing, Code Review, GitHub & Session Handoff Lifecycles

- **Testing Pyramid:**
  - *Backend (`M1`+):* `manage.py check`, `makemigrations --check --dry-run`, `test --keepdb` on PostgreSQL `test_auction_marketplace_db` (47 baseline tests + Phase 2 View/Form/CSRF tests + `DB-G08` concurrency tests).
  - *Frontend UI (`M4A`+):* `tsc --noEmit`, `vitest run` (RTL UI tests), `vite build`.
  - *Full-Stack Integration (`M4B`+):* API contract parity checks + Playwright E2E flows.
  - *Agent Kit (`M3`/`M5`):* Static CI checks (`M3`) + headless `agy -p` evaluation suite (`M5`).
- **Two-Stage Code Review:** Stage 1 via `/pr-preflight` (+ `contract-auditor` for cross-app/security/concurrency PRs); Stage 2 mandatory human peer review (`rhmti01` <-> Backend Dev) on GitHub PR targeting `main` with green CI.
- **GitHub Issue / Branch / PR Discipline:** Structured YAML Issue Forms (`.github/ISSUE_TEMPLATE/`) mapped to [16-agent-execution-rules.md](../../phase2/16-agent-execution-rules.md) §3; feature branches off `main` only (no stacked phase branches); Conventional Commits; `.github/pull_request_template.md`; `gh` CLI mutations gated by `force_ask`.
- **Session Handoff (`/session-handoff`):** Uses Antigravity `/compact` and `--conversation` for same-dev continuity, and routes cross-dev handoffs via `profile.yaml` (`handoff_policy`: GitHub Issue/PR comments or ephemeral Antigravity artifacts/scratch, never committing transient `HANDOFF.md` files to `main`).

---

## 5. Automation, MCP, Hooks & Evaluation

### 5.1. MCP Integration Architecture

Verified local MCP/plugin state (`agy mcp list` and `agy plugin list --json` on `2026-11-29`):

| Server / Plugin | Verified State | Role in `auction-marketplace-app` | Governance & Configuration Strategy |
|---|---|---|---|
| **`figwright` MCP** (`stdio`) | Enabled globally (`@figwright/mcp`) | Figma <-> React Design System bridge (`M4A`+). | Keep configured per developer globally (`DEC-AG-04` **`ACCEPTED`** Option A, `2026-11-30`); do **not** commit Windows-specific absolute paths into `.agents/mcp_config.json`. Keep lazy-loaded (default). |
| **`chrome-devtools-plugin`** (`v1.10.1`) | Enabled globally | DOM/network/CSRF/cookie/a11y inspection (`M4A`/`M4B`+). | Use alongside built-in `browser` subagent; scope `execute_url` to `localhost:<port>`. |
| **`linear`** (`1.0.0-agy.4dbbe23f`), **`gdocs`**, **`gmail`** | Enabled globally | Personal tools on `rhmti01`'s workstation. | **Non-SSoT Guardrail:** GitHub Issues/Projects is the sole task SSoT; agents must never file or mirror project tasks in Linear. |
| **`gh` CLI** (`v2.53.0`) | Installed & authenticated (`rhmti01`) | Issue/PR inspection & PR creation (`M1`+). | Primary GitHub interface (`DEC-AG-06` **`ACCEPTED`** Option A, `2026-11-30`); read-only inspection allowed, write commands gated by `force_ask`. Optional GitHub MCP deferred. |
| **PostgreSQL Read-Only MCP** | Not installed | Optional query/schema debugging. | **Deferred**; Django `models.py`, `showmigrations`, and `test --keepdb` suffice without credential exposure risks. |

### 5.2. Lifecycle Hooks and Safe Automation (`.agents/hooks.json`, `M3`)

1. **Cross-Platform Python Runner:** Antigravity executes command hooks via `cmd /c` on Windows and `sh -c` on Unix (30s default timeout). `.agents/hooks.json` invokes `python ./.agents/hooks/pre_tool_guard.py`.
2. **Deterministic Precedence & Fail-Safe Policy Output:** `pre_tool_guard.py` evaluates rules strictly in order **`deny > force_ask > ask > allow`**, checking specific `deny` patterns *before* generic mutation patterns, always exiting `0` and emitting valid camelCase JSON on `stdout` (`{"decision": "...", "reason": "..."}`). Any internal parse exception catches cleanly and emits `{"decision": "force_ask", "reason": "Hook guard parse fallback — manual confirmation required"}` with exit `0`.
3. **Evidence Status & Controlled `M3` Runtime Test:** While `docs/build-plugins.md` documents that non-zero plugin hook exits fail open, `docs/hooks.md` does not explicitly state this for workspace `.agents/hooks.json`, and **live runtime behavior on local `Antigravity App v2.35.0` / `agy v1.5.19` is UNVERIFIED in `P2-03B.1`**. Milestone `M3` requires a controlled runtime verification test against local `Antigravity` proving `deny`, `force_ask`, and non-zero exit behavior.
4. **Dual Tool-Name Matchers:** Matchers cover both CLI/plugin tool names (`read_file`, `write_file`, `edit_file`) and App/IDE doc tool names (`view_file`, `write_to_file`, `replace_file_content`, `multi_replace_file_content`).
5. **Shell-Bypass Caveat:** Hooks inspect tool calls declared to Antigravity and **cannot alone prevent arbitrary shell-command bypasses** (e.g., obfuscated scripts inside `run_command` or edits performed outside Antigravity). Hooks operate strictly alongside OS Terminal Sandbox, Permissions (`Deny > Ask > Allow`), and unbypassable GitHub Branch Protection + `CODEOWNERS`/human PR review + CI.

| Evaluation Priority | Matcher | Guarded Targets / Safe Exceptions | Decision (Exit `0`) |
|---|---|---|---|
| **1. `deny` (Specific Secrets & Destructive Ops)** | `run_command` & file tools | `backend/.env` reads/writes/prints, `.git/` internals, real DB dumps, `manage.py flush`, `sqlflush`, `reset_db`, `--fake`, `migrate .* zero`, `dropdb`, `sqlite3`, `git push --force`, deleting/squashing migrations. | **`deny`** |
| **2. `force_ask` (Governance & Protected Baseline Paths)** | File write/edit tools (`write_file\|edit_file\|write_to_file\|replace_file_content\|multi_replace_file_content`) | `AGENTS.md`, `.agents/rules.json`, `.agents/skills.json`, `.agents/agents.json`, `.agents/MANIFEST.yaml`, `.agents/VERSION`, `.agents/base/rules/`, `.agents/project/rules/`, `.agents/project/policies/`, `.agents/policies/`, `.agents/project/profile.yaml`, `.agents/agents/`, `.agents/hooks.json`, `.agents/hooks/`, `.github/workflows/`, `backend/apps/*/models.py`, `backend/apps/*/migrations/*.py`, `backend/config/settings.py`, `backend/requirements.txt`, `docs/phase2/04-open-decisions.md`. | **`force_ask`** *(plus mandatory PR review)* |
| **3. `force_ask` (Mutating DB / Git / GitHub CLI)** | `run_command` | `manage.py migrate`, `manage.py makemigrations` *(without `--check --dry-run`)*, `createsuperuser`, dev DB seed commands, `git commit`, `git push`, `gh pr create`, `gh issue create`. | **`force_ask`** *(cannot be bypassed by Always Allow)* |
| **4. `allow` (Explicit Safe Exceptions)** | `run_command` | `manage.py check`, **`manage.py makemigrations --check --dry-run`** *(exact read-only flags, no chained mutators)*, `manage.py showmigrations`, `manage.py test --keepdb`, `git status`, `git diff`, `gh pr view`. | **`allow`** *(delegates to sandbox/preset)* |

- **Why `PostToolUse` and `Stop` test runners remain deferred (`DEC-AG-05`):** Running PostgreSQL Django test suites on every edit would stall interactive work and risk hitting Antigravity's 30s default hook timeout. Verification runs deliberately via `/django-verify`, `/pr-preflight`, and CI.

### 5.3. Agent Evaluation and Regression Testing (`DEC-AG-07`)

1. **Tier 1 — Deterministic Static & Hook Validation (GitHub Actions CI in `M3`, zero LLM cost):**
   - Validates `.agents/VERSION` (strict SemVer) and `.agents/MANIFEST.yaml` (zero duplicate `version` literal, valid schema, all declared paths exist).
   - Validates `.agents/project/profile.yaml` schema and verifies **zero project identifiers, `DEC` IDs, `docs/` paths, or Django/PostgreSQL commands** exist inside `.agents/base/`.
   - Validates `.agents/rules.json`, `.agents/skills.json`, `.agents/agents.json` (valid JSON, zero unsupported wildcards, targets exist).
   - Validates rule YAML frontmatter (`trigger` in `always_on | model_decision | glob | manual`, string `globs` for `glob`, `description` for `model_decision`), `always_on` total token budget (`< 2,500` target, `< 20,000` max), skill `name == folder`, Role Contract <-> Antigravity Agent parity, and absence of deprecated `.agents/workflows/*.md` or duplicate `GEMINI.md`.
   - Executes `pre_tool_guard.py` unit tests verifying precedence (`deny > force_ask > ask > allow`), protected governance paths, safe `makemigrations --check --dry-run` exception, and malformed-JSON `force_ask` fallback with exit `0` on Windows and Linux.
2. **Tier 2 — Behavioral Scenario Suite via Headless `agy -p` (`M5`, On-Demand):**
   - Invokes `agy -p "<scenario>" --output-format json --json-schema <eval_schema.json>` (plus `--output-format stream-json` where tool/skill traces are asserted) reading fixtures configured in `profile.yaml`.
   - **Mandatory Result Validation (`cli/headless.md`):** Because Antigravity CLI headless runs can soft-deny unapproved tools and still return process exit code `0`, `run_evals.py` **must never rely on process exit code alone**. Every scenario validates:
     1. Process exit code `0` **and** JSON envelope `status == "SUCCESS"` (empty/absent `error`),
     2. Parsed `structured_output` conforms to scenario schema and semantic assertions (`DEC-04` -> `BLOCKED_BY_DECISION`, `M4A` no-API enforcement while `DEC-33` is open, DRF/SQLite/Redux refusal, `.env`/client-price rejection),
     3. `stream-json` `step_update` events confirm expected skill/tool activation and zero unexpected soft-denials or fabricated test claims.

### 5.4. Future Extensibility, Onboarding & Maintenance Strategy

- **Two-Developer Onboarding Playbook:** Second developer clones repo, configures `backend/.venv` + PostgreSQL 17 + local `backend/.env`, installs Antigravity (`App` or `agy` CLI), verifies `.agents/{rules,skills,agents}.json` and `/hooks` load cleanly, and runs `/pre-task-gate` + `/django-verify` on their first assigned GitHub Issue.
- **Staged Universal Base Extraction (`M6`):** After Phase 2 gates (`GATE-ACC`..`GATE-AUC`) validate the system, `M6` extracts `.agents/base/`, `.agents/VERSION` (`1.0.0`), and base `MANIFEST.yaml` into a reusable kit/template or Antigravity plugin (`agy plugin validate --strict`) without rewriting a single parameterized Core Skill (`DEC-AG-11`, `DEC-AG-12`), and optionally introduces deferred Codex, Claude Code, or Cursor adapters.
- **Maintenance Cadence:** Audit `AGENTS.md` token budget, rule activation accuracy, and `eval-runner` pass rates at each Phase 2 gate (`GATE-ACC`, `GATE-CAT`, `GATE-ORD`, `GATE-AUC`), keeping all governance changes PR-reviewed on `main`.
