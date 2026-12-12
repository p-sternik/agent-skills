"""Render a review checkpoint in the approved private scratch directory."""

import json
from pathlib import Path
from tempfile import NamedTemporaryFile


def require_ids(items):
    ids = [item["id"] for item in items]
    if not ids or not all(isinstance(i, str) and i.strip() for i in ids) or len(set(ids)) != len(ids):
        raise ValueError("Expected distinct nonempty IDs")


def render(screen):
    for key in ("checkpoint", "revision", "title", "hint"):
        if not isinstance(screen[key], str) or not screen[key].strip():
            raise ValueError(f"Missing {key}")
    if screen.get("statusOnly"):
        if screen.get("questions") or screen.get("actions"):
            raise ValueError("Progress screens cannot accept decisions")
    else:
        require_ids(screen["questions"])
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
    if not set(screen.get("actions", [])) <= {"back", "skip", "pause"}:
        raise ValueError("Unknown navigation action")
    for question in screen.get("questions", []):
        if question["kind"] in ("one", "many"):
            require_ids(question["options"])
        elif question["kind"] != "text":
            raise ValueError("Unknown question kind")

    template = Path(__file__).resolve().parents[1] / "assets" / "review.html"
    payload = json.dumps(screen, ensure_ascii=True, allow_nan=False).replace("<", r"\u003c")
    return template.read_text(encoding="utf-8").replace("__SCREEN_JSON__", payload, 1)


if __name__ == "__main__":
    html = render(json.loads(Path("screen.json").read_text(encoding="utf-8")))
    with NamedTemporaryFile("w", dir=".", encoding="utf-8", delete=False) as output:
        output.write(html)
    Path(output.name).replace("workspace-review.html")
