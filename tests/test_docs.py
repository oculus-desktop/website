"""The generator's helpers for the developer documentation."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build  # noqa: E402

ORIGIN = "https://oculusdesktop.com"


class Guidelines(unittest.TestCase):
    def setUp(self):
        self.body = build.split(build.HIG.read_text())[1]
        self.plain = build.plain_markdown(self.body, ORIGIN)

    def test_every_section_and_rule_is_in_the_plain_version(self):
        for line in self.body.splitlines():
            if line.startswith(("## ", "### ", "- ", "| ")):
                self.assertIn(line.replace("](/", f"]({ORIGIN}/"), self.plain)

    def test_nothing_web_only_is_left(self):
        for leftover in ("[TOC]", "web-only", "<p", "{{", "{%", "](/"):
            self.assertNotIn(leftover, self.plain)
        self.assertTrue(self.plain.startswith("# Oculus Desktop Human Interface Guidelines\n"))


class Examples(unittest.TestCase):
    def test_every_included_file_exists(self):
        import re
        for page in (build.SRC / "pages").rglob("*.md"):
            for name in re.findall(r'example\("([^"]+)"', page.read_text()):
                self.assertTrue((ROOT / "examples" / name).is_file(), f"{page}: {name}")


if __name__ == "__main__":
    unittest.main()
