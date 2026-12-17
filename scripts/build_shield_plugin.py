#!/usr/bin/env python3
"""Packages wp-plugin/marketnet-sovereign/ (with canonical_blocks/) into dist/marketnet-sovereign.zip."""

import os
import shutil
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SLUG = "marketnet-sovereign"
PLUG_DIR = os.path.join(ROOT, "wp-plugin", SLUG)
BLOCKS_SRC = os.path.join(ROOT, "build_blocks")
BLOCKS_DST = os.path.join(PLUG_DIR, "canonical_blocks")
DIST = os.path.join(ROOT, "dist", f"{SLUG}.zip")


def main():
    if os.path.exists(BLOCKS_DST):
        shutil.rmtree(BLOCKS_DST)
    os.makedirs(BLOCKS_DST, exist_ok=True)
    for fn in sorted(os.listdir(BLOCKS_SRC)):
        if fn.endswith(".blocks.html") or fn == "registry.json":
            shutil.copy2(os.path.join(BLOCKS_SRC, fn), os.path.join(BLOCKS_DST, fn))

    os.makedirs(os.path.dirname(DIST), exist_ok=True)
    with zipfile.ZipFile(DIST, "w", zipfile.ZIP_DEFLATED) as zf:
        for dirpath, _, filenames in os.walk(PLUG_DIR):
            for fn in sorted(filenames):
                full = os.path.join(dirpath, fn)
                arc = os.path.join(SLUG, os.path.relpath(full, PLUG_DIR))
                zf.write(full, arc)
    print(f"Packaged {DIST} ({os.path.getsize(DIST)} bytes)")


if __name__ == "__main__":
    main()
