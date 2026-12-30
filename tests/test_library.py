"""Check the public prompt formats and navigation without network access."""

import json
import re
import unittest
from pathlib import Path

from tools import catalog

ROOT = Path(__file__).resolve().parents[1]
GUIDE = (ROOT / "git-origin-prompts.md").read_text(encoding="utf-8")
ENTRIES = json.loads((ROOT / "git-origin-prompts.json").read_text(encoding="utf-8"))
INDEX = (ROOT / "prompts/README.md").read_text(encoding="utf-8")


class LibraryTests(unittest.TestCase):
    def test_copy_blocks_match_catalog_and_are_linked(self):
        for entry in ENTRIES:
            with self.subTest(name=entry["name"]):
                path = f"{entry['id']}-{entry['name']}.md"
                self.assertIn(f"]({path})", INDEX)
                page = (ROOT / "prompts" / path).read_text(encoding="utf-8")
                block = page.split("````markdown\n")[1].split("\n````")[0]
                self.assertEqual(block, entry["prompt"])
                self.assertIn("> " + entry["example"], page)

    def test_prompts_are_complete_and_examples_are_separate(self):
        headings = re.findall(r"^### (\d{2} · [\w-]+)$", GUIDE, re.MULTILINE)
        self.assertEqual(headings, [f"{e['id']} · {e['name']}" for e in ENTRIES])
        for entry, heading in zip(ENTRIES, headings):
            with self.subTest(name=entry["name"]):
                prompt = entry["prompt"]
                selected = re.findall(r"^### (.+)$", prompt, re.MULTILINE)
                self.assertEqual(
                    selected, headings if entry["id"] == "00" else [heading]
                )
                for section in [
                    "Shared instructions",
                    "Report format",
                    "Read-only Git reference",
                ]:
                    self.assertIn(
                        " ".join(catalog.section(GUIDE, section).split()),
                        " ".join(prompt.split()),
                    )
                self.assertNotIn("SEC-217", prompt)
                self.assertNotIn("RPT-17", prompt)
                self.assertNotIn("\n> ", prompt)
                self.assertNotIn("Worked example", prompt)

    def test_generator_rejects_inconsistent_source(self):
        for broken in [
            GUIDE.replace("### 01 · trace-finding", "### 03 · trace-finding"),
            GUIDE.replace("#01--trace-finding", "#01--wrong"),
            GUIDE.replace("## Report format", "## Another heading"),
            GUIDE.replace("> SEC-118 reports", "SEC-118 reports"),
        ]:
            with self.assertRaises(ValueError):
                catalog.catalog(broken)

    def test_relative_links_and_heading_anchors(self):
        # Skip fenced examples, including the inner Git block on each prompt page.
        docs = {}
        for folder in (ROOT, ROOT / "examples", ROOT / "prompts"):
            for path in folder.glob("*.md"):
                docs[path] = re.sub(
                    r"^(`{3,}).*?^\1$",
                    "",
                    path.read_text(encoding="utf-8"),
                    flags=re.MULTILINE | re.DOTALL,
                )
        for path, doc in docs.items():
            for link in re.findall(r"\]\((?!https?://)([^)]+)\)", doc):
                with self.subTest(page=path.name, link=link):
                    file, _, anchor = link.partition("#")
                    target = (path.parent / file).resolve() if file else path
                    self.assertTrue(target.exists())
                    if anchor:
                        headings = re.findall(r"^#+ (.+)$", docs[target], re.MULTILINE)
                        slugs = [
                            re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                            for h in headings
                        ]
                        self.assertIn(anchor, slugs)
