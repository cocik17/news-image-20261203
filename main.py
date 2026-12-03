#!/usr/bin/env python3
"""THE WORLD TODAY — Thursday 3 December 2026 (make.fun news-image-20261203).

Writes the entry image to /output/entry.png by decoding the base64
payload stored beside this file in entry.png.b64.
Python 3.13, standard library only; deterministic: every run writes
the same bytes.
"""
import base64
import hashlib
import os

# SHA-256 of the decoded entry.png (1024x1024, 171902 bytes).
EXPECTED_SHA256 = "cc19ab55eac6e95ca27b380a27b702e6cd865e03a105b206557fa89f0d04e6df"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.png.b64"), "rb") as f:
        data = base64.b64decode(f.read(), validate=True)
    if data[:8] != PNG_SIGNATURE:
        raise SystemExit("entry payload is not a PNG")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit("entry payload sha256 mismatch: " + digest)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
