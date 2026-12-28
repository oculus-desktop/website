"""The packages page sorts published package lists with the hand-written data."""
import sys
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import packages  # noqa: E402

DATA = yaml.safe_load((Path(__file__).resolve().parent.parent / "src" / "data" / "packages.yaml").read_text())


class OsTest(unittest.TestCase):
    def classify(self, installed, origins=None):
        warnings = []
        result = packages.classify_os(installed, origins or {}, DATA, warnings.append)
        return result, warnings

    def test_each_kind_lands_in_its_table(self):
        result, warnings = self.classify({
            "bash": "5.3.0-1.fc45", "mutter": "51.2-1.oculus9.fc45", "mutter-common": "51.2-1.oculus9.fc45",
            "oculus-gala": "8.0-52.fc45", "myna": "0.3.3-1.oculus1.fc45", "mise": "1:2026.1-1.fc45", "gpg-pubkey": "1-2"})
        self.assertEqual(warnings, [])
        self.assertEqual(result["counts"], {"total": 6, "fedora": 1, "changed": 2, "shipped": 2, "others": 1})
        self.assertEqual(result["changed"][0]["name"], "mutter")
        self.assertEqual(result["changed"][0]["also"], "mutter-common")

    def test_unknown_packages_are_shown_and_reported(self):
        result, warnings = self.classify({"curl": "8-1.oculus1.fc45", "oculus-new": "1-1.fc45", "thing": "1-1"},
                                         {"thing": "Someone", "curl": "(none)"})
        self.assertEqual(len(warnings), 3)
        self.assertEqual(result["counts"]["fedora"], 0)
        self.assertEqual(result["changed"][0]["why"], packages.UNDESCRIBED)
        self.assertEqual(result["others"][0]["names"], "thing")

    def test_text_is_escaped(self):
        result, _ = self.classify({"<script>": '1"<-1'})
        self.assertNotIn("<", result["fedora"][0]["name"] + result["fedora"][0]["version"])


class RuntimeTest(unittest.TestCase):
    def test_devel_and_sibling_packages_follow_their_library(self):
        warnings = []
        installed = {"bash": "5", "libportal": "1", "libportal-gtk3-devel": "1", "malcontent-libs": "1",
                     "oculus-granite-devel": "7", "zypak": "1"}
        result = packages.classify_runtime({"SDK": (installed, ["libportal", "oculus-granite", "zypak"])},
                                           DATA, warnings.append)
        self.assertEqual(warnings, [])
        # malcontent-libs is Fedora's here: Oculus doesn't list it for this runtime
        self.assertEqual(result["counts"]["SDK"], {"fedora": 2, "changed": 2, "shipped": 2, "total": 6})
        self.assertEqual(result["changed"][0]["names"], "libportal, libportal-gtk3")


if __name__ == "__main__":
    unittest.main()
