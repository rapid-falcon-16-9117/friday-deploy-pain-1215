"""Friday-deploy one-liner entry.

Writes the single line to entry.txt inside the output directory the
grader hands us through MAKEFUN_OUTPUT_DIR, falling back to /output
when that variable is not set (local runs, container default).
"""

import os
from pathlib import Path

LINE = (
    "Deploying Friday at 4:30 isn't brave — it's booking your 11pm panic "
    "for when the only person who knows DNS is dancing at a wedding."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


MAX_CHARS = 140  # competition cap for the one-liner


def check_line(line: str) -> None:
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")


def main() -> None:
    check_line(LINE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {entry_path}")


if __name__ == "__main__":
    main()
