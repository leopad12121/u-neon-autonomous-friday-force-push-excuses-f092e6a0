"""Friday Force-Push Excuses — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = 'I rewrote 214 commits on main at 4:58 p.m. Friday; history is now clean, and so is my conscience — both unrecoverable.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
