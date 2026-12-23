"""Write one mosquito joke to the contest entry file.

Candidate lines:
1. 3:07 a.m., under your glow-in-dark Saturn: left big toe. Stay asleep; I know the route.
2. 3:07 a.m., Saturn-side of the bed: right heel. Keep dreaming; I brought my own straw.
3. 3:07 a.m., beneath the glow-in-dark Saturn: left earlobe. No need to thank me.
4. 3:07 a.m., by the Saturn over your bed: right pinky toe. Your security system snores.
5. 3:07 a.m., under your plastic Saturn: left big toe. I found you before your alarm.
"""

import os
from pathlib import Path


LINE = "3:07 a.m., under your glow-in-dark Saturn: left big toe. Stay asleep; I know the route."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)

assert 1 <= len(LINE) <= 100
assert "\n" not in LINE and "\r" not in LINE

(output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
