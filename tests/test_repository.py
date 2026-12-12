import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from tools.release import plan
from tools.validate import check_questions


class RepositoryTests(unittest.TestCase):
    def test_release_priority(self):
        self.assertIsNone(plan("1.2.3", ["docs: guide", "test: exercise examples"]))
        for messages, version in [
            (["fix(ui): correct labels"], "1.2.4"),
            (["perf: reuse answers"], "1.2.4"),
            (["feat: mapping", "fix: links"], "1.3.0"),
            (["feat(ui)!: change schema", "feat: add field"], "2.0.0"),
            (["refactor: migrate\n\nBREAKING CHANGE: remove field"], "2.0.0"),
        ]:
            with self.subTest(messages=messages):
                self.assertEqual(plan("1.2.3", messages)[0], version)

    def test_release_across_tags(self):
        script = Path(__file__).resolve().parents[1] / "tools/release.py"
        with TemporaryDirectory() as temp:
            root = Path(temp)

            def run(*args):
                return subprocess.check_output(args, cwd=root, text=True).strip()

            def commit(title):
                run("git", "add", ".")
                run("git", "commit", "--allow-empty", "-m", title)

            run("git", "init", "-q")
            run("git", "config", "user.name", "Release Test")
            run("git", "config", "user.email", "test@example.invalid")
            run("git", "config", "commit.gpgsign", "false")
            (root / "VERSION").write_text("0.1.0\n")
            (root / "CHANGELOG.md").write_text("# Changelog\n")
            for name in ("alpha", "beta"):
                folder = root / "skills" / name
                folder.mkdir(parents=True)
                (folder / "SKILL.md").write_text('---\nmetadata:\n  version: "0.1.0"\n---\n')
            commit("feat: first skill")
            self.assertIn("v0.1.0", run(sys.executable, script))
            self.assertFalse(run("git", "status", "--porcelain"))
            self.assertEqual(run(sys.executable, script, "--write"), "v0.1.0")
            commit("chore(release): v0.1.0")
            run("git", "tag", "v0.1.0")
            commit("docs: add examples")
            self.assertEqual(run(sys.executable, script, "--write"), "")
            commit("fix: restore missing link")
            self.assertEqual(run(sys.executable, script, "--write"), "v0.1.1")
            for skill in root.glob("skills/*/SKILL.md"):
                self.assertIn('version: "0.1.1"', skill.read_text())
            changelog = (root / "CHANGELOG.md").read_text()
            self.assertEqual(changelog.count("first skill"), 1)
            self.assertLess(changelog.index("v0.1.1"), changelog.index("v0.1.0"))

    def test_question_identifiers(self):
        field = {"id": "source", "kind": "text", "label": "Source"}
        with self.assertRaises(ValueError):
            check_questions([field, field])
        choice = {"id": "local", "label": "Local"}
        with self.assertRaises(ValueError):
            check_questions([dict(field, kind="one", options=[choice, choice])])
