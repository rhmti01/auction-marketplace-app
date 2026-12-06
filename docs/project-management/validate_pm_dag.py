"""Deterministic validator for task-register.csv, Sprint DAG, and Tested By ownership."""

import csv
import re
import sys
from pathlib import Path

VALID_OWNERS = {"Abolfazl Rahmati", "Sana Salimi"}
VALID_SPRINTS = {
    "Sprint 1": {"PB01", "PB02", "PB03", "PB04"},
    "Sprint 2": {"PB05", "PB06", "PB07", "PB08", "PB09"},
    "Sprint 3": {"PB10", "PB11", "PB12", "PB13"},
    "Sprint 4": {"PB14", "PB15", "PB16"},
}
EXPECTED_SPRINT_PTS = {"Sprint 1": 41, "Sprint 2": 31, "Sprint 3": 39, "Sprint 4": 30}
EXPECTED_SPRINT_TASK_COUNTS = {"Sprint 1": 20, "Sprint 2": 11, "Sprint 3": 12, "Sprint 4": 9}


def main() -> int:
    pm_dir = Path(__file__).resolve().parent
    csv_path = pm_dir / "task-register.csv"

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    seen_ids: set[str] = set()
    dup_ids = 0
    invalid_refs = 0
    tbd_count = 0
    ownership_violations = 0
    total_pts = 0
    sprint_pts = {k: 0 for k in VALID_SPRINTS}
    sprint_counts = {k: 0 for k in VALID_SPRINTS}
    adj: dict[str, list[str]] = {}
    csv_map: dict[str, dict[str, str]] = {}

    for r in rows:
        tid = (r.get("Task ID") or "").strip()
        if not tid or tid in seen_ids:
            dup_ids += 1
        seen_ids.add(tid)
        csv_map[tid] = r

        sprint = (r.get("Sprint") or "").strip()
        pb = (r.get("Parent PB") or "").strip()
        if sprint not in VALID_SPRINTS or pb not in VALID_SPRINTS[sprint]:
            invalid_refs += 1

        est = int(r["Estimate"])
        total_pts += est
        if sprint in sprint_pts:
            sprint_pts[sprint] += est
            sprint_counts[sprint] += 1

        assignee = (r.get("Assignee") or "").strip()
        tester = (r.get("Tested By") or "").strip()
        if "TBD" in assignee or "TBD" in tester or not assignee or not tester:
            tbd_count += 1
        if assignee not in VALID_OWNERS or tester not in VALID_OWNERS or assignee == tester:
            ownership_violations += 1

        deps = [d.strip() for d in (r.get("Dependencies") or "").split(";") if d.strip() and d.strip() != "None"]
        adj[tid] = deps

    for tid, deps in adj.items():
        for d in deps:
            if d not in seen_ids:
                invalid_refs += 1

    # Cycle detection
    state: dict[str, int] = {}
    cycles = 0

    def dfs(u: str) -> None:
        nonlocal cycles
        if state.get(u) == 1:
            cycles += 1
            return
        if state.get(u) == 2:
            return
        state[u] = 1
        for v in adj.get(u, []):
            if v in seen_ids:
                dfs(v)
        state[u] = 2

    for tid in adj:
        if state.get(tid, 0) == 0:
            dfs(tid)

    # Verify sprint markdown files contain matching Tested By and zero TBD
    for idx in range(1, 5):
        sp_path = pm_dir / "sprints" / f"sprint-0{idx}.md"
        sp_text = sp_path.read_text(encoding="utf-8")
        if "TBD" in sp_text:
            tbd_count += 1
        sprint_name = f"Sprint {idx}"
        for tid, r in csv_map.items():
            if r["Sprint"] != sprint_name:
                continue
            pat = re.compile(
                rf"^#### `{re.escape(tid)}` —.*?"
                rf"^- \*\*Responsible Person:\*\* ([^\r\n]+).*?"
                rf"^- \*\*Tested By:\*\* `([^`]+)`",
                re.MULTILINE | re.DOTALL,
            )
            m = pat.search(sp_text)
            if not m:
                ownership_violations += 1
                continue
            sp_owner = m.group(1).strip()
            sp_tester = m.group(2).strip()
            if r["Assignee"] not in sp_owner or sp_tester != r["Tested By"] or sp_tester == r["Assignee"]:
                ownership_violations += 1

    if sprint_counts != EXPECTED_SPRINT_TASK_COUNTS:
        print(f"Sprint task count mismatch: {sprint_counts} != {EXPECTED_SPRINT_TASK_COUNTS}", file=sys.stderr)
        return 1

    if sprint_pts != EXPECTED_SPRINT_PTS:
        print(f"Sprint point mismatch: {sprint_pts} != {EXPECTED_SPRINT_PTS}", file=sys.stderr)
        return 1

    summary = (
        f"{len(rows)} tasks | {total_pts} points | {dup_ids} duplicate IDs | "
        f"{invalid_refs} invalid references | {cycles} DAG cycles | {tbd_count} TBD | "
        f"{ownership_violations} ownership violations"
    )
    print(summary)

    if len(rows) != 52 or total_pts != 141 or dup_ids or invalid_refs or cycles or tbd_count or ownership_violations:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
