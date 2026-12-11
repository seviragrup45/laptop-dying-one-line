#!/usr/bin/env python3
"""Write the dying laptop's last line to /output/entry.txt."""

import os

# Coordinator pass 1: name the fake updates precisely, so the confession
# is specific to a laptop and the resignation punchline lands harder.
ENTRY = "Confession at 1%: those 'restarting' updates were naps, and this flicker is my resignation letter."


def main() -> None:
    # Coordinator pass 2: guard the gate exactly — one non-blank line,
    # 1-120 characters, anchored to the 1% battery in the brief.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    assert "1%" in ENTRY
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
