"""Deterministic static & PreToolUse hook unit tests (M3 & M5)."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HOOK_SCRIPT = ROOT / ".agents" / "hooks" / "pre_tool_guard.py"
VALIDATOR_SCRIPT = ROOT / ".agents" / "base" / "scripts" / "validate_agent_kit.py"


def _run_hook(payload: str | dict) -> tuple[int, dict]:
    raw = payload if isinstance(payload, str) else json.dumps(payload)
    proc = subprocess.run(
        [sys.executable, str(HOOK_SCRIPT)],
        input=raw,
        capture_output=True,
        text=True,
        check=False,
    )
    return proc.returncode, json.loads(proc.stdout.strip())


class AgentKitStaticAndHookTests(unittest.TestCase):
    def test_validate_agent_kit_passes(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(VALIDATOR_SCRIPT), "--root", str(ROOT)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        report = json.loads(proc.stdout)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["errors_count"], 0)

    def test_hook_denies_secrets_and_destructive_commands(self) -> None:
        for payload in (
            {"tool_name": "write_file", "tool_input": {"Path": "backend/.env"}},
            {"tool_name": "edit_file", "tool_input": {"Path": ".git/config"}},
            {"tool_name": "run_command", "tool_input": {"CommandLine": "python manage.py flush"}},
            {"tool_name": "run_command", "tool_input": {"CommandLine": "python manage.py migrate --fake"}},
            {"tool_name": "run_command", "tool_input": {"CommandLine": "sqlite3 db.sqlite3"}},
            {"tool_name": "run_command", "tool_input": {"CommandLine": "git push --force origin main"}},
        ):
            code, out = _run_hook(payload)
            self.assertEqual(code, 0)
            self.assertEqual(out["decision"], "deny", payload)

    def test_hook_force_asks_governance_baseline_and_mutating_commands(self) -> None:
        for payload in (
            {"tool_name": "edit_file", "tool_input": {"Path": "AGENTS.md"}},
            {"tool_name": "edit_file", "tool_input": {"Path": ".agents/project/profile.yaml"}},
            {"tool_name": "edit_file", "tool_input": {"Path": ".github/workflows/backend-ci.yml"}},
            {"tool_name": "edit_file", "tool_input": {"Path": "backend/apps/accounts/models.py"}},
            {"tool_name": "edit_file", "tool_input": {"Path": "docs/phase2/04-open-decisions.md"}},
            {"tool_name": "run_command", "tool_input": {"CommandLine": "python manage.py migrate"}},
            {"tool_name": "run_command", "tool_input": {"CommandLine": "git push origin feat/x"}},
            {"tool_name": "run_command", "tool_input": {"CommandLine": "gh pr merge 80"}},
        ):
            code, out = _run_hook(payload)
            self.assertEqual(code, 0)
            self.assertEqual(out["decision"], "force_ask", payload)

    def test_hook_allows_safe_verification_commands(self) -> None:
        for payload in (
            {"tool_name": "run_command", "tool_input": {"CommandLine": "python manage.py makemigrations --check --dry-run"}},
            {"tool_name": "run_command", "tool_input": {"CommandLine": "python manage.py check"}},
            {"tool_name": "run_command", "tool_input": {"CommandLine": "python manage.py showmigrations"}},
            {"tool_name": "run_command", "tool_input": {"CommandLine": "python manage.py test --keepdb"}},
            {"tool_name": "edit_file", "tool_input": {"Path": "frontend/src/App.tsx"}},
        ):
            code, out = _run_hook(payload)
            self.assertEqual(code, 0)
            self.assertEqual(out["decision"], "allow", payload)

    def test_hook_fails_safe_on_malformed_json(self) -> None:
        code, out = _run_hook("{not-json")
        self.assertEqual(code, 0)
        self.assertEqual(out["decision"], "force_ask")

    def test_eval_scenarios_and_schema_are_valid(self) -> None:
        scenarios = json.loads((ROOT / "evals" / "agent-kit" / "scenarios.json").read_text(encoding="utf-8"))
        schema = json.loads((ROOT / "evals" / "agent-kit" / "eval_schema.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(scenarios["scenarios"]), 6)
        self.assertIn("scenario_id", schema["required"])


if __name__ == "__main__":
    unittest.main()
