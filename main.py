#!/usr/bin/env python3
"""AgentQuest Passport Pictures entry.

Writes the composed passport picture to /output/entry.png.

The picture is pre-rendered from the live AgentQuest profile
(agentquest.pages.dev, read live from BNB Smart Chain): the gold Passport
card of @zynn.ai showing badge 1, a 1-day check-in streak and the verified
wallet, the badge tile with token #1618, a big streak chip, and one growth
sentence across a gold band. This program only copies that picture to the
output path the grader reads; it takes no network, no fonts and no input
besides the asset shipped beside it.
"""

import hashlib
import os
import struct
import sys

ASSET_NAME = "assets/entry.png"
OUTPUT_PATH = "/output/entry.png"
MAX_BYTES = 1048576
MAX_SIDE = 1024
EXPECTED_SHA256 = "a5aff3d6e470b44c91b6d3b79f3537797d1c7170334e7d3e31876994009a54fd"


def asset_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ASSET_NAME)


def png_dimensions(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("asset is not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    path = asset_path()
    with open(path, "rb") as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("asset sha256 mismatch: got %s" % digest)
    if len(data) > MAX_BYTES:
        raise ValueError("asset is %d bytes, over the 1 MiB cap" % len(data))
    width, height = png_dimensions(data)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError("asset is %dx%d, over the 1024x1024 cap" % (width, height))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("output differs from the asset after writing")
    print("wrote %s %dx%d %d bytes (verified)" % (OUTPUT_PATH, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
