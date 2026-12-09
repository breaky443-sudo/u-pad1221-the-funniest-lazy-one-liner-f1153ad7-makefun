"""Lazy One-Liner entry: one funny line about laziness.

Gate: entry.txt must be 1-200 chars.
"""

import os

TEXT = "I bought a standing desk, then a chair for it, then I sat down to celebrate."

MAX_CHARS = 200


def _check(text):
    assert 1 <= len(text) <= MAX_CHARS, "entry over char gate"


def write_entry(text, out_dir):
    """Write one entry text; the grader reads it as another user."""
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out, 0o644)
    return out


def main():
    _check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    print(write_entry(TEXT, out_dir))


if __name__ == "__main__":
    main()
