#!/usr/bin/env python3
"""Emit a deliberately sanitized summary of private UASDS acceptance evidence."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: summarize_acceptance.py RESULTS_JSON STEP_SUMMARY", file=sys.stderr)
        return 2
    source = Path(sys.argv[1])
    summary = Path(sys.argv[2])
    if not source.is_file():
        print("Acceptance result file is missing.", file=sys.stderr)
        return 2
    data = json.loads(source.read_text(encoding="utf-8"))
    sha = str(data.get("candidate_commit_sha", ""))
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        print("Invalid candidate SHA in acceptance report.", file=sys.stderr)
        return 2
    stages = data.get("stages", [])
    selected = [x for x in stages if x.get("stage") in list("ABCDEFGH")]
    if len(selected) != 8:
        print("Expected eight A-H stage records.", file=sys.stderr)
        return 2
    total_tests = sum(
        int(cmd.get("tests_discovered") or 0)
        for stage in selected
        for cmd in stage.get("commands", [])
    )
    lines = [
        "# WorkLab UASDS A-H Acceptance",
        "",
        f"Candidate SHA: {sha}",
        f"Overall status: {data.get('overall_status', 'UNKNOWN')}",
        f"Aggregate discovered tests: {total_tests}",
        "",
        "| Stage | Status |",
        "|---|---|",
    ]
    lines.extend(f"| {stage['stage']} | {stage.get('status', 'UNKNOWN')} |" for stage in selected)
    lines += [
        "",
        "Detailed command output, source paths, security findings and private artifacts are intentionally not published.",
        "",
    ]
    summary.write_text("\n".join(lines), encoding="utf-8")
    print(f"Candidate {sha}: {data.get('overall_status', 'UNKNOWN')}; aggregate tests={total_tests}.")
    return 0 if data.get("overall_status") == "PASS_A_H_PENDING_I_J" and all(x.get("status") == "PASS" for x in selected) else 1

if __name__ == "__main__":
    raise SystemExit(main())
