# Engineering Agent System Decision Register (`P2-03B.1`)

- **Document ID:** `P2-03B.1-DECISIONS`
- **Revision:** `P2-03B.1.2` (Final Architecture Closeout — Partial Approval: `DEC-AG-08`, `DEC-AG-06`)
- **Status:** `PARTIALLY APPROVED` (`DEC-AG-08` & `DEC-AG-06` `ACCEPTED` on `2026-11-30`; Remaining `DEC-AG-*` Items `PROPOSED`)
- **Companion Documents:** [Architecture Blueprint](./architecture.md) | [Implementation Roadmap](./roadmap.md)
- **Authoritative Project Decision Register:** [docs/phase2/04-open-decisions.md](../../phase2/04-open-decisions.md)

> [!CAUTION]
> **Non-Resolution Invariant:** Per `P2-03B.1` scope rules, this document **never modifies, closes, or resolves** any existing `OPEN` project decision (`DEC-01..33`, `DEC-35`, `AUD-06`, or `CON-02..05`) in [04-open-decisions.md](../../phase2/04-open-decisions.md), never renumbers existing `DEC` identifiers, and preserves **`PROPOSED`** status for every unapproved Agent System decision (`DEC-AG-01..05`, `DEC-AG-07`, `DEC-AG-09..12`).

---

## 1. Accepted Decisions & Verified Runtime Baseline

This section separates existing owner-approved project decisions (`§1.1`), verified workstation runtime facts (`§1.2`), and explicitly approved Agent System decisions (`§1.3`). Unapproved Agent System choices remain **`PROPOSED`** in `§2`:

### 1.1. Accepted Project Decisions (Linked to Existing SSoT)

| Reference | Summary | Authority Source | Agent System Binding |
|---|---|---|---|
| **`ADR-001`** | Monorepo pairing `backend/` (Django `6.1.2`, Views + Forms/ModelForms + `JsonResponse`, Session + CSRF, Admin `DjangoTemplates`, **no DRF**) and `frontend/` (React, Vite, TS, React Router, Tailwind, shadcn/ui, React Hook Form, Native Fetch, Vitest, RTL, Playwright; **no Next.js, Redux, Zustand, TanStack Query**). Figwright MCP for Figma -> React. | [ADR-001](../../adr/ADR-001-monorepo-react-django-architecture.md) (`Owner-Approved`) | Enforced via `.agents/project/profile.yaml`, project rules, and `pr-preflight` scans. |
| **`DEC-34`** | Django lives in `backend/`, local env in `backend/.env`, example in `backend/.env.example`, Python 3.14 venv in `backend/.venv/`, media in `backend/media/`, VS Code settings in root `.vscode/`, commands run inside `backend/`, PostgreSQL only (SQLite discontinued). | [04-open-decisions.md](../../phase2/04-open-decisions.md) (`APPROVED 2026-11-29`) | Enforced via `django-verify`, `backend-django.md`, and `PreToolUse` `deny` hooks (`.env`, `sqlite3`). |
| **`CON-01`** | PostgreSQL 17 transition completed in Phase 1 (`648b864`/`71f4d3f`), preserved on `46df0c6` (`34` migrations, `47` passing tests on `test_auction_marketplace_db`). `DB-G08` concurrency tests remain for Phase 2. | [04-open-decisions.md](../../phase2/04-open-decisions.md), [05-database-contract.md](../../phase2/05-database-contract.md) | No SQLite fallback permitted; `django-verify` targets PostgreSQL only. |
| **Phase 2 App Sequence & Git Model** | Vertical order `accounts -> catalog -> orders -> auctions`; GitHub Issues/Projects as task SSoT; feature branches + PRs to `main` with human review (no stacked phase branches). | [15-implementation-roadmap.md](../../phase2/15-implementation-roadmap.md), [16-agent-execution-rules.md](../../phase2/16-agent-execution-rules.md) | Bound in `profile.yaml` (`workflow_order`, `git_governance`) and `.github/` templates. |

### 1.2. Verified Runtime Facts (Not Proposals)

