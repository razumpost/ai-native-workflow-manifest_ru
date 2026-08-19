#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path


def exists_any(root: Path, names: list[str]) -> bool:
    return any((root / name).exists() for name in names)


def main() -> int:
    parser = argparse.ArgumentParser(description="Structural self-audit for an AI-agent harness.")
    parser.add_argument("--root", required=True)
    args = parser.parse_args()
    root = Path(args.root).expanduser().resolve()

    checks: list[tuple[str, bool, str]] = []
    checks.append(("root instruction contract", exists_any(root, ["AGENTS.md", "CLAUDE.md", "GEMINI.md", ".cursorrules"]), "AGENTS.md / CLAUDE.md / equivalent"))
    checks.append(("specification", exists_any(root, ["spec/SDD.md", "SDD.md", "docs/SDD.md"]), "SDD or agent specification"))
    checks.append(("progress state", exists_any(root, [".agent/progress.md", "PROGRESS.md", "progress.md"]), "current work state outside chat"))
    checks.append(("handoff", exists_any(root, [".agent/session-handoff.md", "HANDOFF.md", "handoff.md"]), "session handoff"))
    checks.append(("feature/task state", exists_any(root, [".agent/feature-list.json", "feature-list.json", "features.json"]), "machine-readable task state"))
    checks.append(("verification entrypoint", exists_any(root, ["Makefile", "justfile", "scripts/verify.sh", "scripts/verify.py"]), "one canonical verification entrypoint"))
    checks.append(("version control", (root / ".git").exists() or (root / ".gitignore").exists(), "repository/versioned state"))

    json_files = [root / ".agent/feature-list.json", root / "feature-list.json", root / "features.json"]
    valid_state = True
    seen = False
    for p in json_files:
        if p.exists():
            seen = True
            try:
                json.loads(p.read_text(encoding="utf-8"))
            except Exception:
                valid_state = False
    if seen:
        checks.append(("task state parses", valid_state, "feature/task JSON is valid"))

    passed = sum(1 for _, ok, _ in checks if ok)
    total = len(checks)

    print(f"Harness structural audit: {root}")
    print("-" * 72)
    for name, ok, hint in checks:
        print(f"{'PASS' if ok else 'MISS':4}  {name:24}  {hint}")
    print("-" * 72)
    print(f"score: {passed}/{total}")

    if passed == total:
        print("Structural baseline present. This does NOT prove semantic quality, policy correctness, or production readiness.")
        return 0

    print("Missing items are implementation tasks, not proof that the model is weak.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
