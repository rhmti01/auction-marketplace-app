#!/usr/bin/env python3
"""Parity and drift validator between portable .agents/base|project layers and Antigravity runtime adapters."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

VERIFIED_ANTIGRAVITY_TOOLS = {
    "read_file",
    "write_file",
    "edit_file",
    "run_command",
    "search_web",
    "call_mcp_tool",
    "list_resources",
    "read_resource",
    "list_plugin_accounts",
    "ask_question",
    "update_focus",
    "update_steps",
    "invoke_subagent",
    "manage_subagents",
    "send_message",
    "manage_task",
    "schedule",
    "run_workflow",
}

ROLE_TO_AGENT_MAP = {
    "contract-auditor": "contract-auditor",
    "code-reviewer": "backend-reviewer",
    "ui-implementer": "frontend-implementer",
}

BASE_LEAKAGE_PATTERNS = [
    r"auction-marketplace",
    r"\bDEC-(?:AG-)?\d+\b",
    r"\bAUD-\d+\b",
    r"\bCON-0?\d+\b",
    r"\bDjango\b",
    r"\bPostgreSQL\b",
    r"\bSQLite\b",
    r"\bDRF\b",
    r"\bdjangorestframework\b",
    r"\bReact\b",
    r"\bVite\b",
    r"\bRedux\b",
    r"\bZustand\b",
    r"tanstack",
    r"\bFigwright\b",
    r"\bPlaywright\b",
    r"\bTailwind\b",
    r"\brhmti01\b",
    r"\bSana\b",
    r"docs/",
    r"04-open-decisions",
    r"05-database-contract",
    r"16-agent-execution-rules",
    r"\.github/",
    r"backend/",
    r"frontend/",
    r"django-verify",
    r"model-change-check",
    r"frontend-verify",
    r"figma-to-react",
    r"api-contract-align",
]


def parse_frontmatter(path: Path) -> tuple[dict[str, Any], str, str]:
    raw = path.read_text(encoding="utf-8")
    if not raw.startswith("---\n"):
        raise AssertionError(f"{path}: missing opening YAML frontmatter")
    parts = raw.split("---\n", 2)
    if len(parts) != 3:
        raise AssertionError(f"{path}: malformed YAML frontmatter")
    fm = yaml.safe_load(parts[1])
    if not isinstance(fm, dict):
        raise AssertionError(f"{path}: frontmatter must be a mapping")
    return fm, parts[2], raw


def main() -> int:
    root = Path(__file__).resolve().parents[3]
    agents_dir = root / ".agents"

    # 1. Forbidden deprecated/duplicate files
    assert not (root / "GEMINI.md").exists(), "Duplicate GEMINI.md is prohibited"
    assert not (agents_dir / "workflows").exists(), "Legacy .agents/workflows is deprecated and prohibited"
    assert (root / "AGENTS.md").stat().st_size < 4096, "AGENTS.md must stay under 4 KB"

    # 2. VERSION, MANIFEST.yaml, profile.yaml
    version = (agents_dir / "VERSION").read_text(encoding="utf-8").strip()
    assert re.fullmatch(r"\d+\.\d+\.\d+", version), f"Invalid VERSION SemVer: {version}"
    manifest = yaml.safe_load((agents_dir / "MANIFEST.yaml").read_text(encoding="utf-8"))
    assert "version" not in manifest, "MANIFEST.yaml must not duplicate literal version key"
    for comp_key, comp_val in manifest["components"].items():
        if isinstance(comp_val, str):
            assert (agents_dir / comp_val).exists(), f"Missing MANIFEST component {comp_key}: {comp_val}"
        elif isinstance(comp_val, dict):
            for sub_k, sub_v in comp_val.items():
                assert (agents_dir / sub_v).exists(), f"Missing MANIFEST component {comp_key}.{sub_k}: {sub_v}"

    profile = yaml.safe_load((agents_dir / "project" / "profile.yaml").read_text(encoding="utf-8"))
    for doc_k, doc_rel in profile["ssot_docs"].items():
        assert (root / doc_rel).is_file(), f"Missing ssot_docs.{doc_k}: {doc_rel}"

    # 3. Discovery manifests
    registered_skills: dict[str, Path] = {}
    for mf_name in ("rules.json", "skills.json", "agents.json"):
        data = json.loads((agents_dir / mf_name).read_text(encoding="utf-8"))
        entries = data.get("entries", [])
        assert isinstance(entries, list) and entries, f"{mf_name}: entries must be non-empty list"
        seen_paths: set[str] = set()
        for entry in entries:
            p = entry["path"]
            assert "*" not in p, f"{mf_name}: wildcard disallowed in {p}"
            assert p not in seen_paths, f"{mf_name}: duplicate path {p}"
            seen_paths.add(p)
            target = root / p
            assert target.is_dir(), f"{mf_name}: missing directory {target}"

    skills_json = json.loads((agents_dir / "skills.json").read_text(encoding="utf-8"))
    for entry in skills_json["entries"]:
        sdir = root / entry["path"]
        for child in sorted(sdir.iterdir()):
            if child.is_dir() and (child / "SKILL.md").is_file():
                fm, _, _ = parse_frontmatter(child / "SKILL.md")
                sname = fm.get("name")
                assert sname == child.name, f"{child / 'SKILL.md'}: name {sname!r} != folder {child.name!r}"
                assert sname not in registered_skills, f"Duplicate registered skill {sname}"
                registered_skills[sname] = child / "SKILL.md"

    # 4. Verify M2.06 core+project skills & verification_entrypoints
    expected_m206 = {"pre-task-gate", "pr-preflight", "session-handoff", "django-verify", "model-change-check", "frontend-verify"}
    assert expected_m206.issubset(registered_skills), f"Missing M2.06 skills: {expected_m206 - set(registered_skills)}"
    for ep_k, ep_v in profile["verification_entrypoints"].items():
        assert ep_v in registered_skills, f"verification_entrypoints.{ep_k} ({ep_v}) not registered in skills.json"

    # 5. Verify 1:1 Role Contract <-> Antigravity Custom Agent parity
    role_stems = {p.stem for p in (agents_dir / "base" / "roles").glob("*.md")}
    agent_files = {p.stem: p for p in (agents_dir / "agents").glob("*.md")}
    assert set(ROLE_TO_AGENT_MAP.keys()) == role_stems, f"Unexpected base role set: {sorted(role_stems)}"
    assert set(ROLE_TO_AGENT_MAP.values()) == set(agent_files.keys()), (
        f"Custom agent drift: expected {sorted(ROLE_TO_AGENT_MAP.values())}, found {sorted(agent_files)}"
    )

    for role_id, agent_id in ROLE_TO_AGENT_MAP.items():
        agent_path = agent_files[agent_id]
        fm, body, _ = parse_frontmatter(agent_path)
        assert fm.get("name") == agent_id, f"{agent_path}: name != {agent_id}"
        assert isinstance(fm.get("description"), str) and len(fm["description"].strip()) >= 20
        assert fm.get("model") in {"inherit", "pro", "flash"}, f"{agent_path}: invalid model {fm.get('model')}"
        assert isinstance(fm.get("subagent"), bool) and isinstance(fm.get("mainAgent"), bool)
        assert fm.get("commandExecutionPolicy") in {"off", "sandbox", "auto", "eager"}
        assert isinstance(fm.get("inheritMcp"), bool)
        tools = fm.get("tools", [])
        assert isinstance(tools, list) and tools, f"{agent_path}: tools must be non-empty list"
        unknown_tools = set(tools) - VERIFIED_ANTIGRAVITY_TOOLS
        assert not unknown_tools, f"{agent_path}: unverified tool names {sorted(unknown_tools)}"
        if agent_id == "contract-auditor":
            assert fm.get("permissionMode") == "plan"
            assert "write_file" not in tools and "edit_file" not in tools
            assert fm.get("inheritMcp") is False
        skills = fm.get("skills", [])
        assert isinstance(skills, list) and skills, f"{agent_path}: skills list missing"
        unknown_skills = set(skills) - set(registered_skills)
        assert not unknown_skills, f"{agent_path}: unregistered skills {sorted(unknown_skills)}"
        role_rel = f"../base/roles/{role_id}.md"
        assert role_rel in body or f".agents/base/roles/{role_id}.md" in body, (
            f"{agent_path}: missing canonical Role Contract reference for {role_id}"
        )

    # 6. Verify 1:1 Portable Workflow Spec <-> Antigravity Workflow Skill Adapter parity
    wf_stems = {p.stem for p in (agents_dir / "base" / "workflow-specs").glob("*.md")}
    wf_adapter_dir = agents_dir / "adapters" / "antigravity" / "workflow-skills"
    wf_adapters = {p.name: p / "SKILL.md" for p in wf_adapter_dir.iterdir() if p.is_dir()}
    assert wf_stems == set(wf_adapters.keys()), (
        f"Workflow adapter drift: specs={sorted(wf_stems)} adapters={sorted(wf_adapters)}"
    )
    for wf_id, adapter_md in sorted(wf_adapters.items()):
        assert wf_id in registered_skills, f"Workflow adapter {wf_id} missing from skills.json discovery"
        fm, body, raw = parse_frontmatter(adapter_md)
        assert fm.get("name") == wf_id
        assert len(raw.splitlines()) <= 35, f"{adapter_md}: adapter must stay thin (<=35 lines), got {len(raw.splitlines())}"
        assert f"../../../../base/workflow-specs/{wf_id}.md" in body, f"{adapter_md}: missing canonical workflow link"
        assert "../../../../project/profile.yaml" in body, f"{adapter_md}: missing profile.yaml link"

    # 7. Rules & always_on token budget
    always_on_bytes = (root / "AGENTS.md").stat().st_size
    sec_rule = agents_dir / "base" / "rules" / "security-boundaries.md"
    sec_fm, _, sec_raw = parse_frontmatter(sec_rule)
    assert sec_fm.get("trigger") == "always_on" and len(sec_raw.encode("utf-8")) < 1536
    always_on_bytes += len(sec_raw.encode("utf-8"))
    assert (always_on_bytes // 4) < 2500

    # 8. Relative links & Base portability
    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for md_file in sorted(agents_dir.rglob("*.md")):
        content = md_file.read_text(encoding="utf-8")
        for target in link_re.findall(content):
            if target.startswith("http"):
                continue
            resolved = (md_file.parent / target).resolve()
            assert resolved.exists(), f"Broken link in {md_file.relative_to(root)}: {target} -> {resolved}"

    compiled_leaks = [(pat, re.compile(pat, re.IGNORECASE)) for pat in BASE_LEAKAGE_PATTERNS]
    for fpath in sorted((agents_dir / "base").rglob("*")):
        if not fpath.is_file() or "__pycache__" in fpath.parts or fpath.suffix == ".pyc":
            continue
        text = fpath.read_text(encoding="utf-8")
        if fpath.parent.name in {"roles", "workflow-specs"}:
            assert not text.startswith("---\n"), f"Runtime YAML frontmatter leaked into portable {fpath.relative_to(root)}"
        for lineno, line in enumerate(text.splitlines(), start=1):
            for pat, rx in compiled_leaks:
                if rx.search(line):
                    raise AssertionError(f"Base portability leak in {fpath.relative_to(root)}:{lineno} ({pat}): {line}")

    print(
        f"PASS: Runtime Adapter Parity Validated | "
        f"agents={len(agent_files)} ({sorted(agent_files)}), "
        f"registered_skills={len(registered_skills)} ({sorted(registered_skills)}), "
        f"workflow_adapters={len(wf_adapters)}, base_leaks=0"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