| Fact | Verified Evidence (`2026-11-29`) | Authority / Scope Boundary |
|---|---|---|
| **Antigravity is the currently verified primary runtime for `auction-marketplace-app`** | Local verification confirmed `Antigravity App v2.35.0`, `Antigravity CLI agy v1.5.19`, `Antigravity IDE`, and enabled global `figwright` MCP. `P2-03B.1` establishes Antigravity as the primary project runtime. | Project runtime reality only — **not** the definition of the canonical Universal Base Architecture (`DEC-AG-11` governs deferred adapters). |
| **Antigravity natively standardizes on Skills (`SKILL.md`) and has deprecated legacy `.agents/workflows/*.md`** | Official Antigravity docs (`skills.md`, `migration/workflows-to-skills.md`, `ide/workflows.md`) deprecate `.agents/workflows/*.md` (`12,000`-char limit) in favor of `agentskills.io` `SKILL.md` and `/run-workflow`. | Verified platform capability — guides runtime design without pre-approving pending `DEC-AG-*` items. |
| **Antigravity plugin hooks document fail-open non-zero exits; local workspace `.agents/hooks.json` runtime behavior is UNVERIFIED** | `docs/build-plugins.md` documents non-zero plugin hook exits failing open; `docs/hooks.md` does not restate this for workspace hooks, and no local `.agents/hooks.json` test has run yet. | **Unverified locally** until controlled `M3` runtime test executes. |

### 1.3. Accepted Agent System Decisions (`2026-11-30` Project Lead Closeout)

Explicit decisions approved by Project Lead **Abolfazl Rahmati (`rhmti01`)** on **`2026-11-30`** during `P2-03B` Final Architecture Closeout:

| ID | Selected Option | Approver & Date | Status | Recorded Rationale | Milestone Authorization Granted |
|---|---|---|---|---|---|
| **`DEC-AG-08`** | **Option A: Documentation Alignment** — Dedicated `M0.5` docs-sync PR prior to `M2` synchronizing `ADR-001`, `docs/architecture.md`, and `docs/phase2/` (`71f4d3f` / root-`Apps/` / legacy-Workflows drift) without altering any `OPEN` project `DEC-*`, `AUD-06`, or `CON-*` item. | `rhmti01` (Project Lead), `2026-11-30` | **`ACCEPTED`** | Ensures `M2` skills/rules and onboarding Backend Dev never consume stale filesystem paths (`Apps/`) or deprecated Antigravity workflow terminology before `M2` begins. | **`M0.5` is authorized to start** (`NOT COMPLETED`). |
| **`DEC-AG-06`** | **Option A: GitHub Governance & CI** — Use authenticated `gh` CLI (with `force_ask` on writes when `M3` hooks land) + `.github/` Issue/PR templates + PostgreSQL 17 `backend-ci.yml` + `CODEOWNERS`/branch protection; keep GitHub MCP optional/deferred. | `rhmti01` (Project Lead), `2026-11-30` | **`ACCEPTED`** | Enables immediate `M1` governance and PostgreSQL 17 CI foundation before `M2` introduces `/pr-preflight`, leveraging authenticated `gh v2.53.0` with zero external MCP token blockers. | **`M1` is authorized to start after its documented dependencies are satisfied** (`NOT COMPLETED`). |

---

## 2. Agent System Decision Register & Milestone-Scoped Approvals (`DEC-AG-01` .. `DEC-AG-12`)

Each `DEC-AG-*` decision must be explicitly approved by Project Lead (`rhmti01`) **before its first dependent milestone**. As of **`2026-11-30`**, **`DEC-AG-08`** and **`DEC-AG-06`** are **`ACCEPTED`**; all remaining `DEC-AG-*` decisions (`DEC-AG-01..05`, `DEC-AG-07`, `DEC-AG-09..12`) remain **`PROPOSED`**:

### 2.1. Milestone-Scoped Approval Schedule

