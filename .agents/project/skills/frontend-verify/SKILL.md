---
name: frontend-verify
description: >-
  Run verified React, TypeScript, ESLint, Vite, Vitest, and Playwright E2E checks inside frontend/ matching frontend/package.json scripts, while enforcing ADR-001 exclusions and blocking invented API, CSRF, or proxy contracts.
---

# Frontend Workspace Verification (`frontend-verify`)

## 1. Identity and Description
- **Canonical Skill ID:** `frontend-verify`
- **Layer:** Project Profile (`profile.yaml:verification_entrypoints.frontend`)
- **Governance & Script Links:** Grounded in [frontend/package.json](../../../../frontend/package.json), [playwright.config.ts](../../../../frontend/playwright.config.ts), [vite.config.ts](../../../../frontend/vite.config.ts), [http.ts](../../../../frontend/src/lib/http.ts), [router.tsx](../../../../frontend/src/app/router.tsx), [ADR-001](../../../../docs/adr/ADR-001-monorepo-react-django-architecture.md), and [api-contracts-and-auth.md](../../rules/api-contracts-and-auth.md); delegates preflight checks to [pr-preflight](../../../base/skills/pr-preflight/SKILL.md) and [forbidden_stack_scan.py](../../../base/scripts/forbidden_stack_scan.py).

## 2. Purpose and Invocation Conditions
Provide deterministic, non-destructive verification of the `frontend/` workspace (React, Vite, TypeScript, React Router, Tailwind CSS, shadcn/ui, React Hook Form, Native Fetch, Vitest, RTL, Playwright).
Invoke whenever:
- Frontend configuration, dependencies, source components, styles, routes, or tests under `frontend/` are reviewed or modified,
- Checking clean-install reproducibility (`npm ci`), type safety, lint hygiene, production bundling, component tests, and Playwright E2E smoke behavior,
- Collecting observed post-final-edit frontend evidence prior to [pr-preflight](../../../base/skills/pr-preflight/SKILL.md).

## 3. Required Inputs
- Target `frontend/` workspace directory containing `package.json`, `package-lock.json`, `vite.config.ts`, and `playwright.config.ts`.
- Node.js (`>=22.0.0`) and npm (`>=10.0.0`) matching `frontend/package.json:engines`.
- Scope confirmation confirming `Allowed-Files` (`0` backend or shared contract edits).

## 4. Preconditions
- Execute package and test commands from `frontend/` (`cd frontend`).
- Check [04-open-decisions.md](../../../../docs/phase2/04-open-decisions.md) before approving any API/route/auth/proxy code (`DEC-14, 15, 16, 27, 28, 31, 32, 33, 35`).
- Do not modify `backend/**`, `docs/contracts/**`, or `.agents/` governance configs during frontend verification.

## 5. Execution Procedure
1. **Verify Excluded Dependencies (`ADR-001`):** Run `python ../.agents/base/scripts/forbidden_stack_scan.py --root .. --profile ../.agents/project/profile.yaml frontend` (from a PyYAML-enabled Python) and confirm `0` hits for `next`, `redux`, `zustand`, and `@tanstack/react-query` across `frontend/package.json`, `package-lock.json`, and `frontend/src/**`.
2. **Verify Open-Decision & Scope Boundaries:** Inspect diffs under `frontend/vite.config.ts`, `frontend/src/lib/http.ts`, and `frontend/src/app/router.tsx`. Confirm no unapproved proxy, CORS, CSRF header, credential flag, API endpoint URL, or JSON envelope assumption was added while `DEC-14, 28, 31, 32, 33` remain `OPEN`, and confirm `0` edits to `backend/` or `docs/contracts/openapi.yaml`.
3. **Clean Dependency Install:** Inside `frontend/`, run `npm ci` (verify exit `0` and lockfile consistency).
4. **Typecheck & Lint:** Run `npm run typecheck` (`tsc -b`) and `npm run lint` (`eslint .`); verify exit `0` with zero diagnostics or warnings.
5. **Production Build & Unit/Component Tests:** Run `npm run build` (`tsc -b && vite build`) and `npm run test` (`vitest run`); verify exit `0`, bundle artifacts built, and `0` skipped or relaxed assertions.
6. **Playwright E2E Smoke Check:** Run `npm run test:e2e` (`playwright test`). Record exact exit code, test pass count, and browser binary/channel used (note: local Windows runs via `resolveChromiumChannel()` in `playwright.config.ts` fall back to installed Chrome/Edge if Playwright's bundled browser binary is absent, whereas `CI=true` targets bundled Chromium; never label a local fallback as bundled-CI Chromium verification).

## 6. Expected Outputs
- Observed post-final-edit verification table listing `npm ci`, `npm run typecheck`, `npm run lint`, `npm run build`, `npm run test`, `npm run test:e2e`, and `forbidden_stack_scan.py` exact exit codes, pass/fail counts, bundle metrics, and browser channel notes.
- Explicit failure classification or `NOT VERIFIED / DEFERRED` disclosure for any command or CI environment check that could not run.

## 7. Stop and Escalation Conditions
- Emit `BLOCKED_BY_DECISION: <DEC-ID>` if verification uncovers invented API paths, Vite proxy/CORS settings, CSRF header assumptions, or unapproved product routes while `DEC-14, 15, 28, 31, 32, 33` remain `OPEN`.
- Emit `SCOPE_VIOLATION` if `frontend/` work modifies `backend/**` or `docs/contracts/**`, or adds `profile.yaml:forbidden_dependencies.frontend` packages.
- Emit `FAILED` if any command exits non-zero, console/page errors occur in E2E, or assertions are weakened/skipped.
- Emit `UNVERIFIED_RESULT` if local browser/environment constraints block any suite; escalate to Frontend Owner (`rhmti01`).

## 8. Security Boundaries
- Never read or expose `.env` files, secrets, or real user PII in logs, fixtures, or test outputs.
- Never bypass failing lint/type/E2E checks by relaxing `tsconfig` strict flags, disabling ESLint rules, deleting tests, or mutating backend/contract files during frontend verification.
- This skill reports verification evidence only; it does not authorize `M4A`/`M4B` milestones, close `OPEN` decisions, or approve `CON-05`.

## 9. Verification Requirements
- All commands (`npm ci`, `npm run typecheck`, `npm run lint`, `npm run build`, `npm run test`, `npm run test:e2e`, `forbidden_stack_scan.py`) must execute *after the final frontend edit* and return exit `0`.
- Forward exact observed command outputs and browser channel notes directly into [pr-preflight](../../../base/skills/pr-preflight/SKILL.md).
