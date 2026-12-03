"""One line only: your cat's honest review of you.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only.
"""

import os
from pathlib import Path

LINE = "Five stars for the heated laptop; minus one because he screams every time I sit on his face at 3am."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
