"""One line spoken by the 3 a.m. mosquito burglar."""

import os
from pathlib import Path

LINE = (
    "3:04 a.m. burglar report: slipped past your fan at the headboard, "
    "stole one bite off your ankle."
)
LIMIT = 100
# time, place in the room, bite spot -- plus the fan it slipped past
REQUIRED = ("3:04 a.m.", "fan", "headboard", "ankle")


def validate(line: str) -> None:
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("line must be one clean line, no padding")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"line is {len(line)} chars, limit is {LIMIT}")
    missing = [part for part in REQUIRED if part not in line]
    if missing:
        raise ValueError(f"missing required element(s): {', '.join(missing)}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} chars)")


if __name__ == "__main__":
    main()
