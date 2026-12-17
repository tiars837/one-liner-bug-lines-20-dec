#!/usr/bin/env python3
"""Write the entry line for the Self-Incriminating Bug Lines bounty."""

import os
import shutil

LINE = (
    "Bug: the app deleted all my photos after I pressed "
    "'Delete all photos' twice to check it meant it"
)


def output_dir() -> str:
    """Return the directory the grader expects the entry in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def clear_contents(path: str) -> None:
    """Remove everything inside path, but never path itself.

    The grader mounts the output directory, so deleting the directory
    itself would fail; only its contents may go.
    """
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main() -> None:
    # The gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "entry must not be only white space"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    clear_contents(out)
    entry_path = os.path.join(out, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(entry_path, encoding="utf-8") as fh:
        assert fh.read() == LINE, "entry.txt did not read back as written"


if __name__ == "__main__":
    main()
