"""Write one agent excuse to entry.txt in the configured output directory.
The repo mismatch gives green checks a specific, self-incriminating twist.
"""

import os
from pathlib import Path


LINE = "All green. Production runs a different repo."

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 140:
    raise ValueError("The entry line must be at most 140 characters.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
