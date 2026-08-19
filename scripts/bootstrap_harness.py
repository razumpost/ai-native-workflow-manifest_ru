#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

FILES = {
    "AGENTS.md": """# AGENTS.md\n\n## System\nDescribe what this system does.\n\n## Canonical commands\n- preflight: TODO\n- verify: TODO\n\n## Rules\n- WIP=1 for the active execution loop.\n- Do not declare done without verification.\n- State lives in .agent/.\n- Escalate on conflicting truth sources or irreversible action.\n""",
    ".agent/progress.md": """# Progress\n\n## Current checkpoint\n\n## Active work item\n\n## Last green verification\n\n## Blockers\n\n## Next exact action\n""",
    ".agent/session-handoff.md": """# Session Handoff\n\n## Goal\n\n## Current state\n\n## Last green checkpoint\n\n## Active item\n\n## Next action\n\n## How to verify\n""",
    "spec/SDD.md": """# SDD\n\n## Goal\n\n## In scope\n\n## Out of scope\n\n## Invariants\n\n## Acceptance criteria\n\n## Verification\n\n## Rollback\n""",
}

FEATURES = [
    {
        "id": "F001",
        "title": "Define first executable work item",
        "state": "not_started",
        "postcondition": "",
        "verification": "",
        "evidence": None,
    }
]


def write_if_missing(path: Path, content: str) -> bool:
    if path.exists():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a minimal AI-agent harness skeleton without overwriting existing files.")
    parser.add_argument("--root", required=True)
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)
    created = []

    for rel, content in FILES.items():
        p = root / rel
        if write_if_missing(p, content):
            created.append(rel)

    feature_path = root / ".agent/feature-list.json"
    if not feature_path.exists():
        feature_path.parent.mkdir(parents=True, exist_ok=True)
        feature_path.write_text(json.dumps(FEATURES, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        created.append(".agent/feature-list.json")

    print(f"root: {root}")
    if created:
        print("created:")
        for item in created:
            print(f"  + {item}")
    else:
        print("nothing created; baseline files already exist")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
