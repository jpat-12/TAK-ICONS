import io
import re
import sys
import unittest
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_iconsets as b


class IconsetTest(unittest.TestCase):
    def test_xml_and_files_match(self):
        for folder, name, uid, version in b.ICONSETS:
            with self.subTest(name):
                z = zipfile.ZipFile(io.BytesIO(b.build(b.ROOT / folder, name, uid, version)))
                self.assertIsNone(z.testzip())
                # orig_filename: ZipFile rewrites "\" in .filename on Windows
                names = [i.orig_filename for i in z.infolist()]
                self.assertFalse([n for n in names if "\\" in n])
                root = ET.fromstring(z.read("iconset.xml"))
                self.assertRegex(root.get("uid"), re.compile("^[0-9a-f]{64}$"))
                self.assertEqual(root.get("defaultGroup"), name)
                listed = {f"{name}/{i.get('name')}" for i in root.iter("icon")}
                self.assertEqual(listed, set(names) - {"iconset.xml"})

    def test_incident_uid_is_unchanged(self):
        """Markers already on maps point at this uid."""
        self.assertEqual(b.ICONSETS[0][2],
                         "412c43f948b1664a3a0b513336b6c32382b13289a6ed2e91dd31e23d9d52a683")

    def test_dist_is_current(self):
        self.assertEqual(b.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
