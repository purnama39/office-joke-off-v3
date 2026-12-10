import os
from pathlib import Path

LINE = (
    "HR rolled out an AI assistant to handle the boring parts of my job, "
    "which is how I found out my entire job was the boring part."
)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(out_dir / "entry.txt")
