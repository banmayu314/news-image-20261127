#!/usr/bin/env python3
"""Sum up 27 November 2026 world news in one image.
make.fun bounty news-image-20261127.
Stdlib only, no network, deterministic: copies the bundled image
assets/entry.png to /output/entry.png (or output/entry.png locally).
Two runs write identical bytes.
"""
import os, shutil

def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "entry.png")
    out = "/output/entry.png" if os.path.isdir("/output") else os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    shutil.copyfile(src, out)
    print(f"wrote {out} {os.path.getsize(out)} bytes")

if __name__ == "__main__":
    main()
