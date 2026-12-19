"""Run the actual release script against a temporary local Git remote."""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest


SCRIPT = Path(__file__).resolve().parent / ".github/release.sh"


class ReleaseTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.git("init", "-q", "-b", "main")
        self.git("init", "-q", "--bare", "remote.git")
        self.git("remote", "add", "origin", str(self.root / "remote.git"))
        for name in ("resume.md", "portfolio.md"):
            (self.root / name).write_text("original")
        self.git("add", "resume.md", "portfolio.md")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.com",
                 "commit", "-qm", "Initial profile")
        self.git("push", "origin", "main")
        self.sha = self.git("rev-parse", "HEAD")

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.root, check=True, text=True,
                              capture_output=True).stdout.strip()

    def release(self, sha, number):
        env = dict(os.environ, GITHUB_SHA=sha, GITHUB_RUN_NUMBER=str(number),
                   GITHUB_OUTPUT=str(self.root / "output"), GITHUB_STEP_SUMMARY=str(self.root / "summary"))
        return subprocess.run(["bash", str(SCRIPT)], env=env, cwd=self.root,
                              text=True, capture_output=True)

    def test_commit_before_tag_and_no_empty_commit(self):
        (self.root / "resume.md").write_text("new profile")
        result = self.release(self.sha, 42)
        self.assertEqual(result.returncode, 0, result.stderr)
        tag = (self.root / "output").read_text().strip().split("=")[1]
        self.assertRegex(tag, r"^\d{8}\.42$")
        tip = self.git("rev-parse", "HEAD")
        self.assertNotEqual(tip, self.sha)
        self.assertEqual(self.git("--git-dir=remote.git", "rev-parse", tag + "^{commit}"), tip)
        self.assertEqual(self.git("--git-dir=remote.git", "show", "main:resume.md"), "new profile")
        result = self.release(tip, 59)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.git("rev-parse", "HEAD"), tip)
        self.assertEqual(self.git("tag", "-l", "*.59"), tag[:-2] + "59")
        self.assertNotEqual(self.release(tip, 59).returncode, 0)

    def test_stale_dispatch_cannot_release(self):
        result = self.release("0" * 40, 100)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("main has changed", result.stderr)
        self.assertEqual(self.git("tag"), "")
