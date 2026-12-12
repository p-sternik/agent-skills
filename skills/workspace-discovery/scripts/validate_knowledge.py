"""Read-only structural checks for an approved workspace Markdown tree."""

import argparse
import json
import posixpath
import re
import sys
from pathlib import Path

LINK = re.compile(r"\[[^\]]*\]\(<?([^>\s)]*)>?(?:\s+\"[^\"]*\")?\)")
ROW = re.compile(r"^\|\s*`([^`]+)`\s*\|")


def markdown_lines(text):
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        if fence:
            if line.strip().startswith(fence):
                fence = None
        elif line.lstrip().startswith(("```", "~~~")):
            fence = line.lstrip()[:3]
        else:
            yield number, line


def validate(root, budget):
    report = {"reads": 0, "pages": 0, "links": 0, "findings": [], "incomplete": False}
    pages, anchors, ids = {}, {}, set()

    def issue(path, line, reason):
        report["findings"].append({"file": path, "line": line, "reason": reason})

    def consume():
        if report["reads"] >= budget:
            report["incomplete"] = True
            return False
        report["reads"] += 1
        return True

    if root.is_symlink() or not root.is_dir():
        issue(".", 0, "Expected an approved directory, not a symlink")
        report["incomplete"] = True
        return report
    pending = [root]
    while pending:
        path = pending.pop()
        name = path.relative_to(root).as_posix()
        try:
            if path.is_symlink():
                issue(name, 0, "Skipped symlink")
                report["incomplete"] = True
            elif path.is_dir():
                if not consume():
                    return report
                pending.extend(
                    sorted((p for p in path.iterdir() if not p.name.startswith(".")), reverse=True)
                )
            elif path.suffix.lower() == ".md":
                if not consume():
                    return report
                if not path.is_file() or path.stat().st_size > 2**20:
                    issue(name, 0, "Not a regular Markdown file under the size limit")
                    report["incomplete"] = True
                    continue
                pages[name] = list(markdown_lines(path.read_text(encoding="utf-8")))
                report["pages"] += 1
                anchors[name] = set()
                for _, line in pages[name]:
                    heading = re.match(r"^#{1,6}\s+(.+)", line)
                    if heading:
                        slug = re.sub(r"[^\w -]", "", heading[1].lower().strip()).replace(" ", "-")
                        anchors[name].add(slug)
        except (OSError, UnicodeError):
            issue(name, 0, "Unreadable path")
            report["incomplete"] = True

    if not pages:
        issue(".", 0, "No Markdown pages")
    if any(name.startswith("workflows/") for name in pages):
        entry = "\n".join(line for _, line in pages.get("AGENTS.md", []))
        for outcome in ("Completed", "Blocked", "Failed", "Handed off"):
            if outcome not in entry:
                issue("AGENTS.md", 0, f"Missing shared outcome: {outcome}")

    for name, lines in pages.items():
        if not any(line.strip() for _, line in lines):
            issue(name, 0, "Empty document")
        for number, line in lines:
            targets = []
            for dest in LINK.findall(re.sub(r"`[^`]*`", "", line)):
                if re.match(r"^[a-zA-Z][\w+.-]*:|^//", dest):
                    continue
                raw, _, fragment = dest.partition("#")
                raw = raw.partition("?")[0].replace("%20", " ")
                if raw and not raw.lower().endswith(".md"):
                    continue
                target = (
                    posixpath.normpath(posixpath.join(posixpath.dirname(name), raw))
                    if raw
                    else name
                )
                targets.append(target)
                report["links"] += 1
                if target not in pages:
                    issue(name, number, "Missing or out-of-scope Markdown target")
                elif fragment and fragment not in anchors[target]:
                    issue(name, number, "Unknown heading anchor")
            row = ROW.match(line) if name == "applications/index.md" else None
            if row:
                app = row[1]
                if app in ids:
                    issue(name, number, "Duplicate application ID")
                ids.add(app)
                if f"applications/{app}.md" not in targets:
                    issue(name, number, "Application ID and detail link disagree")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--budget", type=int, required=True)
    result = validate(**vars(parser.parse_args()))
    print(json.dumps(result))
    sys.exit(2 if result["incomplete"] else int(bool(result["findings"])))
