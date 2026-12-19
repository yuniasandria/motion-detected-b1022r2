#!/usr/bin/env python3
"""Write the one-line resignation entry."""

import os
from pathlib import Path

ENTRY = "I resign: after nine years, my duties were automated by a feeder, a litter robot, and a camera that calls me 'motion detected.'"


def write_entry(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    entry_out = os.environ.get("ENTRY_OUT")
    primary = Path(entry_out) / "entry.txt" if entry_out else Path("/output/entry.txt")
    local = Path("./entry.txt")
    try:
        write_entry(primary)
    except OSError:
        # The local copy below is the fallback when /output is unavailable.
        pass
    if primary.resolve() != local.resolve():
        write_entry(local)


if __name__ == "__main__":
    main()
