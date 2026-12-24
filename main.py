#!/usr/bin/env python3
"""Empty Mug, 3 PM: The Refill Text — make.fun one-liner entry.

Writes a single witty text message (under 159 characters) that an
empty desk coffee mug would send its owner at 3 PM begging for a refill.
"""

import os
from pathlib import Path

# Drafted candidates considered:
# 1. "hey. it's me. your mug. we've been through a lot today but 3pm me
#     is empty and honestly? that's a you problem. refill pls"
# 2. "u up? no wait — i'm empty. it's 3pm, i'm staring at your
#     spreadsheet too, and i refuse to do it sober. coffee. now."
# 3. "quick check-in: i'm empty, you're fading, that 3pm meeting is
#     in 20. we both know how this ends. refill me and nobody gets hurt."
# 4. The line below — specific (2:40, the last email), mug's voice,
#    clean office humor, reads like a real text.
# 5. "babe wake up, it's 3pm and i'm bone dry. you brought me into
#     this office, you don't get to abandon me now. refill."

LINE = (
    "SOS from your desk: I've held nothing but regret since 2:40. "
    "One refill and I'll pretend that last email never happened."
)


def main() -> None:
    assert len(LINE) < 159, f"line too long: {len(LINE)} chars"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
