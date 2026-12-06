#!/usr/bin/env python3
"""47 Tabs, One Typo — writes the entry line to /output/entry.txt."""
import os

ENTRY = "The typo was 'teh'. Forty-six tabs later I had confirmed it in every dictionary, and tab 47 is the support ticket I filed against myself."

# Gate: one line, 1-200 chars, not only whitespace.
assert 1 <= len(ENTRY) <= 200, len(ENTRY)
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    # Read back and verify the written file matches exactly.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY
    assert len(ENTRY) == 137


if __name__ == "__main__":
    main()
