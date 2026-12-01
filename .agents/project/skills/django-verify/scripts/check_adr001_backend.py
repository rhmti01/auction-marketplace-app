#!/usr/bin/env python3
"""Read-only ADR-001 backend policy check mirroring .github/workflows/backend-ci.yml.

Must be invoked using the backend Python environment (for example
`backend/.venv/Scripts/python.exe` on Windows or `python` in CI) from `backend/`
or anywhere via `--backend-dir`. Does not touch `.env` secrets or mutate DB state.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify ADR-001 PostgreSQL-only and zero-DRF backend configuration.")
    parser.add_argument("--backend-dir", default=".", help="Path to Django backend directory (default: current dir)")
    args = parser.parse_args()

    backend_dir = Path(args.backend_dir).resolve()
    req_file = backend_dir / "requirements.txt"
    if not req_file.is_file():
        print(f"FAIL: requirements.txt not found at {req_file}", file=sys.stderr)
        return 2

    req_lines = req_file.read_text(encoding="utf-8").splitlines()
    for lineno, line in enumerate(req_lines, start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if re.match(r"^(djangorestframework|drf[-_]|pysqlite3|sqlite)", stripped, re.IGNORECASE):
            print(f"FAIL: Prohibited dependency in requirements.txt:{lineno}: {stripped}", file=sys.stderr)
            return 1

    if str(backend_dir) not in sys.path:
        sys.path.insert(0, str(backend_dir))

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    import django  # type: ignore[import-untyped]
    from django.conf import settings  # type: ignore[import-untyped]

    django.setup()

    engine = settings.DATABASES.get("default", {}).get("ENGINE")
    if engine != "django.db.backends.postgresql":
        print(f"FAIL: Disallowed database engine: {engine}", file=sys.stderr)
        return 1

    if "rest_framework" in settings.INSTALLED_APPS:
        print("FAIL: rest_framework is prohibited in INSTALLED_APPS by ADR-001", file=sys.stderr)
        return 1

    has_django_templates = any(
        tpl.get("BACKEND") == "django.template.backends.django.DjangoTemplates"
        for tpl in getattr(settings, "TEMPLATES", [])
    )
    if not has_django_templates:
        print("FAIL: DjangoTemplates must remain enabled for /admin/ per ADR-001 §3.4", file=sys.stderr)
        return 1

    print(f"OK: ENGINE={engine}, rest_framework=absent, DjangoTemplates=enabled, requirements.txt=clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
