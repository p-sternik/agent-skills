"""Plan a shared version from Git history. Only --write modifies release files."""

import argparse
import re
import subprocess
from datetime import date
from pathlib import Path

HEADER = re.compile(r"^([a-z]+)(?:\([^)]+\))?(!)?: (.+)$")


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def plan(previous, commits):
    groups = {"Breaking changes": [], "Features": [], "Fixes": []}
    for message in commits:
        title, _, body = message.partition("\n")
        match = HEADER.match(title)
        if not match:
            continue
        kind, breaking, _ = match.groups()
        if breaking or re.search(r"^BREAKING[ -]CHANGE: ", body, re.M):
            section = "Breaking changes"
        elif kind == "feat":
            section = "Features"
        elif kind in ("fix", "perf"):
            section = "Fixes"
        else:
            continue
        groups[section].append(title)

    level = next((i for i, items in enumerate(groups.values()) if items), None)
    if level is None:
        return None
    version = "0.1.0"
    if previous:
        parts = list(map(int, previous.split(".")))
        parts[level] += 1
        version = ".".join(map(str, parts[: level + 1] + [0] * (2 - level)))
    sections = []
    for title, items in groups.items():
        if items:
            lines = [f"- `{item.replace('`', '')}`" for item in items]
            sections.append(f"### {title}\n\n" + "\n".join(lines))
    return version, "\n\n".join(sections)


def prepare(write=False):
    tags = git("tag", "--merged", "HEAD", "--sort=-version:refname").splitlines()
    tag = next((t for t in tags if re.fullmatch(r"v\d+\.\d+\.\d+", t)), None)
    previous = tag[1:] if tag else None
    history = git("log", "--no-merges", "--format=%B%x00", f"{tag}..HEAD" if tag else "HEAD")
    result = plan(previous, (msg.strip() for msg in history.split("\0")))
    if not result:
        return None
    version, notes = result
    if write:
        if git("status", "--porcelain", "--untracked-files=no"):
            raise ValueError("Release requires a clean checkout")
        current = Path("VERSION").read_text().strip()
        if current != (previous or "0.1.0"):
            raise ValueError("VERSION does not match the latest release")
        changes = {}
        for path in Path("skills").glob("*/SKILL.md"):
            _, header, content = path.read_text().split("---", 2)
            line = f'  version: "{current}"'
            if header.splitlines().count(line) != 1:
                raise ValueError(f"{path}: missing shared version")
            changes[path] = (
                "---" + header.replace(line, f'  version: "{version}"') + "---" + content
            )
        changelog = Path("CHANGELOG.md")
        intro, _, releases = changelog.read_text().partition("\n## ")
        entry = f"## v{version} - {date.today()}\n\n{notes}\n"
        changes[changelog] = (
            intro.rstrip() + "\n\n" + entry + ("\n## " + releases if releases else "")
        )
        changes[Path("VERSION")] = version + "\n"
        for path, text in changes.items():
            path.write_text(text)
    return version, notes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = prepare(args.write)
    if result:
        version, notes = result
        print(f"v{version}" if args.write else f"v{version}\n\n{notes}")
    elif not args.write:
        print("No releasable commits.")
