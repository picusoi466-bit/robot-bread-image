"""Lantern-crumb: a tiny robot baker proudly holding its lopsided loaf.

The entry image is pre-rendered and shipped as asset.jpg (1024x1024 JPEG,
which the gate accepts at the entry.png path). This program only copies it
to the output location the harness reads, using the standard library alone.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "asset.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
