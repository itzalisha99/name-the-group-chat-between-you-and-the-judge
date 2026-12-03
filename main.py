#!/usr/bin/env python3
"""Name the group chat between me and the Judge AI."""
import os

NAME = "The Judge Is Typing\u2026"

def validate(text):
    """Gate: 1-140 chars, one line, not only whitespace."""
    assert 1 <= len(text) <= 140, "name must be 1-140 chars"
    assert "\n" not in text and "\r" not in text, "name must be one line"
    assert text.strip(), "name must not be only whitespace"
    return True

def verify_written(path, expected):
    """Read back entry.txt and prove it is byte-identical to NAME."""
    with open(path, "rb") as f:
        data = f.read()
    assert data == expected.encode("utf-8"), "entry.txt differs from NAME"
    return True

def main():
    validate(NAME)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(NAME)
    verify_written(path, NAME)
    print(f"wrote {len(NAME.encode('utf-8'))} bytes to {path}")

if __name__ == "__main__":
    main()
