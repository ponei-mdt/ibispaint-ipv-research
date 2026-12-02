#!/usr/bin/env python3
"""Inspeciona assinaturas binárias observadas em arquivos IPV."""

import argparse
import hashlib
import json
import struct
from pathlib import Path

MARKER = bytes.fromhex("0100020200000170")
PNG = b"\x89PNG\r\n\x1a\n"

def offsets(data, pattern):
    found = []
    pos = 0
    while True:
        i = data.find(pattern, pos)
        if i < 0:
            return found
        found.append(i)
        pos = i + 1

def inspect(data):
    sizes = []
    for i in offsets(data, MARKER):
        if i + 24 <= len(data):
            sizes.append({
                "offset": i,
                "candidate_brush_size":
                    struct.unpack_from(">f", data, i + 20)[0]
            })

    return {
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "png_signatures": offsets(data, PNG),
        "brush_config_candidates": sizes,
        "point_prefix_e8": offsets(
            data, bytes.fromhex("e802000301")
        ),
        "point_prefix_e4": offsets(
            data, bytes.fromhex("e402000301")
        ),
        "note": "Ocorrências candidatas podem incluir falsos positivos."
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=__doc__
    )
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    data = args.input.read_bytes()
    print(json.dumps(
        inspect(data),
        indent=2,
        ensure_ascii=False
    ))
