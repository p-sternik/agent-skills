"""Render a review checkpoint in the approved private scratch directory."""

import json
from pathlib import Path
from tempfile import NamedTemporaryFile

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def require_text(value, key):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing text: {key}")


def require_ids(items):
    ids = [item["id"] for item in items]
    if (
        not ids
        or not all(isinstance(i, str) and i.strip() for i in ids)
        or len(set(ids)) != len(ids)
    ):
        raise ValueError("Expected distinct nonempty IDs")


def apply_plan(screen):
    """Recalculate the step counter from the current scope, including on Back."""
    plan = screen["plan"]
    require_ids(plan)
    areas = set(screen["areas"])
    stages = [
        step
        for step in plan
        if step.get("needed", True)
        and (not step.get("forAreas") or areas.intersection(step["forAreas"]))
    ]
    ids = [step["id"] for step in stages]
    if screen["current"] not in ids:
        raise ValueError("Current stage is outside the active plan")
    return dict(
        screen, stages=[step["label"] for step in stages], completed=ids.index(screen["current"])
    )


def check_language(screen):
    language = screen.get("lang", "en")
    require_text(language, "lang")
    if language.lower().split("-")[0] == "en":
        return
    needed = set(screen.get("actions", []))
    if not screen.get("statusOnly"):
        needed.update(("queue", "send", "changed", "copy"))
    if screen.get("stages"):
        needed.add("stage")
    for field in ("processed", "blocked", "used", "estimate"):
        if field in screen.get("metrics", {}):
            needed.add("reads" if field == "used" else field)
    if screen.get("readiness"):
        needed.add("readiness")
    if screen.get("preview"):
        needed.add("preview")
    for question in screen.get("questions", []):
        if question.get("filter"):
            needed.update(("search", "selected"))
        if question.get("allowUnknown"):
            needed.add("unknown")
        if any(option.get("reason") for option in question.get("options", [])):
            needed.add("recommended")
            if question["kind"] == "many":
                needed.add("select")
    for key in sorted(needed):
        require_text(screen.get("ui", {}).get(key), "ui." + key)

    # Catch unchanged built-in prompts, not product names, IDs or draft text.
    bank = json.loads((ASSETS / "questions.json").read_text(encoding="utf-8"))
    scope = json.loads((ASSETS / "scope.json").read_text(encoding="utf-8"))
    for key in ("title", "hint"):
        if screen[key] == scope[key]:
            raise ValueError(f"Translate scope {key}")
    originals = {q["id"]: q for q in [*bank.values(), *scope["questions"]]}
    for question in screen.get("questions", []):
        original = originals.get(question["id"])
        if original and question["label"] == original["label"]:
            raise ValueError(f"Translate the prompt for {question['id']}")
        if original:
            options = {o["id"]: o for o in original.get("options", [])}
            for option in question.get("options", []):
                source = options.get(option["id"], {})
                for key in ("label", "evidence"):
                    # Single words can be identical across languages.
                    text = source.get(key, "")
                    if " " in text and option.get(key) == text:
                        raise ValueError(
                            f"Check translation of {question['id']}.{option['id']}.{key}"
                        )


def render(screen):
    for key in ("checkpoint", "revision", "title", "hint"):
        require_text(screen[key], key)
    if "plan" in screen:
        screen = apply_plan(screen)
    if screen.get("statusOnly"):
        if screen.get("questions") or screen.get("actions"):
            raise ValueError("Progress screens cannot accept decisions")
    else:
        require_ids(screen["questions"])
        if len(screen["questions"]) > 3:
            raise ValueError("Split the screen into at most three related questions")
    metrics = screen.get("metrics", {})
    for key in ("processed", "total", "blocked", "used", "budget"):
        if key in metrics and (type(metrics[key]) is not int or metrics[key] < 0):
            raise ValueError(f"Invalid counter: {key}")
    for key, maximum in (("blocked", "processed"), ("processed", "total"), ("used", "budget")):
        if maximum in metrics and metrics.get(key, 0) > metrics[maximum]:
            raise ValueError(f"{key} exceeds {maximum}")
    if "stages" in screen:
        if not screen["stages"] or not 0 <= screen["completed"] < len(screen["stages"]):
            raise ValueError("Expected an active stage")
        for label in screen["stages"]:
            require_text(label, "stage")
    if not set(screen.get("actions", [])) <= {"back", "skip", "pause"}:
        raise ValueError("Unknown navigation action")
    for question in screen.get("questions", []):
        require_text(question["label"], "question label")
        gate = question["id"] in {"handling", "access", "decision"}
        if gate and (
            question.get("allowUnknown")
            or question["kind"] != "one"
            or "skip" in screen.get("actions", [])
        ):
            raise ValueError("Approval requires an explicit single choice")
        if question["kind"] in ("one", "many"):
            require_ids(question["options"])
            for option in question["options"]:
                require_text(option["label"], "option label")
                if gate and option.get("reason"):
                    raise ValueError("Do not recommend an approval decision")
        elif question["kind"] != "text":
            raise ValueError("Unknown question kind")
    for item in screen.get("readiness", []):
        for key in ("task", "status", "basis"):
            require_text(item[key], key)
    for item in screen.get("preview", []):
        for key in ("file", "body"):
            require_text(item[key], key)
    check_language(screen)

    template = ASSETS / "review.html"
    payload = json.dumps(screen, ensure_ascii=True, allow_nan=False).replace("<", r"\u003c")
    return template.read_text(encoding="utf-8").replace("__SCREEN_JSON__", payload, 1)


if __name__ == "__main__":
    html = render(json.loads(Path("screen.json").read_text(encoding="utf-8")))
    with NamedTemporaryFile("w", dir=".", encoding="utf-8", delete=False) as output:
        output.write(html)
    Path(output.name).replace("workspace-review.html")
