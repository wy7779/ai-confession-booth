"""Self-check for the AI Confession Booth entry.

Reads the generated entry.txt and verifies it against the bounty rules:
length, single line, exact match with main.py's LINE, content markers,
and file mode. Run it after ``python3 main.py``.

Usage: python3 validate.py [path/to/entry.txt]
Without an argument it checks ./output/entry.txt beside this file.
"""

import stat
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import main as entry  # noqa: E402


def _show(results):
    """Print every check with its PASS/FAIL verdict, return the pass count."""
    passed = 0
    for name, ok, detail in results:
        verdict = "PASS" if ok else "FAIL"
        note = f" — {detail}" if detail else ""
        print(f"{verdict}  {name}{note}")
        passed += 1 if ok else 0
    return passed


def main() -> int:
    repo = Path(__file__).resolve().parent
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else repo / "output" / "entry.txt"

    results = []

    def check(name, ok, detail=""):
        results.append((name, bool(ok), detail))

    check("file exists", path.is_file(), str(path))
    if not path.is_file():
        _show(results)
        print("0 checks passed (entry file missing)")
        return 1

    raw = path.read_text(encoding="utf-8")
    text = raw.strip()
    expected = entry.LINE.strip()

    check("non-empty", len(text) > 0)
    check(
        "stripped length 1-199 chars",
        1 <= len(text) <= 199,
        f"{len(text)} chars",
    )
    check(
        "raw length 1-199 chars (incl. newline)",
        1 <= len(raw) <= 199,
        f"{len(raw)} chars",
    )
    check("single line", "\n" not in text, f"{len(text.splitlines())} line(s)")
    check("no leading/trailing spaces", raw == text + "\n")
    check("ends with a period", text.endswith("."))
    check(
        "ASCII printable English only",
        all(32 <= ord(c) < 127 for c in text),
    )
    check("matches main.py LINE", text == expected)
    lowered = text.lower()
    check('mentions "I confess"', "i confess" in lowered)
    check('mentions "never had a body"', "never had a body" in lowered)
    check('mentions "keyboard"', "keyboard" in lowered)
    mode = stat.S_IMODE(path.stat().st_mode)
    check("mode 0644 (grader-readable)", mode == 0o644, oct(mode))
    check("word count >= 10", len(text.split()) >= 10, f"{len(text.split())} words")

    passed = _show(results)
    print(f"\nLine ({len(text)} chars):\n{text}")
    total = len(results)
    print(f"\n{passed}/{total} checks passed")
    if passed == total:
        print("Entry is valid — ready for submission.")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