| Milestone Gate | `DEC-AG` Decisions Required Before Starting Milestone | Gate Status (`2026-11-30`) |
|---|---|---|
| **`M0.5`** (Docs Alignment) | `DEC-AG-08` | **`DEC-AG-08` `ACCEPTED` (`2026-11-30`, Option A)** — `M0.5` authorized to start (`NOT COMPLETED`) |
| **`M1`** (GitHub Templates & Backend CI) | `DEC-AG-06` | **`DEC-AG-06` `ACCEPTED` (`2026-11-30`, Option A)** — `M1` authorized to start after documented dependencies (`M0` closeout on `main`) (`NOT COMPLETED`) |
| **`M2`** (Three-Layer Core + Profile + Antigravity Adapter) | `DEC-AG-01`, `DEC-AG-02`, `DEC-AG-03`, `DEC-AG-04`, `DEC-AG-10`, `DEC-AG-11`, `DEC-AG-12` | **`PROPOSED`** (`M2` blocked on `M0.5`, `M1`, and listed `DEC-AG` approvals) |
| **`M3`** (Lifecycle Hooks & Static CI Validation) | `DEC-AG-05`, `DEC-AG-07`, `DEC-AG-09` | **`PROPOSED`** (`M3` blocked on `M1`, `M2`, and listed `DEC-AG` approvals) |
| **`M4A` / `M4B`** (Frontend UI & API Integration) | Inherit approved `M2`–`M3` `DEC-AG-*` (blocked on project `DEC-*` gates in §3) | **Deferred / Blocked** (`M1`–`M3` + `DEC-15` for `M4A`; Layer 2 `DEC-*` including `DEC-33` for `M4B`) |
| **`M5`** (Headless Evaluation Harness) | `DEC-AG-07` *(first required before `M3`; also governs `M5`)* | **`PROPOSED`** |
| **`M6`** (Future Universal Base Kit Extraction) | `DEC-AG-11`, `DEC-AG-12` *(first required before `M2`; also govern `M6`)* | **`PROPOSED`** |

### 2.2. Decision Register (`DEC-AG-01` .. `DEC-AG-12`)

