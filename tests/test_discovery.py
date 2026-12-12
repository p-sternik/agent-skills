import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/workspace-discovery/scripts"


class Discovery(unittest.TestCase):
    def setUp(self):
        private = TemporaryDirectory()
        self.addCleanup(private.cleanup)
        self.root = Path(private.name)

    def invoke(self, script, *args, record=None, reject=False):
        result = subprocess.run(
            [sys.executable, "-I", SCRIPTS / script, *args],
            cwd=self.root,
            input=json.dumps(record),
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode == 0, not reject, result.stderr)
        return json.loads(result.stdout) if result.stdout else None

    def checkout(self, name, url):
        git = self.root / name / ".git"
        git.mkdir(parents=True)
        (git / "config").write_text(f'[remote "origin"]\nurl = {url}\n')

    def test_inventory(self):
        self.checkout("a", "https://fake:hidden@HOST/team/app.git?hidden")
        self.checkout("b", "git@host:team/app.git")
        self.checkout("excluded", "https://other/team/app")
        (self.root / "alias").symlink_to(self.root / "a", target_is_directory=True)
        (self.root / "a/package.json").write_text("hidden")
        data = self.invoke("scan.py", ".", "--exclude", "excluded")
        self.assertEqual(
            data["items"],
            [
                {"path": "a", "remote": "host/team/app"},
                {"path": "b", "remote": "host/team/app", "same_remote_as": "a"},
            ],
        )
        self.assertNotIn("hidden", json.dumps(data))
        limited = self.invoke("scan.py", ".", "--budget", "2")
        self.assertTrue(limited["limited"])
        self.assertEqual(limited["reads"], 2)

    def test_component_changes(self):
        self.checkout("app", "git@host:app.git")
        self.checkout("app/nested", "git@host:nested.git")
        (self.root / "app/nested/package.json").write_text("{}")
        (self.root / "app/ui").mkdir()
        ui = self.root / "app/ui/package.json"
        ui.write_text("{}")
        (self.root / "app/pyproject.toml").write_text("")

        def hashes():
            return {
                i["path"]: i["sha256"] for i in self.invoke("scan.py", "app", "--selected")["items"]
            }

        before = hashes()
        ui.write_text('{"name":"new"}')
        after = hashes()
        self.assertEqual(set(after), {"ui/package.json", "pyproject.toml"})
        self.assertEqual([k for k in before if before[k] != after[k]], ["ui/package.json"])

    def test_resume_and_compare(self):
        record = dict(
            version=1,
            workspace="test",
            mode="update",
            profile="standard",
            completed=["scope"],
            next="analysis",
            areas=["apps"],
            gaps=[],
            selections={"apps": ["a"]},
            budget={"reads": 20, "used": 5},
            evidence={"a": "r1", "b": "r1"},
            expires="2099-01-01",
        )
        self.invoke("progress.py", "save", record=record)
        delta = self.invoke(
            "progress.py", "compare", record=dict(record, evidence={"a": "r2", "b": "r1"})
        )
        self.assertEqual(delta["evidence"]["changed"], ["a"])
        self.assertEqual(delta["evidence"]["unchanged"], ["b"])
        for invalid in [
            dict(approved=True),
            dict(workspace="other"),
            dict(expires="2000-01-01"),
            dict(budget={"reads": 20, "used": 0}),
        ]:
            self.invoke("progress.py", "save", record=dict(record, **invalid), reject=True)
        self.assertEqual(self.invoke("progress.py", "resume"), record)

    def test_validate_knowledge(self):
        examples = SCRIPTS.parents[2] / "examples/workspace-knowledge"
        report = self.invoke("validate_knowledge.py", examples, "--budget", "50")
        self.assertGreater(report["links"], 0)
        self.assertFalse(report["incomplete"])
        apps = self.root / "applications"
        apps.mkdir()
        (apps / "index.md").write_text(
            "| `a` | [A](a.md#missing) |\n| `a` | [Wrong](b.md) |\n```\n[Ignored](sample.md)\n```\n"
        )
        (apps / "a.md").write_text("# A\n[Outside](../../outside.md)")
        report = self.invoke("validate_knowledge.py", ".", "--budget", "10", reject=True)
        self.assertEqual(report["links"], 3)
        self.assertEqual(len(report["findings"]), 5)
        self.assertFalse(report["incomplete"])
        partial = self.invoke("validate_knowledge.py", ".", "--budget", "1", reject=True)
        self.assertTrue(partial["incomplete"])
        self.assertEqual(partial["reads"], 1)

    def test_invalid_progress_screen(self):
        screen = dict(
            checkpoint="analysis",
            revision="r1",
            title="Analysis",
            hint="Batch 1",
            statusOnly=True,
            metrics={"processed": 1, "total": 2},
        )
        source = self.root / "screen.json"
        source.write_text(json.dumps(screen))
        self.invoke("render_review.py")
        target = self.root / "workspace-review.html"
        original = target.read_bytes()
        screen["metrics"]["blocked"] = 2
        source.write_text(json.dumps(screen))
        self.invoke("render_review.py", reject=True)
        self.assertEqual(target.read_bytes(), original)

    def test_localization_and_question_boundaries(self):
        source = self.root / "screen.json"

        def render(data, reject=False):
            source.write_text(json.dumps(data))
            self.invoke("render_review.py", reject=reject)

        question = dict(id="handoff", kind="text", label="Wer übernimmt?", allowUnknown=True)
        screen = dict(
            lang="de",
            checkpoint="handoff",
            revision="r1",
            title="Übergabe",
            hint="Nur bestätigte Angaben",
            questions=[question],
            ui=dict(queue="Vormerken", send="Absenden", changed="Geändert", copy="Kopieren"),
        )
        render(screen, reject=True)
        screen["ui"]["unknown"] = "Weiß ich nicht"
        render(screen)
        render(
            dict(screen, questions=[dict(question, label="When does another team take over?")]),
            reject=True,
        )
        render(dict(screen, questions=[dict(question, id=str(n)) for n in range(4)]), reject=True)
        render(
            dict(
                screen,
                questions=[
                    dict(question, id="access", kind="one", options=[dict(id="yes", label="Ja")])
                ],
            ),
            reject=True,
        )

    def test_preferences_are_optional_and_separate(self):
        preferences = dict(
            version=1,
            workspace="test",
            expires="2099-01-01",
            settings=dict(detail="guided", language="de-DE"),
        )
        self.invoke("progress.py", "save-preferences", record=preferences)
        for invalid in [
            dict(settings={"approval": True}),
            dict(expires="2000-01-01"),
            dict(workspace="other"),
        ]:
            self.invoke(
                "progress.py", "save-preferences", record=dict(preferences, **invalid), reject=True
            )
        self.assertEqual(self.invoke("progress.py", "load-preferences"), preferences)
        self.assertFalse((self.root / "discovery-progress.json").exists())
        self.invoke("progress.py", "forget-preferences")
        self.invoke("progress.py", "load-preferences", reject=True)


if __name__ == "__main__":
    unittest.main()
