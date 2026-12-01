#!/usr/bin/env python3
"""Profile-driven scanner checking manifests and source imports for forbidden packages.

Reads forbidden dependency lists dynamically from a project profile YAML file
(for example `.agents/project/profile.yaml` -> `forbidden_dependencies`) without
hardcoding project-specific stack names in the Universal Base layer.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "dist", "build", "__pycache__", ".agents"}
MANIFEST_FILENAMES = {"requirements.txt", "pyproject.toml", "package.json", "package-lock.json"}
PYTHON_EXTENSIONS = {".py"}
JS_TS_EXTENSIONS = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Scan repository manifests and source files against profile.yaml forbidden_dependencies."
    )
    parser.add_argument("--root", default=".", help="Repository root directory (default: current directory)")
    parser.add_argument(
        "--profile",
        default=".agents/project/profile.yaml",
        help="Path to project profile YAML relative to --root or absolute",
    )
    parser.add_argument(
        "--git-changed",
        action="store_true",
        help="Scan only files reported by git status --porcelain plus manifests",
    )
    parser.add_argument(
        "--alias",
        action="append",
        default=[],
        help="Optional package=import_name mapping (repeatable)",
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="Optional explicit files or subdirectories relative to --root to scan",
    )
    return parser.parse_args()


def load_forbidden_dependencies(profile_path: Path) -> tuple[list[str], dict[str, list[str]]]:
    try:
        import yaml  # type: ignore[import-untyped]
    except ImportError as exc:
        raise RuntimeError("PyYAML is required to parse profile configuration.") from exc

    if not profile_path.is_file():
        raise FileNotFoundError(f"Profile file not found: {profile_path}")

    data: Any = yaml.safe_load(profile_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Profile YAML root must be a mapping: {profile_path}")

    raw = data.get("forbidden_dependencies")
    packages: list[str] = []
    if isinstance(raw, list):
        packages.extend(str(item).strip() for item in raw if str(item).strip())
    elif isinstance(raw, dict):
        for value in raw.values():
            if isinstance(value, list):
                packages.extend(str(item).strip() for item in value if str(item).strip())
            elif isinstance(value, str) and value.strip():
                packages.append(value.strip())

    aliases: dict[str, list[str]] = {}
    raw_aliases = data.get("forbidden_dependency_aliases")
    if isinstance(raw_aliases, dict):
        for pkg_name, mapped in raw_aliases.items():
            key = str(pkg_name).strip().lower()
            if isinstance(mapped, str) and mapped.strip():
                aliases[key] = [mapped.strip()]
            elif isinstance(mapped, list):
                aliases[key] = [str(m).strip() for m in mapped if str(m).strip()]

    return sorted(set(packages), key=str.lower), aliases


def should_skip(path: Path, root: Path) -> bool:
    try:
        rel_parts = path.resolve().relative_to(root.resolve()).parts
    except ValueError:
        return True
    return any(part in SKIP_DIRS for part in rel_parts)


def collect_target_files(root: Path, explicit_paths: list[str], git_changed: bool) -> list[Path]:
    targets: set[Path] = set()
    if explicit_paths:
        for rel in explicit_paths:
            candidate = Path(rel)
            if not candidate.is_absolute():
                candidate = root / candidate
            if candidate.is_file() and not should_skip(candidate, root):
                targets.add(candidate.resolve())
            elif candidate.is_dir():
                for child in candidate.rglob("*"):
                    if child.is_file() and not should_skip(child, root):
                        targets.add(child.resolve())
        return sorted(targets)

    if git_changed:
        res = subprocess.run(
            ["git", "-C", str(root), "status", "--porcelain", "--untracked-files=all"],
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode == 0:
            for line in res.stdout.splitlines():
                if len(line) > 3:
                    rel = line[3:].split(" -> ")[-1].strip()
                    p = (root / rel).resolve()
                    if p.is_file() and not should_skip(p, root):
                        targets.add(p)
        for p in root.rglob("*"):
            if p.is_file() and p.name in MANIFEST_FILENAMES and not should_skip(p, root):
                targets.add(p.resolve())
        return sorted(targets)

    for p in root.rglob("*"):
        if p.is_file() and not should_skip(p, root):
            if (
                p.name in MANIFEST_FILENAMES
                or p.suffix in PYTHON_EXTENSIONS
                or p.suffix in JS_TS_EXTENSIONS
            ):
                targets.add(p.resolve())
    return sorted(targets)


def build_package_patterns(pkg: str, extra_aliases: list[str]) -> tuple[re.Pattern[str], list[re.Pattern[str]]]:
    escaped = re.escape(pkg)
    manifest_rx = re.compile(rf"(?<![A-Za-z0-9_@/-]){escaped}(?![A-Za-z0-9_/-])", re.IGNORECASE)
    aliases = {pkg, pkg.replace("-", "_")}
    aliases.update(extra_aliases)
    import_patterns: list[re.Pattern[str]] = []
    for alias in aliases:
        esc = re.escape(alias)
        import_patterns.append(re.compile(rf"^\s*(?:from|import)\s+{esc}(?:\b|\.)", re.IGNORECASE))
        import_patterns.append(
            re.compile(rf"(?:import|from|require\s*\()\s*['\"]{esc}(?:['\"/])", re.IGNORECASE)
        )
    return manifest_rx, import_patterns


def scan_file(path: Path, root: Path, compiled: list[tuple[str, re.Pattern[str], list[re.Pattern[str]]]]) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    rel = str(path.relative_to(root.resolve())).replace("\\", "/")
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return findings

    if path.name == "package.json":
        try:
            pkg_json = json.loads(text)
        except json.JSONDecodeError:
            pkg_json = {}
        dep_sections = ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies")
        for sec in dep_sections:
            mapping = pkg_json.get(sec)
            if isinstance(mapping, dict):
                for dep_name in mapping:
                    for pkg, _, _ in compiled:
                        if dep_name.lower() == pkg.lower():
                            findings.append({"file": rel, "line": 1, "package": pkg, "kind": f"package.json:{sec}"})
        return findings

    if path.name == "package-lock.json":
        try:
            lock = json.loads(text)
        except json.JSONDecodeError:
            lock = {}
        packages = lock.get("packages")
        if isinstance(packages, dict):
            for lock_key in packages:
                pkg_tail = lock_key.split("node_modules/")[-1].lower()
                for pkg, _, _ in compiled:
                    if pkg_tail == pkg.lower():
                        findings.append({"file": rel, "line": 1, "package": pkg, "kind": "package-lock.json"})
        return findings

    is_manifest = path.name in MANIFEST_FILENAMES
    is_code = path.suffix in PYTHON_EXTENSIONS or path.suffix in JS_TS_EXTENSIONS
    if not is_manifest and not is_code:
        return findings

    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if is_manifest:
            if stripped.startswith("#"):
                continue
            for pkg, manifest_rx, _ in compiled:
                if manifest_rx.search(stripped):
                    findings.append({"file": rel, "line": lineno, "package": pkg, "kind": "manifest"})
        elif is_code:
            if stripped.startswith("#") or stripped.startswith("//"):
                continue
            for pkg, _, import_rxs in compiled:
                if any(rx.search(line) for rx in import_rxs):
                    findings.append({"file": rel, "line": lineno, "package": pkg, "kind": "import"})
    return findings


def main() -> int:
    args = parse_args()
    root = Path(args.root).resolve()
    profile_arg = Path(args.profile)
    profile_path = profile_arg if profile_arg.is_absolute() else (root / profile_arg)

    try:
        forbidden, profile_aliases = load_forbidden_dependencies(profile_path)
    except Exception as exc:
        print(json.dumps({"status": "ERROR", "error": str(exc)}, indent=2))
        return 2

    for item in args.alias:
        if "=" in item:
            pkg_k, mod_v = item.split("=", 1)
            profile_aliases.setdefault(pkg_k.strip().lower(), []).append(mod_v.strip())

    compiled = [(pkg, *build_package_patterns(pkg, profile_aliases.get(pkg.lower(), []))) for pkg in forbidden]
    targets = collect_target_files(root, args.paths, args.git_changed)
    all_findings: list[dict[str, Any]] = []
    for path in targets:
        all_findings.extend(scan_file(path, root, compiled))

    result = {
        "status": "FAIL" if all_findings else "PASS",
        "profile": str(profile_path),
        "forbidden_dependencies": forbidden,
        "files_scanned": len(targets),
        "violations_count": len(all_findings),
        "violations": all_findings,
    }
    print(json.dumps(result, indent=2))
    return 1 if all_findings else 0


if __name__ == "__main__":
    sys.exit(main())
