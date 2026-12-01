# M2.08 Integration Audit and Closeout

Date: 2026-12-01

Decision: **PARTIAL** — static integration checks pass, but runtime enforcement and task governance are not fully verified.

## Scope and inventory

At audit start, branch `feat/p2-05-agent-kit-completion` was at `44e0730`; the sole untracked path was `docs/contracts/openapi.yaml`, which was preserved. GitHub Issue #12, `P2-05 — Engineering Agent Kit Completion (M2.04–M2.08)`, confirms the infrastructure audit scope and database impact of NONE. Its retrieved description ends during the frontend security section and does not specify an Allowed-Files list. The user explicitly authorized the validator and this report for M2.08, prohibited application and contract changes, and required the current branch to be retained. No database change was made.

The audited agent inventory comprises `.agents/MANIFEST.yaml`, `VERSION`, the three discovery JSON registries, the project profile, and:

- Base: three role contracts, five workflow specifications, one security rule, three skills, and the forbidden-stack scanner.
- Project: three rules, three skills, and the backend static checker.
- Antigravity: three agent bindings, five workflow skill adapters, and the parity validator. The registries expose eleven skills and four rules in total.

The audit examined the agent tree and the architecture, roadmap, decision register, ADR-001, repository instructions and Phase 2 decision, database and execution contracts. The parity validator checks role-to-agent and workflow-to-adapter mappings, registry paths, project source-of-truth paths, agent skill references, relative Markdown links under `.agents/`, and configured base leakage patterns. It is not a general proof of semantic consistency or all Markdown references across the repository. The portable workflows mention Antigravity when describing what they are not; that is descriptive coupling, not a runtime binding.

## Security and boundaries

The auditor binding excludes file-write tools, disables inherited MCP, sets `permissionMode: plan`, and restricts `run_command` by instruction to non-mutating inspection. Backend and frontend bindings declare their respective file ownership and decision gates; the backend reviewer defaults to inspect-only, and frontend inheritance of MCP and write tools is scoped by instructions. Human approval and OPEN-decision stops are specified in the contracts. These are configuration and instruction findings, not proof of operating-system enforcement: `run_command` remains available to the auditor, and write tools and inherited MCP are available to the frontend agent. The effect of sandbox, plan mode, and those restrictions against adversarial commands was not tested. M3 hooks and their live fail-open/approval behavior remain deferred under proposed `DEC-AG-05`, `DEC-AG-07`, and `DEC-AG-09`; do not treat them as active controls.

## Verification evidence

- `C:/msys64/ucrt64/bin/python.exe .agents/adapters/antigravity/validate_runtime_adapters.py`: initially **FAIL** using the same system interpreter, `UnicodeDecodeError` on ignored Python bytecode; after the repair **PASS**, 3 agents, 11 registered skills, 5 workflow adapters, and zero matches for configured base-leak patterns. This includes the registry, role/workflow parity and `.agents/` Markdown link checks described above.
- `C:/msys64/ucrt64/bin/python.exe .agents/base/scripts/forbidden_stack_scan.py`: **PASS**, 81 files scanned, zero violations.
- `python -c "import ast,pathlib; files=list(pathlib.Path('.agents').rglob('*.py')); [ast.parse(path.read_bytes(), filename=str(path)) for path in files]; print('PASS: syntax checked',len(files),'Python scripts')"`: **PASS**, 3 scripts; no bytecode written by this check.
- From `backend/`, `.\.venv\Scripts\python.exe ../.agents/project/skills/django-verify/scripts/check_adr001_backend.py`: **PASS**, PostgreSQL engine, no DRF, DjangoTemplates enabled, clean requirements. An initial run with system `python` **failed** because Django was unavailable there.
- `git diff --check`: **PASS** for tracked changes. Git warned that LF will be replaced by CRLF for the validator on a future Git operation. The report's untracked-file whitespace was checked separately before staging.
- Full frontend and PostgreSQL regression suites were not run: the change is confined to an agent validator and documentation, with no application changes. Runtime discovery, destructive-command denial and adversarial permission enforcement were not independently tested.

Developer-reported manual evidence, not executed by this auditor: Antigravity discovered three custom agents, eleven skills, four workspace rules and five workflow adapters, and invoked the contract-auditor subagent successfully.

The engineering interpreter is Python 3.11.7 with PyYAML 6.0.4. The backend `.venv` lacks PyYAML, so these engineering validators require a PyYAML-enabled interpreter; no change to backend requirements was necessary. The validation results above are observed evidence.

## Repair and remaining work

The parity validator read every file in the base tree as UTF-8, including generated `__pycache__` bytecode, causing a crash on a normal populated workspace. It now skips bytecode and cache directories while retaining checks of other base files. The existing cached bytecode provided the observed failure and successful rerun condition.

Before a full closeout, obtain human PR review and satisfy remaining acceptance gates; independently verify the actual runtime enforcement boundaries if a stronger security claim is required. Issue #12's retrieved description is incomplete, so any additional issue-specific requirements need owner confirmation. M3 remains blocked by its proposed decisions; no later milestone is authorized by this report. Existing project OPEN decisions and DRAFT contracts remain unchanged.
