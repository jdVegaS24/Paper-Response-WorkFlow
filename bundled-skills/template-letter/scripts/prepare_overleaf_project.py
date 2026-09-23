#!/usr/bin/env python3
"""Locate or clone an Overleaf project from its project ID."""

from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path


PROJECT_RE = re.compile(r"^[A-Za-z0-9]+$")


def run_git(args: list[str], cwd: Path | None = None, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=cwd,
        check=check,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def normalize_project_id(value: str) -> str:
    value = value.strip().rstrip("/")
    if "/" in value:
        value = value.rsplit("/", 1)[-1]
    if not PROJECT_RE.fullmatch(value):
        raise SystemExit("Invalid Overleaf project ID.")
    return value


def find_clone(root: Path, project_id: str) -> Path | None:
    candidates = [root]
    candidates.extend(path for path in root.iterdir() if path.is_dir())
    for candidate in candidates:
        config = candidate / ".git" / "config"
        if not config.is_file():
            continue
        try:
            if project_id in config.read_text(encoding="utf-8", errors="ignore"):
                return candidate
        except OSError:
            continue
    return None


def is_clean(repo: Path) -> bool:
    result = run_git(["status", "--porcelain"], cwd=repo)
    return not result.stdout.strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("project", help="Overleaf project ID or URL")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--target")
    args = parser.parse_args()

    project_id = normalize_project_id(args.project)
    root = args.root.resolve()
    root.mkdir(parents=True, exist_ok=True)

    repo = find_clone(root, project_id)
    if repo is None:
        target = root / (args.target or f"overleaf_{project_id}")
        if target.exists():
            raise SystemExit(f"Target exists but is not the requested clone: {target}")
        remote = f"https://git@git.overleaf.com/{project_id}"
        subprocess.run(["git", "clone", remote, str(target)], check=True)
        repo = target
    elif is_clean(repo):
        run_git(["pull", "--rebase"], cwd=repo)
    else:
        print("Existing clone has uncommitted changes; pull was skipped.")

    print(repo.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
