#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat - entry point.

Copies the bundled image.jpg into MAKEFUN_OUTPUT_DIR (or the current
directory when the variable is unset) and prints the output path.
Standard library only.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "image.jpg")
    if not os.path.isfile(src):
        print(f"missing bundled image: {src}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "image.jpg")
    if os.path.abspath(dst) != os.path.abspath(src):
        shutil.copyfile(src, dst)
    # The deliverable is the caption-free image itself; hand back its path.
    print(dst, flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