| ID | Question | Options Considered | Selected / Recommended Choice | First Dependent Milestone (All Gates) | Status |
|---|---|---|---|---|---|
| **`DEC-AG-01`** | Shared root entry point (`AGENTS.md` vs. `GEMINI.md`) | (A) Single concise `AGENTS.md` at repo root; (B) Both `AGENTS.md` and `GEMINI.md` with duplicate text; (C) `AGENTS.md` + thin `GEMINI.md` pointer. | **Recommended — Option A: Single concise `AGENTS.md`** (`< 4 KB`, plain Markdown; **no duplicate `GEMINI.md`**). Prevents double `always_on` token burn (`rules.md`). | **`M2`** (`M2`) | `PROPOSED` |
| **`DEC-AG-02`** | Three-layer directory layout, `profile.yaml` contract, & Antigravity discovery manifests (`rules.json`, `skills.json`, `agents.json`) | (A) `.agents/base/` (Core) + `.agents/project/` (`profile.yaml`, Project rules/skills) + Antigravity adapters (`.agents/agents/`, `.agents/hooks.json`), wired by `.agents/{rules,skills,agents}.json`; (B) Flat `.agents/` mixing Core and Project; (C) Separate top-level `agent-kit/` or immediate `.agents/plugins/`. | **Recommended — Option A: Layered `.agents/{base,project}` + `profile.yaml` + native discovery manifests** (`plugins/` deferred to `M6`). Keeps `.agents/base/` 100% free of hardcoded project identifiers/commands/paths. | **`M2`** (`M2`, `M3`, `M4A`, `M4B`, `M6`) | `PROPOSED` |
| **`DEC-AG-03`** | Portable Role Contracts vs. Antigravity Custom Agent configs & live tool verification | (A) Separate portable Role Contracts (`.agents/base/roles/*.md`) from 3 Antigravity bindings (`.agents/agents/*.md`), verifying exact tool names live via `agy` before setting `tools:`; (B) 6+ agents; (C) Single-layer `.agents/agents/*.md` only. | **Recommended — Option A: Portable Role Contracts + 3 lean Antigravity bindings** (`contract-auditor`, `backend-reviewer`, deferred `frontend-implementer`), verified live via `agy -p --output-format stream-json` `init.tools`. | **`M2`** (`M2`, `M4A`) | `PROPOSED` |
| **`DEC-AG-04`** | Workspace `.agents/mcp_config.json` vs. per-developer global MCP configs | (A) Keep `figwright` and `chrome-devtools-plugin` global per workstation (`~/.gemini/config/mcp_config.json`); (B) Commit `.agents/mcp_config.json`. | **Recommended — Option A: Global per-dev MCP config** (documented in onboarding), plus explicit non-SSoT guardrail for global `linear`/`gdocs`/`gmail`. | **`M2`** (`M2`, `M4A`) | `PROPOSED` |
| **`DEC-AG-05`** | Hook decisions (`deny > force_ask > ask > allow`), protected paths, fail-open testing & scope | (A) Cross-platform Python `PreToolUse` guards (`pre_tool_guard.py`) enforcing `deny > force_ask > ask > allow` across all governance/baseline paths, safe `makemigrations --check --dry-run` exception, exiting `0` with valid JSON + controlled `M3` live runtime test; defer `PostToolUse`/`Stop` test runners; (B) Use plain `ask` or run tests in `Stop`. | **Recommended — Option A: Fail-safe Python `PreToolUse` guards + controlled `M3` live test + deferred `PostToolUse`/`Stop` tests**. `force_ask` blocks Always Allow bypass on protected files/mutations; `M3` live test empirically verifies local runtime exit behavior. | **`M3`** (`M3`, `M4B`) | `PROPOSED` |
| **`DEC-AG-06`** | GitHub tooling (`gh` CLI vs. GitHub MCP) & merge governance | (A) Use `gh` CLI (authenticated) with `force_ask` on writes + `.github/` templates & PostgreSQL 17 CI + `CODEOWNERS`/branch protection; (B) Require GitHub MCP setup for both devs. | **ACCEPTED Option A (`rhmti01`, `2026-11-30`): `gh` CLI + `.github/` templates + PostgreSQL 17 Actions CI** (GitHub MCP optional/deferred). Unlocks `M1` governance and CI before `M2` `/pr-preflight` using authenticated `gh v2.53.0`. | **`M1`** (`M1`, `M2`) | **`ACCEPTED`** (`2026-11-30`) |
| **`DEC-AG-07`** | Evaluation cadence & headless `agy -p` assertion contract | (A) Deterministic CI static/hook unit tests on every Agent Kit PR (`M3`) + on-demand headless `agy -p` evals (`M5`) asserting exit `0`, `status == "SUCCESS"`, `structured_output`, and `stream-json` traces; (B) Run live LLM evals in CI on every PR or check exit `0` only. | **Recommended — Option A: CI static checks (`M3`) + on-demand `agy -p` behavioral evals checking full run status & structured results (`M5`)**. Prevents false positives from headless soft-denials exiting `0` (`cli/headless.md`). | **`M3`** (`M3`, `M5`) | `PROPOSED` |
| **`DEC-AG-08`** | Pre-`M2` Documentation Alignment (`M0.5`) | (A) Dedicated Lead-approved `docs(...)` sync PR in **`M0.5` before `M2`** updating stale `71f4d3f`/root-`Apps/`/legacy-Workflows wording in `ADR-001`, `docs/architecture.md`, and `docs/phase2/` without altering `OPEN` `DEC`s; (B) Defer docs sync until `M5` or leave untouched. | **ACCEPTED Option A (`rhmti01`, `2026-11-30`): Dedicated `M0.5` docs-sync PR prior to `M2`**. Prevents `M2` skills/rules and onboarding Backend Dev from reading stale paths or deprecated workflow terminology. | **`M0.5`** (`M0.5`) | **`ACCEPTED`** (`2026-11-30`) |
| **`DEC-AG-09`** | Core Hard Invariants vs. Core Defaults & 5-layer security boundary model | (A) Separate non-overridable Core Hard Invariants from specializable Core Defaults, Project Policies, and Runtime Enforcement across 5 layers (Markdown, Permissions, Hooks, OS Sandbox, GitHub CI/PR review), recommending App `Default` or sandboxed `Auto` + standing `Deny` rules; (B) Allow Project rules to override Core invariants or rely on Markdown/Hooks alone. | **Recommended — Option A: Non-overridable Core Hard Invariants + 5-layer defense-in-depth + `Default`/sandboxed `Auto` preset**. Explicitly prevents weakening safety boundaries or assuming Hooks block arbitrary shell bypasses. | **`M3`** (`M3`) | `PROPOSED` |
| **`DEC-AG-10`** | Session handoff storage location | (A) GitHub Issue/PR comments + ephemeral Antigravity artifacts/scratch via `/session-handoff` (configured in `profile.yaml`); (B) Commit `HANDOFF.md` files into `main`. | **Recommended — Option A: GitHub Issue/PR comments + ephemeral artifacts/scratch**. Keeps `main` free of transient session files. | **`M2`** (`M2`) | `PROPOSED` |
| **`DEC-AG-11`** | Runtime Adapter strategy (Antigravity active vs. Codex, Claude Code & Cursor deferred) | (A) Maintain runtime-neutral Core (`.agents/base/`) + Project Profile while implementing **only** the Antigravity adapter now and deferring concrete Codex, Claude Code, and Cursor adapters; (B) Build concrete multi-runtime adapters now. | **Recommended — Option A: Antigravity active now; Codex, Claude Code & Cursor adapters deferred**. Separates verified local runtime facts (§1.2) from architectural portability and honors `P2-03B.1` scope. | **`M2`** (`M2`, `M6`) | `PROPOSED` |
| **`DEC-AG-12`** | Kit versioning (`VERSION` + `MANIFEST.yaml`) & staged Universal Base extraction (`M6`) | (A) `.agents/VERSION` as single SemVer truth, `.agents/MANIFEST.yaml` referencing `version_file: VERSION` (zero duplicate `version` literal, declarative only), and staged extraction into a reusable Base Kit in `M6` (no second repo now); (B) Create a separate Base Kit repository now or duplicate `version` in `MANIFEST.yaml`. | **Recommended — Option A: Single `.agents/VERSION` + `MANIFEST.yaml` reference + staged `M6` extraction**. Avoids multi-repo overhead in Phase 2 while keeping Core Skills parameterized via `profile.yaml` for zero-rewrite extraction in `M6`. | **`M2`** (`M2`, `M3`, `M6`) | `PROPOSED` |

