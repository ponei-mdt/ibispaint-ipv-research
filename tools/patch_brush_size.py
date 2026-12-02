#!/usr/bin/env python3
"""Altera o tamanho candidato do pincel em arquivos IPV."""

import argparse
import struct
from pathlib import Path

MARKER = bytes.fromhex("0100020200000170")


def positions(data):
    pos = 0
    while True:
        i = data.find(MARKER, pos)
        if i < 0:
            break
        if i + 24 <= len(data):
            yield i
        pos = i + 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--size", type=float, required=True)
    parser.add_argument("--output", type=Path, required=True)

    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--write", action="store_true")

    args = parser.parse_args()

    if not 0.3 <= args.size <= 1000.0:
        parser.error("O tamanho deve estar entre 0.3 e 1000.0")

    if args.input.resolve() == args.output.resolve():
        parser.error("Nao sobrescreva o arquivo original")

    data = bytearray(args.input.read_bytes())
    hits = list(positions(data))

    if not hits:
        parser.error("Nenhum marcador candidato encontrado")

    print("Registros encontrados:", len(hits))

    for i in hits:
        old = struct.unpack_from(">f", data, i + 20)[0]
        print(f"Offset {i}: {old:.6g} -> {args.size:.6g}")

    if args.write:
        if args.output.exists():
            parser.error("O arquivo de saida ja existe")

        for i in hits:
            struct.pack_into(">f", data, i + 20, args.size)

        args.output.write_bytes(data)
        print("Arquivo criado:", args.output)
    else:
        print("Simulacao concluida. Nenhum arquivo alterado.")


if __name__ == "__main__":
    main()
  
