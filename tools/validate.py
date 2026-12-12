"""Repository checks in addition to the Agent Skills reference validator."""

import json
import re
import subprocess
from pathlib import Path

import yaml

ROOT = Path.cwd()
SKILLS = ROOT / "skills"
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "Duplicate JSON key")
    return obj


def check_questions(questions, *, patterns=False):
    ids = set()
    for q in questions:
        key = q["id"]
        require(isinstance(key, str) and key.strip() and key not in ids, f"Bad question ID: {key}")
        ids.add(key)
        require(q["label"].strip() and q["kind"] in {"one", "many", "text"}, f"Bad question: {key}")
        if q["kind"] == "text":
            require("options" not in q, f"Text field with options: {key}")
            continue
        options = q["options"]
        require(
            isinstance(options, list) and (options or (patterns and q["kind"] == "many")),
            f"Missing choices: {key}",
        )
        values = set()
        for option in options:
            value = option["id"]
            require(
                isinstance(value, str)
                and value.strip()
                and value not in values
                and option["label"].strip(),
                f"Bad option in {key}: {value}",
            )
            values.add(value)
    return ids


def check_forms(assets):
    def read(name):
        return json.loads((assets / name).read_text(), object_pairs_hook=unique_keys)

    bank = read("questions.json")
    scope = read("scope.json")
    patterns = check_questions(bank.values(), patterns=True)
    questions = check_questions(scope["questions"])
    require(not patterns & questions, "Duplicate question ID across scope and question bank")
    require(bank["review"]["id"] == "decision", "Missing final review gate")
    require("handling" in questions and len(questions) <= 3, "Missing handling or oversized scope")
    for q in [bank["review"], *scope["questions"]]:
        if q["id"] in {"handling", "decision"}:
            expected = (
                {"confirm", "restrict", "decline"}
                if q["id"] == "handling"
                else {"approve", "revise", "cancel"}
            )
            require(
                q["kind"] == "one" and {o["id"] for o in q["options"]} == expected,
                f"Invalid gate: {q['id']}",
            )
    require(
        (assets / "review.html").read_text().count("__SCREEN_JSON__") == 1,
        "Missing template marker",
    )


def links(page):
    text = re.sub(r"^```.*?^```", "", page.read_text(), flags=re.M | re.S)
    for link in LINK.findall(text):
        if re.match(r"^[\w+.-]+:|^//", link):
            continue
        path, _, anchor = link.partition("#")
        target = (page.parent / path.replace("%20", " ")).resolve() if path else page
        require(target.is_relative_to(ROOT) and target.exists(), f"{page}: broken link {link}")
        if anchor and target.suffix == ".md":
            headings = re.findall(r"^#+ (.*)$", target.read_text(), re.M)
            slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
            require(anchor in slugs, f"{page}: missing heading {link}")
        yield target


def validate():
    version = Path("VERSION").read_text().strip()
    require(re.fullmatch(r"\d+\.\d+\.\d+", version), "Invalid VERSION")
    entries = set(SKILLS.glob("*/SKILL.md"))
    require(entries and entries == set(SKILLS.rglob("SKILL.md")), "Invalid skill layout")
    require(
        {d.parent for d in entries} == {d for d in SKILLS.iterdir() if d.is_dir()},
        "Each skill directory needs SKILL.md",
    )
    catalog = re.findall(r"\[([^]]+)\]\((skills/[^)]+/SKILL.md)\)", Path("README.md").read_text())
    require(
        sorted(catalog) == sorted((p.parent.name, str(p.relative_to(ROOT))) for p in entries),
        "README skill catalog differs from skills/",
    )
    files = subprocess.check_output(["git", "ls-files", "-co", "--exclude-standard", "-z"]).decode()
    graph = {ROOT / f: set(links(ROOT / f)) for f in files.split("\0") if f.endswith(".md")}
    for entry in sorted(entries):
        folder = entry.parent
        subprocess.run(["agentskills", "validate", str(folder)], check=True)
        meta = yaml.safe_load(entry.read_text().split("---", 2)[1])
        require(
            meta["name"] == folder.name and meta["metadata"]["version"] == version,
            f"{entry}: name or version mismatch",
        )
        require(len(entry.read_text().splitlines()) <= 500, f"{entry}: over 500 lines")
        pending, seen = [entry], set()
        while pending:
            page = pending.pop()
            if page in seen:
                continue
            seen.add(page)
            pending.extend(p for p in graph.get(page, ()) if p.is_relative_to(folder))
        for directory in ("assets", "references"):
            for path in (folder / directory).rglob("*"):
                require(not path.is_file() or path in seen, f"Unreachable resource: {path}")
        total = 0
        for page in folder.rglob("*.md"):
            text = page.read_text()
            words = len(text.split())
            total += words
            require(words <= (750 if page == entry else 1600), f"{page}: too long ({words} words)")
            require(
                not re.search(r"\b(TODO|FIXME|TBD)\b|\{\{[^{}]+\}\}", text),
                f"{page}: unfinished text",
            )
        require(total <= 8500, f"{folder}: over 8500 words")
        print(f"{folder.name}: {total} words, version {version}")
    check_forms(SKILLS / "workspace-discovery/assets")


if __name__ == "__main__":
    validate()
