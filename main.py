#!/usr/bin/env python3
"""One-Line Tech Roast entry (make.fun: u-hamsyh-one-line-tech-roast-9db19b54).

Writes a single original roast line about AI to /output/entry.txt.
Stdlib only, fully deterministic: the same bytes on every run.
Gate: UTF-8 text, 1-160 characters, not only whitespace.
"""

import os

ROAST = "I asked the AI for an original idea; it quoted my own tweet back at me."


def main():
    # Gate check, done locally too: 1-160 chars, not only whitespace.
    assert 1 <= len(ROAST) <= 160 and ROAST.strip(), "roast fails the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
