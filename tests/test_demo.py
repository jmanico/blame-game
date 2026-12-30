"""Check the practice repository against its published answer key."""

import re
import tempfile
import unittest
from pathlib import Path

from examples.create_demo import create_demo, git


class HistoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = tempfile.TemporaryDirectory()
        cls.addClassCleanup(directory.cleanup)
        cls.repo = Path(directory.name) / "reports"
        create_demo(cls.repo)

    def test_answer_key(self):
        doc = Path(__file__).resolve().parents[1] / "examples/README.md"
        rows = re.findall(
            r"\| `([a-f0-9]{12})` \| (UTC|LOCAL) \|", doc.read_text(encoding="utf-8")
        )
        commits = git(self.repo, "rev-list", "--all").splitlines()
        self.assertEqual(len(commits), 9)
        self.assertCountEqual([row[0] for row in rows], [oid[:12] for oid in commits])
        for commit, label in rows:
            with self.subTest(commit=commit):
                path = git(
                    self.repo,
                    "ls-tree",
                    "-r",
                    "--name-only",
                    commit,
                    "--",
                    "layouts",
                    "templates",
                )
                line = git(
                    self.repo, "cat-file", "blob", f"{commit}:{path}"
                ).splitlines()[5]
                self.assertEqual(line.split(), ["Footer:", label])

    def test_merge_and_recurrence(self):
        refs = [
            "report-v1",
            "feature",
            "report-v2~2^1",
            "report-v2~2",
            "report-v2^",
            "report-v2",
            "report-v2.1",
            "report-v3",
            "report-v3.1",
        ]
        hashes = git(self.repo, "rev-parse", *refs).splitlines()
        self.assertEqual(git(self.repo, "rev-parse", "report-v2~2^2"), hashes[1])
        self.assertEqual(
            git(
                self.repo, "rev-list", "--first-parent", "--reverse", "main"
            ).splitlines(),
            hashes[:1] + hashes[2:],
        )
        self.assertEqual(git(self.repo, "status", "--porcelain"), "")
        self.assertEqual(git(self.repo, "remote"), "")

    def test_blame_and_parent_comparison(self):
        def blame(*options):
            return git(
                self.repo,
                "blame",
                "--no-textconv",
                "--ignore-revs-file",
                "",
                *options,
                "-L",
                "6,6",
                "report-v2",
                "--",
                "templates/monthly.txt",
            )

        self.assertIn("Avery Beech", blame())
        self.assertIn("Morgan Pine", blame("-w", "-M", "-C"))
        self.assertEqual(git(self.repo, "diff", "-w", "report-v2^", "report-v2"), "")
        self.assertIn(
            "Footer:   LOCAL", git(self.repo, "diff", "report-v2^", "report-v2")
        )
