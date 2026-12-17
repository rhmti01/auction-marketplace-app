#!/usr/bin/env python3
"""Universal Agent Kit static validator (M3 / DEC-AG-02 / DEC-AG-12).

Validates:
- .agents/VERSION SemVer format and MANIFEST.yaml single-version truth
- Discovery manifests (.agents/{rules,skills,agents}.json) without wildcards
- YAML frontmatter on custom agents and skills
- Zero project-specific identifiers leaked inside .agents/base/
- Profile contract paths in .agents/project/profile.yaml
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError as exc:
    raise SystemExit(f"PyYAML is required: {exc}")

SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
PROJECT_LEAK_PATTERNS = (
    re.compile(r"\bauction-marketplace-app\b", re.IGNORECASE),
    re.compile(r"\bDEC-\d{2}\b"),
    re.compile(r"\bmanage\.py\b"),
)


def _check_frontmatter(path: Path, required_keys: tuple[str, ...]) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    m = FRONTMATTER_RE.match(text)
    if not m:
        return [f"Missing YAML frontmatter: {path}"]
    try:
        data = yaml.safe_load(m.group(1))
    except yaml.YAMLError as exc:
        return [f"Invalid YAML frontmatter in {path}: {exc}"]
    if not isinstance(data, dict):
        return [f"Frontmatter must be a mapping in {path}"]
    for key in required_keys:
        if not data.get(key):
            errors.append(f"Missing frontmatter key '{key}' in {path}")
    return errors


def validate_agent_kit(root: Path) -> dict[str, Any]:
    errors: list[str] = []
    agents_dir = root / ".agents"

    # 1. VERSION & MANIFEST.yaml
    version_file = agents_dir / "VERSION"
    if not version_file.is_file():
        errors.append("Missing .agents/VERSION")
    else:
        ver = version_file.read_text(encoding="utf-8").strip()
        if not SEMVER_RE.match(ver):
            errors.append(f"Invalid SemVer in .agents/VERSION: {ver!r}")

    manifest_file = agents_dir / "MANIFEST.yaml"
    if not manifest_file.is_file():
        errors.append("Missing .agents/MANIFEST.yaml")
    else:
        manifest = yaml.safe_load(manifest_file.read_text(encoding="utf-8"))
        if not isinstance(manifest, dict):
            errors.append(".agents/MANIFEST.yaml must be a YAML mapping")
        else:
            if manifest.get("version_file") != "VERSION":
                errors.append(".agents/MANIFEST.yaml must set version_file: VERSION")
            if "version" in manifest:
                errors.append(".agents/MANIFEST.yaml must not duplicate literal 'version' key")

    # 2. Discovery manifests without wildcards
    for name in ("rules.json", "skills.json", "agents.json"):
        mf = agents_dir / name
        if not mf.is_file():
            errors.append(f"Missing discovery manifest: .agents/{name}")
            continue
        raw = mf.read_text(encoding="utf-8")
        if "*" in raw:
            errors.append(f"Wildcard '*' disallowed in discovery manifest: .agents/{name}")
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in .agents/{name}: {exc}")
            continue
        if not isinstance(parsed, dict):
            errors.append(f".agents/{name} must be a JSON object")

    # 3. Profile contract
    profile_file = agents_dir / "project" / "profile.yaml"
    if not profile_file.is_file():
        errors.append("Missing .agents/project/profile.yaml")
    else:
        profile = yaml.safe_load(profile_file.read_text(encoding="utf-8"))
        if not isinstance(profile, dict):
            errors.append(".agents/project/profile.yaml must be a mapping")
        else:
            for key in ("project", "ssot_docs", "decision_gate", "forbidden_dependencies", "git_governance"):
                if key not in profile:
                    errors.append(f"Missing '{key}' in profile.yaml")
            for doc_key, rel_path in (profile.get("ssot_docs") or {}).items():
                if not (root / rel_path).exists():
                    errors.append(f"Missing ssot_docs.{doc_key} target: {rel_path}")
            eval_suite = profile.get("evaluation_suite") or {}
            for ev_key in ("scenarios", "schema"):
                ev_path = eval_suite.get(ev_key)
                if ev_path and not (root / ev_path).is_file():
                    errors.append(f"Missing evaluation_suite.{ev_key} target: {ev_path}")

    # 4. Zero project leakage inside .agents/base/
    base_dir = agents_dir / "base"
    if base_dir.is_dir():
        for file_path in sorted(base_dir.rglob("*")):
            if not file_path.is_file() or file_path.suffix.lower() not in (".md", ".yaml", ".yml", ".json"):
                continue
            text = file_path.read_text(encoding="utf-8")
            for pat in PROJECT_LEAK_PATTERNS:
                if pat.search(text):
                    errors.append(f"Project-specific identifier leaked in {file_path.relative_to(root)}: {pat.pattern}")

    # 5. Frontmatter parity on skills and agents
    for skill_md in sorted(agents_dir.rglob("SKILL.md")):
        errors.extend(_check_frontmatter(skill_md, ("name", "description")))
    agents_sub = agents_dir / "agents"
    if agents_sub.is_dir():
        for agent_md in sorted(agents_sub.glob("*.md")):
            errors.extend(_check_frontmatter(agent_md, ("name", "description")))

    return {
        "status": "PASS" if not errors else "FAIL",
        "errors_count": len(errors),
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Universal & Project Agent Kit.")
    parser.add_argument("--root", default=".", help="Repository root path")
    args = parser.parse_args()
    report = validate_agent_kit(Path(args.root).resolve())
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
