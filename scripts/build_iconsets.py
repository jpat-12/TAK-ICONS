#!/usr/bin/env python3
"""Build the ATAK iconset zips in dist/ from the PNG folders.

ATAK finds a marker's icon by "<iconset uid>/<group>/<file name>", so the uid, the
group and the file names must never change once markers use them. Entry names always
use "/": zips made on Windows with "\\" don't unpack into a group folder on Android.
Output is byte-for-byte repeatable, so --check can tell when dist/ is out of date.
"""
import argparse
import io
import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import quoteattr

ROOT = Path(__file__).resolve().parent.parent
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

# folder, iconset/group name, uid, version (raise it when any icon changes)
ICONSETS = [
    # Same uid the CAP plugins and the TAK-Esri integration already put on markers.
    ("IncidentIcons", "Incident Icons",
     "412c43f948b1664a3a0b513336b6c32382b13289a6ed2e91dd31e23d9d52a683", 12),
    # sha256("jpat-12/TAK-ICONS/User Icons")
    ("UserIcons", "User Icons",
     "53c8e300de5e3f77687830daa2eccdb7e64b82dc170eb4fe14b5dbde06a07471", 1),
]


def iconset_xml(name, uid, version, files):
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<iconset version="{version}" name={quoteattr(name)} '
        f'defaultGroup={quoteattr(name)} uid="{uid}" skipResize="false">',
    ]
    lines += [f"  <icon name={quoteattr(f)}/>" for f in files]
    lines.append("</iconset>\n")
    return "\n".join(lines).encode("utf-8")


def build(folder, name, uid, version):
    pngs = sorted(folder.glob("*.png"), key=lambda p: p.name)
    if not pngs:
        raise ValueError(f"no PNG files in {folder}")
    entries = [("iconset.xml", iconset_xml(name, uid, version, [p.name for p in pngs]))]
    for p in pngs:
        data = p.read_bytes()
        if not data.startswith(PNG_MAGIC):
            raise ValueError(f"not a PNG: {p}")
        entries.append((f"{name}/{p.name}", data))
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as z:
        for entry, data in entries:
            info = zipfile.ZipInfo(entry, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3  # same bytes on Windows and Linux
            info.external_attr = 0o644 << 16
            # Stored, not deflated: PNGs don't shrink, and zlib versions differ.
            z.writestr(info, data, zipfile.ZIP_STORED)
    return out.getvalue()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true",
                    help="only verify that dist/ matches the PNG folders")
    args = ap.parse_args(argv)
    stale = []
    for folder, name, uid, version in ICONSETS:
        data = build(ROOT / folder, name, uid, version)
        path = ROOT / "dist" / f"{name}.zip"
        if args.check:
            if not path.exists() or path.read_bytes() != data:
                stale.append(path.name)
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data)
            print(f"wrote {path.relative_to(ROOT)} ({len(data)} bytes)")
    if stale:
        print("out of date: " + ", ".join(stale) + "; run scripts/build_iconsets.py",
              file=sys.stderr)
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
