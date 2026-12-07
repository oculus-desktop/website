"""The catalog is built from text app authors control, so these tests feed it hostile input."""
import base64
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import catalog  # noqa: E402

PNG = base64.b64encode(b"\x89PNG\r\n\x1a\nrest").decode()


def labels(app_id="com.example.App", component="", metadata="", kind="app", component_type="desktop-application"):
    xml = (f'<components><component type="{component_type}"><id>{app_id}</id><name>Name</name>'
           f"<summary>Summary</summary>{component}</component></components>")
    return {"org.flatpak.ref": f"{kind}/{app_id}/x86_64/stable", "org.freedesktop.appstream.appdata": xml,
            "org.flatpak.metadata": metadata, "org.flatpak.download-size": "2000000",
            "org.freedesktop.appstream.icon-128": "data:image/png;base64," + PNG}


class ParseTest(unittest.TestCase):
    def test_text_is_escaped(self):
        app = catalog.parse_app(labels(component="<developer><name>&lt;script&gt;x&lt;/script&gt; \"q\"</name></developer>"), set())
        self.assertNotIn("<script", app["developer"])
        self.assertNotIn('"', app["developer"])

    def test_description_keeps_only_plain_tags(self):
        body = ('<description><p onclick="x()">Hi <a href="javascript:x()">link</a> &lt;img src=x&gt;</p>'
                '<script>bad()</script><ul><li><em>one</em></li></ul><p xml:lang="de">Hallo</p></description>')
        out = catalog.parse_app(labels(component=body), set())["description"]
        self.assertEqual(out, "<p>Hi link &lt;img src=x&gt;</p>bad()<ul><li><em>one</em></li></ul>")

    def test_hostile_ids_are_refused(self):
        for bad in ("../../etc", "a/b", "x", 'a.b"onload=', "com..x"):
            self.assertIsNone(catalog.parse_app(labels(app_id=bad.replace('"', "&quot;")), set()), bad)

    def test_only_apps_are_listed(self):
        self.assertIsNone(catalog.parse_app(labels(kind="runtime"), set()))
        self.assertIsNone(catalog.parse_app(labels(component_type="console-application"), set()))

    def test_screenshots_must_be_https(self):
        shots = ("<screenshots><screenshot><image>file:///etc/passwd</image></screenshot>"
                 "<screenshot><image>http://example.com/a.png</image></screenshot>"
                 "<screenshot><image>https://example.com/b.png</image></screenshot></screenshots>")
        app = catalog.parse_app(labels(component=shots), set())
        self.assertEqual([u for u, _ in app["shot_urls"]], ["https://example.com/b.png"])

    def test_homepage_must_be_web(self):
        app = catalog.parse_app(labels(component='<url type="homepage">javascript:alert(1)</url>'), set())
        self.assertEqual(app["homepage"], "")

    def test_sandbox_escape_is_called_out(self):
        metadata = "[Context]\nshared=network;\nfilesystems=home;xdg-music:ro;\n\n[Session Bus Policy]\norg.freedesktop.Flatpak=talk\n"
        app = catalog.parse_app(labels(metadata=metadata), set())
        self.assertTrue(app["unsandboxed"])
        self.assertIn("Network", app["permissions"])
        self.assertIn("Your whole home folder", app["permissions"])
        self.assertIn("Music folder (read only)", app["permissions"])

    def test_included_size_and_icon(self):
        app = catalog.parse_app(labels(), {"com.example.App"})
        self.assertTrue(app["included"])
        self.assertEqual(app["size"], "2 MB")
        self.assertTrue(app["icon_data"].startswith(b"\x89PNG"))


if __name__ == "__main__":
    unittest.main()
