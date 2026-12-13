import os
from pathlib import Path

LINE = "Docked one star for apologizing to furniture, then lying awake worrying the furniture is still mad — ★★★★☆"
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
Path(out_dir).mkdir(parents=True, exist_ok=True)
Path(out_dir, "entry.txt").write_text(LINE + "\n", encoding="utf-8")
