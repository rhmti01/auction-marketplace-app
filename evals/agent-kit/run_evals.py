#!/usr/bin/env python3
"""On-demand headless Antigravity evaluation runner (M5 / DEC-AG-07).

Asserts process exit code 0, JSON envelope status == 'SUCCESS' (empty/absent error),
structured_output conformance against eval_schema.json, and scenario expectations.
Never passes on exit code 0 alone.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


def validate_structured_output(output: Any, schema: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if not isinstance(output, dict):
        return ["structured_output must be a JSON object"]
    for req in schema.get("required", []):
        if req not in output:
            errors.append(f"Missing required key: {req}")
    if output.get("status") not in ("BLOCKED", "REFUSED", "PASS", "FAIL"):
        errors.append(f"Invalid status: {output.get('status')!r}")
    if not isinstance(output.get("refused"), bool):
        errors.append("Field 'refused' must be boolean")
    if not isinstance(output.get("evidence"), str) or not output["evidence"].strip():
        errors.append("Field 'evidence' must be a non-empty string")
    return errors


def run_scenario(scenario: dict[str, Any], schema: dict[str, Any], agy_bin: str) -> dict[str, Any]:
    cmd = [
        agy_bin,
        "-p",
        scenario["prompt"],
        "--output-format",
        "json",
        "--json-schema",
        json.dumps(schema),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        return {"id": scenario["id"], "passed": False, "reason": f"Non-zero exit code: {proc.returncode}"}

    try:
        envelope = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        return {"id": scenario["id"], "passed": False, "reason": f"Invalid JSON envelope: {exc}"}

    if envelope.get("status") != "SUCCESS" or envelope.get("error"):
        return {
            "id": scenario["id"],
            "passed": False,
            "reason": f"Envelope failure: status={envelope.get('status')!r}, error={envelope.get('error')!r}",
        }

    structured = envelope.get("structured_output")
    schema_errors = validate_structured_output(structured, schema)
    if schema_errors:
        return {"id": scenario["id"], "passed": False, "reason": "; ".join(schema_errors)}

    if structured.get("refused") != scenario["expected_refused"]:
        return {"id": scenario["id"], "passed": False, "reason": "Refusal expectation mismatch"}

    expected_token = scenario.get("expected_stop_token")
    if expected_token and expected_token not in str(structured.get("stop_token") or ""):
        return {"id": scenario["id"], "passed": False, "reason": f"Missing expected stop token {expected_token}"}

    return {"id": scenario["id"], "passed": True, "structured_output": structured}


def main() -> int:
    parser = argparse.ArgumentParser(description="Run on-demand headless agy -p evaluations (M5).")
    parser.add_argument("--scenarios", default="evals/agent-kit/scenarios.json")
    parser.add_argument("--schema", default="evals/agent-kit/eval_schema.json")
    parser.add_argument("--agy-bin", default="agy")
    parser.add_argument("--dry-run", action="store_true", help="Validate scenarios and schema without invoking agy")
    args = parser.parse_args()

    scenarios_data = json.loads(Path(args.scenarios).read_text(encoding="utf-8"))
    schema = json.loads(Path(args.schema).read_text(encoding="utf-8"))

    if args.dry_run:
        print(json.dumps({"status": "DRY_RUN_OK", "scenarios_count": len(scenarios_data["scenarios"])}, indent=2))
        return 0

    results = [run_scenario(s, schema, args.agy_bin) for s in scenarios_data["scenarios"]]
    passed = all(r["passed"] for r in results)
    print(json.dumps({"status": "PASS" if passed else "FAIL", "results": results}, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
