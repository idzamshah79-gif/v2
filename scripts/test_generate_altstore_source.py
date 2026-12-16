import tempfile
import unittest
from pathlib import Path

from generate_altstore_source import BUNDLE_ID, source


class GenerateAltStoreSourceTest(unittest.TestCase):
    def test_points_at_the_tagged_release_ipa(self):
        with tempfile.TemporaryDirectory() as directory:
            ipa = Path(directory) / "Metrolist.ipa"
            ipa.write_bytes(b"x" * 42)
            feed = source("idzamshah79-gif/v2", "14.0.0", ipa, "2026-11-14")
            app = feed["apps"][0]
            self.assertEqual("MRX Developer", feed["name"])
            self.assertEqual("MRX Developer", app["name"])
            self.assertEqual("Mohd Elfie", app["developerName"])
            self.assertIn("based on Metrolist", app["localizedDescription"])
            self.assertEqual(BUNDLE_ID, app["bundleIdentifier"])
            self.assertEqual(
                {
                    "version": "14.0.0",
                    "date": "2026-11-14",
                    "downloadURL": "https://github.com/idzamshah79-gif/v2/releases/download/v14.0.0/Metrolist.ipa",
                    "size": 42,
                    "minOSVersion": "15.0",
                },
                app["versions"][0],
            )


if __name__ == "__main__":
    unittest.main()
