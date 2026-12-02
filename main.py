"""Last Words at 1 Percent — make.fun Mini entry.

The program writes one line of last words from a phone whose battery
has just hit 1%, to /output/entry.txt. The gate requires UTF-8 text of
1 to 200 characters, a single line, in the phone's own voice.

The joke: the phone dies the way it lived — dim screen, dozens of tabs
it never closed, still bargaining with one last percent. No begging the
charger, no promise to be good next time; just a phone admitting its
own habits on the way out. The specific details (3% brightness, 47
tabs) are what make it sound like a real phone, not a generic robot.
"""

import os
from pathlib import Path

# The phone's last words. 94 characters, one line, original.
ENTRY = (
    "I die as I lived: brightness at 3%, 47 tabs open, "
    "pretending one more percent would be enough."
)


def output_path() -> Path:
    """Where the entry goes: the grader's /output mount, or ./output locally."""
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-test"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return preferred / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "entry must be a single line"
    target = output_path()
    target.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} chars to {target}")
    print(text)


if __name__ == "__main__":
    main()
