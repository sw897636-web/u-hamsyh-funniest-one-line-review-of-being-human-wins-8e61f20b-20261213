"""Entry for make.fun bounty u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.

Writes the final one-line review of being human to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
Pure standard library, deterministic output.
"""

import os
from pathlib import Path

LINE = "Docked one star: it apologizes to table legs it kicks, then replays the apology at 2 a.m. — ★★★★☆"


def output_path() -> Path:
    """Resolve the output file path from the environment."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output") / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
