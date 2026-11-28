#!/usr/bin/env python3
"""Publisher for "The World in One Day" - Saturday 28 November 2026.

The artwork ships inside the repository as entry.png, already rendered at
1024 by 1024 pixels: a one-page broadsheet with 3 hero stories, 13 pictured
panels, a dot-matrix world map with numbered pins, 25 numbered briefs, a UTC
timeline and a date check - 41 stories in all. This program uses only the
Python standard library: it validates the bundled image and copies it into
the output directory the grader provides, so both runs write identical bytes.
"""
import os, shutil, sys
from pathlib import Path

MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"

def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    if not src.is_file():
        print(f"error: artwork not found: {src}", file=sys.stderr); return 1
    data = src.read_bytes()
    if not (data.startswith(PNG_MAGIC) or data.startswith(JPEG_MAGIC)):
        print("error: artwork is neither PNG nor JPEG", file=sys.stderr); return 1
    if len(data) > MAX_BYTES:
        print(f"error: artwork is {len(data)} bytes, over the {MAX_BYTES} limit", file=sys.stderr); return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(src, target)
    print(f"The World in One Day -- Saturday 28 November 2026")
    print(f"published {len(data)} bytes -> {target}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
