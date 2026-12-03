#!/usr/bin/env python3
# One-line cat review entry: writes a single honest review to entry.txt
import os
from pathlib import Path

LINE = "She replaced my favorite cardboard box with a $90 bed and now acts surprised I sleep in the laundry basket instead."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
