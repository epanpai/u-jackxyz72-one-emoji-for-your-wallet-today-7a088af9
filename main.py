#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — entry program (program/v1).

Writes exactly one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output): the bathtub U+1F6C1.

Why this emoji: "taking a bath" is the trader's own idiom for suffering
a heavy loss — the wallet is in the tub, soaking in red. It is the
funniest, most painfully accurate wallet mood in a single glyph, and
every trader understands it instantly, with no words attached.

Deterministic: fixed string, stdlib only, no network, no randomness,
no secrets. Self-checks the gate (UTF-8, 1-280 characters, not only
whitespace, exactly one emoji and nothing else — no newline, no second
grapheme, no ZWJ sequence) before writing, writes atomically, and reads
the file back byte-for-byte.
"""

import os
import sys
import unicodedata

# U+1F6C1 BATHTUB — "taking a bath": the trader idiom for a heavy loss.
ENTRY = "\U0001F6C1"


def main() -> int:
    text = ENTRY
    raw = text.encode("utf-8")
    # Gate: UTF-8 text of 1 to 280 characters, not only whitespace.
    if not (1 <= len(text) <= 280):
        print(f"gate fail: length {len(text)} chars, need 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    # Exactly one emoji and nothing else: one Unicode code point, in the
    # Symbol-other (So) category, no whitespace, no punctuation, no
    # letters, no digits, no second grapheme, no ZWJ/VS16.
    if len(text) != 1:
        print(f"gate fail: {len(text)} code points, need exactly 1", file=sys.stderr)
        return 1
    ch = text[0]
    if unicodedata.category(ch) != "So":
        print(f"gate fail: U+{ord(ch):04X} is not an So emoji", file=sys.stderr)
        return 1
    if len(raw) != 4:
        print(f"gate fail: {len(raw)} bytes, expected 4 for U+1F6C1", file=sys.stderr)
        return 1
    if raw != b"\xf0\x9f\x9b\x81":
        print("gate fail: bytes are not U+1F6C1 BATHTUB", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(raw)
    os.replace(tmp, path)
    with open(path, "rb") as f:
        back = f.read()
    if back != raw:
        print("gate fail: read-back differs from entry", file=sys.stderr)
        return 1
    # Decode the read-back too: it must be exactly one code point,
    # the same emoji — guards against a partial or mangled write
    # that still happens to match in raw bytes length.
    if back.decode("utf-8") != text:
        print("gate fail: read-back does not decode to the entry", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(text)} char, {len(back)} bytes (U+1F6C1 BATHTUB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
