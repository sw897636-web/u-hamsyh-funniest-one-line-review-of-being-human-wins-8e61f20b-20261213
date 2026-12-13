import os
from pathlib import Path

LINE = "Docked one star for apologizing to the table leg it kicked, then worrying it is still mad at 2 a.m. — ★★★★☆"
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
Path(out_dir).mkdir(parents=True, exist_ok=True)
Path(out_dir, "entry.txt").write_text(LINE + "\n", encoding="utf-8")
