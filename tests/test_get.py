"""The /get/ pages the install badges link to."""
import sys
import tempfile
import unittest
from pathlib import Path

import jinja2

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build  # noqa: E402

# As catalog.py hands it over: text already escaped
APP = {"id": "com.example.App", "component_id": "com.example.App", "name": "Fish &amp; Chips",
       "summary": "Plain &lt;b&gt;words", "icon": "data:image/png;base64,AAAA"}


class GetPages(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.out = Path(temp.name)
        env = jinja2.Environment(loader=jinja2.FileSystemLoader(build.SRC / "templates"), autoescape=False,
                                 undefined=jinja2.StrictUndefined)
        self.urls = build.get_pages(env, build.load_data(), [APP], self.out)
        self.page = (self.out / "get" / APP["id"] / "index.html").read_text()

    def test_every_app_has_one(self):
        self.assertEqual(self.urls, ["/get/com.example.App/"])

    def test_it_opens_the_app_in_software_and_says_what_it_needs(self):
        self.assertIn('href="appstream://com.example.App"', self.page)
        self.assertIn("Requires Oculus Desktop", self.page)
        self.assertIn('href="/apps/catalog/com.example.App/"', self.page)
        self.assertIn("/assets/get.js", self.page)

    def test_text_is_not_escaped_twice_or_left_raw(self):
        self.assertIn("Fish &amp; Chips", self.page)
        self.assertNotIn("&amp;amp;", self.page)
        self.assertNotIn("<b>words", self.page)


class Badges(unittest.TestCase):
    def test_both_carry_their_words_as_shapes_and_the_purple_border(self):
        for style, background in (("dark", "#0F172A"), ("light", "#FFFFFF")):
            svg = (ROOT / "assets" / "badges" / f"install-on-oculus-{style}.svg").read_text()
            self.assertIn('width="250" height="68"', svg)
            self.assertIn(f'fill="{background}" stroke="#6D5BF0"', svg)
            self.assertIn('aria-label="Install now on Oculus Desktop"', svg)
            self.assertNotIn("<text", svg)


if __name__ == "__main__":
    unittest.main()