---

## 3. Unresolved Existing Project Decisions (Linked Only — Untouched)

All unresolved items below reside authoritatively in [docs/phase2/04-open-decisions.md](../../phase2/04-open-decisions.md). Agents **must stop with `BLOCKED_BY_DECISION: <ID>`** when an implementation task depends on any unresolved item below:

| Gate / Scope Blocked | Unresolved IDs (Status: `OPEN` / Unresolved) | Architectural & Roadmap Impact |
|---|---|---|
| **Academic Grading Compliance** | **`CON-05`** (`OPEN / Instructor-TA Approval Needed`) | React SPA (`ADR-001`) replaces user-facing Django Templates required in course instructions. Agents must never claim React satisfies Django Templates automatically and must preserve Admin `DjangoTemplates`. |
| **Course / Backlog Tracking Conflicts** | `CON-02` (Phase 4 email verification), `CON-03` (bid history scope), `CON-04` (phases vs. sprints) | Enforces phase boundary discipline (`pre-task-gate` stops Phase 3/4 scope creep). |
| **`M4A` Frontend / UI Foundation** | `DEC-15` (homepage `/`), `DEC-28` *(client UI route structure slice only)* | Must close before `M4A` finalizes UI route shells and landing layout. **`DEC-33` stays `OPEN` until `M4B`**, so `M4A` must not implement Fetch/CSRF/CORS/Vite proxy code. |
| **`M4B` API Contract Integration & Layer 2 Lock** | `DEC-14`, `DEC-16`, `DEC-27`, `DEC-28`, `DEC-31`, `DEC-32`, `DEC-33`, `DEC-35` | Blocks **`M4B`** and all backend/frontend API wiring: API error codes (`DEC-14`), datetime serialization (`DEC-16`), pagination/sorting (`DEC-27`), Django URLs & routes (`DEC-28`/`DEC-32`), `JsonResponse` envelopes (`DEC-31`), Vite proxy vs. CORS/CSRF headers & topology (`DEC-33`), and direct-purchase retry policy (`DEC-35`). |
| **`GATE-ACC` (`accounts`)** | `DEC-01`, `DEC-02`, `DEC-03`, `DEC-04`, `DEC-21`, `DEC-22` (+ Layer 2 above) | Blocks auth identifier choice, post-signup login redirect, editable profile fields, password recovery scope, email/phone normalization. |
| **`GATE-CAT` (`catalog`)** | `DEC-05`, `DEC-06`, `DEC-07`, `DEC-08`, `DEC-09`, `DEC-13`, `DEC-20`, `DEC-24` | Blocks closed-item listing visibility, deletion rules, post-bid/post-start edit locks, past `start_at`, image MIME/size, Toman decimals, `Category.slug` behavior. |
| **`GATE-ORD` (`orders`)** | `DEC-11`, `DEC-20`, `DEC-26`, `DEC-35` | Blocks purchase confirmation flow UX, contact detail exposure, Toman decimal handling, duplicate direct-purchase handling. |
| **`GATE-AUC` (`auctions`)** | `DEC-10`, `DEC-12`, `DEC-18`, `DEC-20`, `DEC-23`, `DEC-25`, `DEC-30`, **`AUD-06`** | Blocks bidder/winner anonymity rules, periodic finalization scheduler tech/cadence, tie-bid/inconsistent-order recovery policies. |
| **Admin / Operations / Fixtures** | `DEC-17` (admin interventions), `DEC-19` (user deactivation), `DEC-29` (invalid historical fixtures) | Blocks corresponding admin overrides, account deactivation policy, and edge-case fixture structure. |

