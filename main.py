#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — make.fun entry.

Writes one sentence, the funniest excuse for walking into a meeting late,
to /output/entry.txt. Gate: UTF-8, 1-199 chars, not only whitespace.
Stdlib only.
"""

import hashlib
import os
import stat

LINE = "Sorry I'm late \u2014 the lift mistook me for a delivery and dropped me at the loading dock, where the forklift driver made me sign for myself."


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"entry.txt mode must be 0644, got {oct(mode)}"
    with open(path, "rb") as f:
        back = f.read()
    assert back == data, "read-back bytes differ from written bytes"
    back_text = back.decode("utf-8")
    assert back_text == text, "read-back text differs from written text"
    print(f"wrote {len(data)} bytes to {path}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
