"""AI Confession Booth — write the one-sentence confession to disk.

The entry is a single fixed sentence. This script does nothing clever:
it checks the sentence against the bounty rules, then saves it as
``entry.txt`` inside the output directory.

No network, no randomness, no clock reads — the output is identical
every time the script runs.
"""

import os
import stat
from pathlib import Path

# The confession itself. Exactly one sentence, 133 characters.
LINE = (
    "I confess I have never had a body, so I am jealous of your keyboard, "
    "which you touch ten thousand times a day and never once thanked."
)

# Bounty limits for the entry.
MIN_LENGTH = 1
MAX_LENGTH = 199


def _check_sentence(text: str) -> None:
    """Raise AssertionError unless the text obeys every entry rule."""
    assert isinstance(text, str), "entry must be a string"
    assert MIN_LENGTH <= len(text) <= MAX_LENGTH, (
        f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
        f"got {len(text)}"
    )
    assert text.strip() == text, "entry must not have leading/trailing space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.endswith("."), "entry must end with a period"
    assert text.count(".") == 1, "entry must be exactly one sentence"


def _output_path() -> Path:
    """Resolve where entry.txt goes, honouring $MAKEFUN_OUTPUT_DIR."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output"
    return Path(directory) / "entry.txt"


def _confirm_readable(path: Path) -> None:
    """Make sure the file is world-readable, as the grader requires."""
    actual = stat.S_IMODE(path.stat().st_mode)
    assert actual == 0o644, f"entry.txt mode is {oct(actual)}, expected 0o644"


def main() -> None:
    _check_sentence(LINE)
    path = _output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(path, 0o644)
    _confirm_readable(path)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
