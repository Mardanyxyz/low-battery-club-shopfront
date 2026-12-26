#!/usr/bin/env python3
"""LOW BATTERY CLUB No. 1% — entry program.

The picture is rendered at build time by draw.py and committed as
shopfront.png (600x800 portrait). This program only copies it to the
harness output path, using the standard library alone, so grading needs
no imaging library.
"""
import os
import shutil
import stat


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "shopfront.png")
    out_dir = "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    os.chmod(dest, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # LOW BATTERY CLUB, No. 1%: one 600x800 portrait shopfront, copied out.
    print(dest, os.path.getsize(dest))


if __name__ == "__main__":
    main()
