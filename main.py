#!/usr/bin/env python3
"""Entry for Self-Incriminating Bug Lines (one title line, <=200 chars).

The shortcut is named out loud, the fallout is total, and the
audit log delivers the punchline.
"""
import os

ENTRY = 'P0: I "fixed" the login redirect by deleting the auth check, so now everyone is admin and the audit log just says "thanks".'
LIMIT = 200  # gate: 1..200 characters


def main():
    assert 1 <= len(ENTRY) <= LIMIT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
