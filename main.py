#!/usr/bin/env python3
"""Entry for make.fun competition u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c."""
import os
from pathlib import Path

TEXT = 'Glacial — my video call is now a slideshow.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