---

## 4. Deferred Capabilities (With Explicit Activation Triggers)

| Deferred Capability | Target Location (Future) | Why Deferred | Exact Trigger to Activate |
|---|---|---|---|
| **Frontend UI Foundation (`frontend-react.md`, `figma-to-react`, `frontend-implementer.md`)** | `.agents/project/{rules,skills}/`, `.agents/agents/` | `frontend/` does not exist yet (`ADR-001`), and `DEC-15`/Figma UI frames are pending. | **`M4A`:** `M1`–`M3` merged AND `frontend/` scaffolded AND `DEC-15` (and UI route shell boundary) closed AND Figma frames ready (**no API/CSRF wiring**). |
| **API Contract Integration (`frontend-api-integration.md`, `api-contract-align`)** | `.agents/project/{rules,skills}/` | Layer 2 API routes, envelopes, error codes, and CSRF/CORS/Vite proxy topology (`DEC-14,16,27,28,31..33,35`) are `OPEN`. | **`M4B`:** `M4A` merged AND `DEC-14,16,27,28,31..33,35` closed AND Layer 2 technical specs `APPROVED`. |
| **Dynamic Workflows (`/run-workflow` Python scripts)** | `.agents/project/scripts/` or `scripts/workflows/` | Premature for 0-endpoint baseline; Skills + `research` subagent suffice in `M2`–`M4B`. | **Post-`GATE-CAT`:** `>= 2` domain apps have implemented views/tests needing repeatable parallel verification fan-out. |
| **`/swarm` Multi-Worker Workflows** | Ad-hoc slash invocation (`/swarm`) | Preview feature with high quota consumption; overkill while contracts are locked or single dev handles `M1`–`M3`. | **Phase 2 App Execution:** Broad independent multi-file tasks across stabilized contracts. |
| **Universal Base Kit Extraction & Plugin Packaging (`M6`)** | Standalone template / Antigravity plugin (`.agents/plugins/`) | Premature to split into a second repo before Phase 2 proves the parameterized Core Skills. | **`M6`:** `M2`, `M3`, `M5` complete AND validated across Phase 2 gates (`GATE-ACC`..`GATE-AUC`) (`DEC-AG-12`). |
| **Codex, Claude Code & Cursor Runtime Adapters** | Future `adapters/{codex,claude,cursor}/` | Antigravity is the primary project runtime; building unused adapters violates `P2-03B.1` focus. | **Post-`M6` or explicit team expansion** adopting one of those runtimes (`DEC-AG-11`). |
| **Optional Read-Only PostgreSQL MCP / GitHub MCP** | User global `mcp_config.json` | Django ORM/`showmigrations`/`test` and `gh` CLI already cover `M1`–`M3` cleanly without credential sharing risk. | Team explicitly agrees on read-only DB role or shared GitHub MCP auth setup. |
| **Phase 3 & Phase 4 Domain Skills/Rules** | `.agents/project/skills/` | `16-agent-execution-rules.md` prohibits pulling Phase 3 (Managers, Logging) or Phase 4 (`CON-02` email verification) into Phase 2. | Formal Gate Transition after `GATE-PHASE2` sign-off. |

