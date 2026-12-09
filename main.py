"""Entry for the funniest lazy one-liner.

Writes the single line to entry.txt in the grader's output directory.
The competition gate is 1-200 characters.
"""

import os
import tempfile

LINE = "I bought a standing desk, then a chair for it, then I sat down to celebrate."

CHAR_LIMIT = 200


def _valid(line):
    return 1 <= len(line) <= CHAR_LIMIT


def _out_dir():
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    return wanted.strip() or "/output"


def _save(line, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(line)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return path


def main():
    if not _valid(LINE):
        raise SystemExit(f"entry fails the 1-200 char gate ({len(LINE)} chars)")
    print(_save(LINE, _out_dir()))


if __name__ == "__main__":
    main()
