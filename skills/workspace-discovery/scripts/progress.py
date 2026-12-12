"""Save or compare minimal discovery records in an approved private directory."""

import json
import os
import re
import stat
import sys
from datetime import date
from pathlib import Path
from tempfile import NamedTemporaryFile

TARGET = Path("discovery-progress.json")
PREFERENCES = Path("discovery-preferences.json")
STAGES = ("profile", "scope", "discovery", "selection", "analysis", "gaps", "review")


def check_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}", value):
        raise ValueError("Expected an opaque identifier")


def validate(record):
    fields = {
        "version",
        "workspace",
        "mode",
        "completed",
        "next",
        "profile",
        "areas",
        "selections",
        "budget",
        "evidence",
        "gaps",
        "expires",
    }
    if set(record) != fields or record["version"] != 1:
        raise ValueError("Unsupported progress format")
    check_id(record["workspace"])
    if record["mode"] not in ("build", "update") or record["profile"] not in (
        "quick",
        "standard",
        "advanced",
        "custom",
    ):
        raise ValueError("Invalid mode or profile")
    if date.fromisoformat(record["expires"]) <= date.today():
        raise ValueError("Progress expired")
    completed = record["completed"]
    prior = STAGES[: STAGES.index(record["next"])]
    if completed != [stage for stage in prior if stage in completed]:
        raise ValueError("Invalid checkpoint order")
    budget = record["budget"]
    if (
        not isinstance(budget, dict)
        or not {"reads", "used"} <= budget.keys()
        or budget.keys() - {"reads", "used", "depth", "projects", "issues"}
    ):
        raise ValueError("Invalid budget")
    if (
        any(type(n) is not int or n < 0 for n in budget.values())
        or budget["used"] > budget["reads"]
    ):
        raise ValueError("Invalid counters")
    if not isinstance(record["selections"], dict) or not isinstance(record["evidence"], dict):
        raise ValueError("Expected keyed selections and evidence")
    for key in record["selections"]:
        check_id(key)
    for ids in [record["areas"], record["gaps"], *record["selections"].values()]:
        if not isinstance(ids, list):
            raise ValueError("Expected a list")
        for value in ids:
            check_id(value)
    for key, revision in record["evidence"].items():
        check_id(key)
        check_id(revision)
    return record


def preferences(record):
    if set(record) != {"version", "workspace", "expires", "settings"} or record["version"] != 1:
        raise ValueError("Invalid preferences")
    check_id(record["workspace"])
    if date.fromisoformat(record["expires"]) <= date.today():
        raise ValueError("Preferences expired")
    settings = record["settings"]
    if (
        not isinstance(settings, dict)
        or not settings
        or settings.keys() - {"language", "detail", "profile"}
    ):
        raise ValueError("Invalid preference fields")
    if "language" in settings and not re.fullmatch(
        r"[a-zA-Z]{2,3}(?:-[a-zA-Z0-9]{2,8})*", settings["language"]
    ):
        raise ValueError("Invalid language")
    if "detail" in settings and settings["detail"] not in ("guided", "concise", "technical"):
        raise ValueError("Invalid detail level")
    if "profile" in settings and settings["profile"] not in (
        "quick",
        "standard",
        "advanced",
        "custom",
    ):
        raise ValueError("Invalid profile")
    return record


def load(path=TARGET, check=validate):
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_mode & 0o077:
        raise ValueError("Expected a private regular file")
    return check(json.loads(path.read_text(encoding="utf-8")))


def compare(old, new):
    if (old["workspace"], old["mode"]) != (new["workspace"], new["mode"]):
        raise ValueError("Workspace or mode mismatch")
    if new["budget"]["used"] < old["budget"]["used"]:
        raise ValueError("Read counter decreased")
    result = {}
    for section in ("selections", "evidence"):
        before, after = old[section], new[section]
        shared = before.keys() & after.keys()
        result[section] = {
            "added": sorted(after.keys() - before.keys()),
            "missing": sorted(before.keys() - after.keys()),
            "changed": sorted(k for k in shared if before[k] != after[k]),
            "unchanged": sorted(k for k in shared if before[k] == after[k]),
        }
    return result


def store(path, record):
    with NamedTemporaryFile("w", dir=".", encoding="utf-8", delete=False) as output:
        json.dump(record, output)
    Path(output.name).replace(path)


def main(command):
    if command == "load-preferences":
        print(json.dumps(load(PREFERENCES, preferences)))
        return
    if command == "save-preferences":
        record = preferences(json.load(sys.stdin))
        if (
            os.path.lexists(PREFERENCES)
            and load(PREFERENCES, preferences)["workspace"] != record["workspace"]
        ):
            raise ValueError("Workspace mismatch")
        store(PREFERENCES, record)
        return
    if command == "forget-preferences":
        PREFERENCES.unlink()
        return
    if command == "resume":
        print(json.dumps(load()))
        return
    if command not in ("save", "compare"):
        raise ValueError("Use save, resume or compare")
    record = validate(json.load(sys.stdin))
    if command == "compare":
        print(json.dumps(compare(load(), record)))
        return
    if os.path.lexists(TARGET):
        compare(load(), record)
    store(TARGET, record)


if __name__ == "__main__":
    try:
        main(*sys.argv[1:])
    except (OSError, ValueError, TypeError, KeyError):
        sys.exit("Cannot process progress. Check location, privacy, expiry, fields and counters.")
