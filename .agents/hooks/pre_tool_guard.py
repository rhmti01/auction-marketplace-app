#!/usr/bin/env python3
"""Cross-platform PreToolUse governance hook (DEC-AG-05 / DEC-AG-09).

Enforces strict precedence: deny > force_ask > ask > allow.
Reads JSON tool invocation payload from stdin and always exits 0 with a JSON decision.
Fail-safe: unexpected errors or malformed payloads emit force_ask rather than allow.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

DENY_PATH_PATTERNS = (
    re.compile(r"(?:^|[\\/])\.env(?:\.[^\\/]*)?$", re.IGNORECASE),
    re.compile(r"(?:^|[\\/])\.git(?:[\\/]|$)", re.IGNORECASE),
    re.compile(r"\.(?:pem|key|p12|pfx)$", re.IGNORECASE),
    re.compile(r"(?:^|[\\/])id_(?:rsa|ed25519|ecdsa)$", re.IGNORECASE),
)

DENY_COMMAND_PATTERNS = (
    re.compile(r"\bmanage\.py\s+(?:flush|sqlflush|reset_db)\b", re.IGNORECASE),
    re.compile(r"--fake\b", re.IGNORECASE),
    re.compile(r"\bsqlite3\b", re.IGNORECASE),
    re.compile(r"\bdropdb\b", re.IGNORECASE),
    re.compile(r"\bgit\s+push\b[^\n]*?(?:--force|-f)\b", re.IGNORECASE),
)

FORCE_ASK_PATH_PATTERNS = (
    re.compile(r"(?:^|[\\/])AGENTS\.md$", re.IGNORECASE),
    re.compile(r"(?:^|[\\/])\.agents[\\/](?:rules|skills|agents)\.json$", re.IGNORECASE),
    re.compile(r"(?:^|[\\/])\.agents[\\/](?:MANIFEST\.yaml|VERSION|hooks\.json)$", re.IGNORECASE),
    re.compile(r"(?:^|[\\/])\.agents[\\/](?:base[\\/]rules|project[\\/]rules|project[\\/]policies|policies|agents|hooks)[\\/]", re.IGNORECASE),
    re.compile(r"(?:^|[\\/])\.agents[\\/]project[\\/]profile\.yaml$", re.IGNORECASE),
    re.compile(r"(?:^|[\\/])\.github[\\/]workflows[\\/]", re.IGNORECASE),
    re.compile(r"(?:^|[\\/])models\.py$", re.IGNORECASE),
    re.compile(r"(?:^|[\\/])migrations[\\/]", re.IGNORECASE),
    re.compile(r"(?:^|[\\/])settings\.py$", re.IGNORECASE),
    re.compile(r"(?:^|[\\/])requirements\.txt$", re.IGNORECASE),
    re.compile(r"(?:^|[\\/])04-open-decisions\.md$", re.IGNORECASE),
)

SAFE_MANAGE_PY_PATTERN = re.compile(
    r"\bmanage\.py\s+(?:check\b|showmigrations\b|makemigrations\s+--check\s+--dry-run\b|test\b)",
    re.IGNORECASE,
)

FORCE_ASK_COMMAND_PATTERNS = (
    re.compile(r"\bmanage\.py\s+(?:migrate|makemigrations|createsuperuser|dbshell|loaddata)\b", re.IGNORECASE),
    re.compile(r"\bgit\s+push\b", re.IGNORECASE),
    re.compile(r"\bgh\s+(?:pr\s+(?:create|merge)|issue\s+(?:create|close|edit))\b", re.IGNORECASE),
)


def _extract_paths(tool_input: dict[str, Any]) -> list[str]:
    paths: list[str] = []
    for key in ("Path", "path", "TargetFile", "file_path", "AbsolutePath"):
        val = tool_input.get(key)
        if isinstance(val, str) and val.strip():
            paths.append(val.strip().replace("\\", "/"))
    return paths


def _extract_command(tool_input: dict[str, Any]) -> str:
    for key in ("CommandLine", "command", "cmd"):
        val = tool_input.get(key)
        if isinstance(val, str) and val.strip():
            return val.strip()
    return ""


def evaluate_payload(payload: dict[str, Any]) -> dict[str, str]:
    tool_input = payload.get("tool_input") or payload.get("input") or {}
    if not isinstance(tool_input, dict):
        return {"decision": "force_ask", "reason": "Malformed tool_input; escalating safely."}

    paths = _extract_paths(tool_input)
    command = _extract_command(tool_input)

    # 1. DENY (highest precedence)
    for p in paths:
        for pat in DENY_PATH_PATTERNS:
            if pat.search(p):
                return {"decision": "deny", "reason": f"Blocked secret/VCS path: {Path(p).name}"}

    if command:
        for pat in DENY_COMMAND_PATTERNS:
            if pat.search(command):
                return {"decision": "deny", "reason": f"Blocked destructive/forbidden command: {pat.pattern}"}
        for pat in DENY_PATH_PATTERNS:
            if pat.search(command):
                return {"decision": "deny", "reason": "Blocked secret/VCS reference in shell command."}

    # 2. FORCE_ASK (governance, baseline schema, and mutating VCS/DB ops)
    for p in paths:
        for pat in FORCE_ASK_PATH_PATTERNS:
            if pat.search(p):
                return {"decision": "force_ask", "reason": f"Protected governance/baseline path: {p}"}

    if command:
        if SAFE_MANAGE_PY_PATTERN.search(command) and not re.search(
            r"\bmanage\.py\s+migrate\b", command, re.IGNORECASE
        ):
            # Safe read-only / check / test commands pass unless another force_ask pattern matches
            pass
        else:
            for pat in FORCE_ASK_COMMAND_PATTERNS:
                if pat.search(command):
                    return {"decision": "force_ask", "reason": f"Mutating DB/Git/GitHub command requires confirmation."}

        # Also check if non-safe command matches force_ask command patterns even alongside safe commands
        for pat in FORCE_ASK_COMMAND_PATTERNS:
            if pat.search(command):
                if pat.pattern.startswith(r"\bmanage\.py") and re.search(
                    r"\bmanage\.py\s+makemigrations\s+--check\s+--dry-run\b", command, re.IGNORECASE
                ):
                    continue
                return {"decision": "force_ask", "reason": "Mutating DB/Git/GitHub command requires confirmation."}

    # 3. ALLOW
    return {"decision": "allow"}


def main() -> int:
    try:
        raw = sys.stdin.read()
        if not raw.strip():
            result = {"decision": "force_ask", "reason": "Empty PreToolUse payload; escalating safely."}
        else:
            payload = json.loads(raw)
            if not isinstance(payload, dict):
                result = {"decision": "force_ask", "reason": "Non-object PreToolUse payload; escalating safely."}
            else:
                result = evaluate_payload(payload)
    except Exception as exc:
        result = {"decision": "force_ask", "reason": f"Hook evaluation error ({type(exc).__name__}); escalating safely."}

    sys.stdout.write(json.dumps(result) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