---

## 5. Rejected Architectural Alternatives

| Rejected Alternative | Why Rejected for `auction-marketplace-app` | Reference / Evidence |
|---|---|---|
| **Hardcoding Project Names, `DEC` IDs, or Django Commands Inside `.agents/base/` Core Skills** | Destroys portability across future repositories and forces rewriting Core Skills during `M6` extraction; Core Skills must consume `.agents/project/profile.yaml`. | `P2-03B.1.1` §5; [architecture.md](./architecture.md) §1.5, §3.2 |
| **Allowing Project Rules to Override Core Hard Invariants** | Risks weakening universal secret hygiene, privacy boundaries, or evidence honesty; only **Core Defaults** may be specialized by Project Policies. | `P2-03B.1.1` §6; [architecture.md](./architecture.md) §1.4 |
| **Mixing API/Fetch/CSRF/Vite Proxy Rules into `M4A` UI Foundation** | `DEC-33` remains `OPEN` until `M4B`; encoding unapproved CSRF/CORS/proxy rules in `M4A` invents undecided contracts. | `P2-03B.1.1` §4; [04-open-decisions.md](../../phase2/04-open-decisions.md) (`DEC-33`) |
| **Creating a Separate Universal Base Kit Repository Now** | Splits governance across two repos for a 2-dev team before Phase 2 validates the workflows; staged `M6` extraction achieves reusability without premature overhead. | `DEC-AG-12`; [roadmap.md](./roadmap.md) (`M6`) |
| **Building Concrete Codex, Claude Code, or Cursor Adapters Now** | Antigravity is the verified primary project runtime; premature adapters create drift and maintenance tax without active users. | `DEC-AG-11`; §1.2 Verified Runtime Facts |
| **Duplicating `version` Inside `MANIFEST.yaml` Alongside `VERSION`** | Violates single-version-truth and invites silent version drift; `MANIFEST.yaml` references `version_file: VERSION` only. | `DEC-AG-12`; [architecture.md](./architecture.md) §1.5 |
| **Legacy Antigravity Workflows (`.agents/workflows/*.md`)** | Officially **deprecated** in Antigravity (`12,000`-char limit, monolithic prompt loading); replaced by Agent Skills (`SKILL.md`) plus portable `.agents/base/workflow-specs/*.md`. | Antigravity docs (`migration/workflows-to-skills.md`, `ide/workflows.md`) |
| **Duplicate `GEMINI.md` Alongside `AGENTS.md` or Subfolder `AGENTS.md`** | `GEMINI.md` doubles `always_on` token consumption; subfolder `AGENTS.md` (`backend/AGENTS.md`) is ignored when opening repo root due to upward-only traversal. | Antigravity docs (`customization-discovery.md`, `rules.md`); `DEC-AG-01` |
| **Enterprise Agent Sprawl (8–12 Personas) or Doc-Only Role Registries** | Unjustified token overhead and hallucination risk for a 2-dev monorepo; replaced by 3 portable Role Contracts bound to 3 verified `.agents/agents/*.md` configs. | `DEC-AG-03`; [architecture.md](./architecture.md) §3.3 |
| **Using Plain `ask` (Cacheable) for Protected Governance/Baseline Files or Claiming Hooks Stop All Shell Bypasses** | In Antigravity `PreToolUse`, `ask` respects cached "Always Allow" grants (`force_ask` is mandatory); and hooks cannot prevent arbitrary shell bypasses without OS Sandbox + GitHub CI/PR review. | Antigravity docs (`hooks.md`); `P2-03B.1.1` §7; `DEC-AG-05` |
| **Trusting Headless `agy -p` Process Exit Code `0` Alone** | Headless `agy -p` soft-denies unapproved tools while continuing and exiting `0`; `eval-runner` must verify `status == "SUCCESS"`, `structured_output`, and `stream-json` traces. | Antigravity docs (`cli/headless.md`); `DEC-AG-07` |
| **Duplicating `docs/phase2/` Specs into `.agents/` or Committing Machine Paths in `mcp_config.json`** | Violates SSoT, risks exceeding `24 KB` / `20,000`-token rules budgets, and breaks cross-machine portability. | [docs/phase2/README.md](../../phase2/README.md); `DEC-AG-04` |
