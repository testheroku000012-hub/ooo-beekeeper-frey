#!/usr/bin/env python3
"""Write one out-of-office auto-reply line to /output/entry.txt.

The voice is a beekeeper who is genuinely away until Monday: urgent
senders get a clear text-me path, everyone else gets a warm joke
instead of a template.
"""

from pathlib import Path

LINE = (
    "Out until Monday with my bees — urgent? Text me. "
    "They don't read email, and this week I'm happily learning how."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
