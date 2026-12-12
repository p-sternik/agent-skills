"""List local checkout metadata, or fingerprint manifests in one selected checkout."""

import argparse
import configparser
import hashlib
import json
import os
import re
import stat
from pathlib import Path

MANIFESTS = {
    "package.json": "JavaScript",
    "tsconfig.json": "TypeScript",
    "pyproject.toml": "Python",
    "requirements.txt": "Python",
    "go.mod": "Go",
    "Cargo.toml": "Rust",
    "pom.xml": "Maven",
    "build.gradle": "Gradle",
    "build.gradle.kts": "Gradle",
    "Gemfile": "Ruby",
    "composer.json": "PHP",
    "Dockerfile": "Docker",
    "pnpm-workspace.yaml": "pnpm workspace",
    ".gitlab-ci.yml": "GitLab CI",
}
SKIP = {".git", "node_modules", ".venv", "vendor", "__pycache__", "dist", "target"}


def identity(url):
    """Only emit conservative host/path identities, never raw config or credentials."""
    url = url.strip('"').split("?", 1)[0].split("#", 1)[0].rstrip("/")
    if "://" in url:
        match = re.fullmatch(
            r"(?:https?|ssh|git)://(?:[^/@]+@)?([\w.-]+(?::[0-9]+)?)/([\w./-]+)", url
        )
    else:
        match = re.fullmatch(r"(?:[\w.-]+@)?([\w.-]+):([\w./-]+)", url)
    if not match:
        return None
    host, path = match.groups()
    if path.endswith(".git"):
        path = path[:-4]
    if any(part in ("", ".", "..") for part in path.split("/")):
        return None
    return host.lower() + "/" + path


def read_small(path, limit):
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_size > limit:
        raise ValueError
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError
    return data


def scan(root, *, depth=4, limit=20, budget=200, exclude=(), selected=False):
    if min(limit, budget) < 1 or depth < 0 or root.is_symlink() or not root.is_dir():
        raise ValueError("Expected a real directory, positive limits and nonnegative depth")
    excluded = set(exclude)
    if "." in excluded:
        raise ValueError("Root is excluded")
    result = {"reads": 0, "limited": False, "gaps": [], "items": []}
    pending = [(root, 0)]
    seen = {}

    def consume():
        if result["reads"] >= budget or len(result["items"]) >= limit:
            result["limited"] = True
            return False
        result["reads"] += 1
        return True

    while pending and consume():
        directory, level = pending.pop()
        rel = str(directory.relative_to(root))
        try:
            with os.scandir(directory) as entries:
                children = {entry.name: entry for entry in entries}
            marker = children.get(".git")
            if marker and not marker.is_symlink():
                if selected and level:
                    continue  # A nested checkout needs its own selection.
                if not selected and (marker.is_dir() or marker.is_file()):
                    remote = None
                    git = directory / ".git"
                    if marker.is_dir() and not any(
                        str(p.relative_to(root)) in excluded for p in (git, git / "config")
                    ):
                        if consume():
                            try:
                                config = configparser.ConfigParser(interpolation=None, strict=False)
                                config.read_string(
                                    read_small(directory / ".git/config", 65536).decode()
                                )
                                remote = identity(config['remote "origin"']["url"])
                            except (OSError, ValueError, KeyError, configparser.Error):
                                pass
                    item = {"path": rel, "remote": remote}
                    if remote in seen:
                        item["same_remote_as"] = seen[remote]
                    elif remote:
                        seen[remote] = rel
                    result["items"].append(item)
                    continue
            for name in sorted(children, reverse=True):
                entry = children[name]
                path = directory / name
                key = str(path.relative_to(root))
                if name in SKIP or key in excluded or entry.is_symlink():
                    continue
                if entry.is_dir(follow_symlinks=False):
                    if level < depth:
                        pending.append((path, level + 1))
                elif selected and name in MANIFESTS and entry.is_file(follow_symlinks=False):
                    if not consume():
                        break
                    try:
                        digest = hashlib.sha256(read_small(path, 1024 * 1024)).hexdigest()
                        result["items"].append(
                            {"path": key, "signal": MANIFESTS[name], "sha256": digest}
                        )
                    except (OSError, ValueError):
                        result["gaps"].append(key)
        except OSError:
            result["gaps"].append(rel)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--depth", type=int, default=4)
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--budget", type=int, default=200)
    parser.add_argument("--exclude", action="append", default=[])
    parser.add_argument(
        "--selected", action="store_true", help="Inspect manifests instead of listing checkouts"
    )
    print(json.dumps(scan(**vars(parser.parse_args()))))
