#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send (make.fun entry).

Writes one unsendable line to a boss to /output/entry.txt.
Self-contained: no network, no secrets, no files outside the repo.
"""

import os

ENTRY = "You renamed my deck final_v7_REAL at 11:48 p.m., presented slide 3 as your 'vision' at Friday's all-hands, then asked in my review why I wasn't a team player. I'm the team. You're the player."


def main() -> None:
    # Fail fast if the entry ever breaks the gate (1-200 chars, non-blank,
    # one line): a silent invalid write would fail grading with no clue why.
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
