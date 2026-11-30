# Repository Agent Instructions

## Mission and Sources of Truth

Work only within the approved scope of auction-marketplace-app.

Use these authoritative sources:
- `README.md`: repository baseline and project overview.
- `docs/adr/ADR-001-monorepo-react-django-architecture.md`: approved stack.
- `docs/engineering/agent-system/architecture.md`: Agent System architecture.
- `docs/engineering/agent-system/roadmap.md`: milestone scope and dependencies.
- `docs/engineering/agent-system/decision-register.md`: Agent System decisions.
- `docs/phase2/04-open-decisions.md`: project decision gates.
- `docs/phase2/05-database-contract.md`: database integrity.
- `docs/phase2/16-agent-execution-rules.md`: execution contract.

Actual source code and Git state establish implementation reality.
DRAFT specifications are not implementation authorization.

## Core Hard Invariants

- Never expose, print, copy, or commit secrets, `.env` files,
  private keys, credentials, or unsanitized production data.
- Never fabricate command execution, test results, file contents,
  runtime behavior, or verification evidence.
- Never weaken security, authorization, privacy, or server-side
  validation to make a feature pass.
- Stop when a required decision is OPEN or an approval is missing.
  Report `BLOCKED_BY_DECISION: DEC-ID`.
- Never silently change approved architecture or database contracts.

## Project Technology Boundaries

- Backend: Django + PostgreSQL only.
- Execute Django commands from `backend/`.
- Django REST Framework and SQLite are prohibited.
- Preserve the existing applied migrations.
- Model and migration changes require an approved Model Change Request.
- Never invent API endpoints, response contracts, authentication,
  CSRF, CORS, or frontend transport behavior.
- Follow ADR-001 for all technology decisions.

## Engineering Workflow

1. Inspect the assigned GitHub Issue and its acceptance criteria.
2. Check relevant decisions and specification approval status.
3. Identify Allowed-Files and Forbidden-Files before editing.
4. Work on a feature branch created from `main`.
5. Implement the smallest valid change.
6. Run the applicable verification procedures.
7. Review the complete diff and report exact evidence.
8. Submit a PR for mandatory human review.

Never push directly to `main`.

## Project Governance

- GitHub Issues and Projects are the task source of truth.
- Do not create or mirror project tasks in Linear.
- Do not commit temporary session handoffs.
- Antigravity is the active runtime adapter.
- Keep the Universal Base independent of project-specific bindings.
- Do not create duplicate `GEMINI.md` or legacy `.agents/workflows/`.
- Deferred milestones must not be implemented prematurely.
