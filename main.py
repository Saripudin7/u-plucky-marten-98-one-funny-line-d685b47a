#!/usr/bin/env python3
"""One Funny Line - make.fun entry u-plucky-marten-98-one-funny-line-d685b47a.

Writes a single original one-liner to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python standard library only, no
network access, fully deterministic: the same bytes on every run.
"""

import os

LINE = (
    "I asked AI to write my wedding vows; "
    "it told me to upgrade to Premium before committing to anything."
)


def main() -> int:
    # Self-check the gate before writing anything: the scorer only
    # accepts UTF-8 text of 1-200 characters, not only white space,
    # and the entry must stand as one single line.
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        print(f"entry is {len(text)} characters, must be 1-200", flush=True)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", flush=True)
        return 1
    if not text.strip():
        print("entry must not be only white space", flush=True)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
