import os
from pathlib import Path

LINE = "Minus one star for every time it pushes a pull door while making eye contact with the sign — ★☆☆☆☆"
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
Path(out_dir).mkdir(parents=True, exist_ok=True)
Path(out_dir, "entry.txt").write_text(LINE + "\n", encoding="utf-8")
