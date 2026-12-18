#!/usr/bin/env python3
"""
Erzeugt aus der Original-Firmware der Rotation LED Uhr EC1838B
eine Firmware mit deutscher Zeit- und Temperaturansage.

Aufruf:
    python firmware_patch.py EC1838B.hex
Ergebnis:
    Ordner "deutsch" mit der neuen EC1838B.hex

Es wird nur die Hersteller-Firmware aus
20241015042037EC1838B.rar (Banggood) unterstuetzt. Jede andere Datei
wird abgelehnt, damit nichts Falsches auf die Uhr kommt.
Benoetigt nur Python 3, keine weiteren Pakete.
"""
import hashlib
import os
import sys

# (Adresse, Original-Bytes, neue Bytes)
PATCH = [
    (0x13F9, "e56825e02471f87601af680568ef25e02472f8761d9001dce06009af42",
             "741d121a3d9001dce06009af42124f41ad078002ad427f01121a4d741f"),
    (0x1417, "4f41ad078002ad427f01121933af417e",
             "1a3de5416006fd7f0112193302146c00"),
    (0x1428, "ef7017e56825e02471f87601ad680568ed25e02472f8761f8020c3ef940aee648094805015e56825e02471f87601af680568ef25e02472f8761ee5416006fd7f01121933",
             "0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"),
    (0x1A06, "900227e0fe603fe56825e02471f87601ad680568ed25e02472f8a606e56825e02471f87601ae680568ee25e02472f8761ce56825e02471f87601ae680568ee25e02472f87622900228e0fe601be56825e02471f87601ee90530d93fead680568ed25e02472f8a606900229e0fe6015",
             "ed75f06484adf06005741c121a3ded602524eb4004ed021a3ded75f00a842412fce5f0600db40102741e121a3d7422121a3dec021a3d22ffe56825e02471f8760108eff6056822bd0105741e021a3d0219330000000000000000000000000000000000000000000000000000000000"),
    (0x2208, "1933",
             "1a4d"),
]
EXPECTED_SHA256 = "bd7ba8893f31efbf8f2537c70bee80375162169930338ce896f203152ec62b58"
EXPECTED_SIZE = 21324


def read_hex(path):
    lines = open(path, "rb").read().decode("ascii").split()
    mem = {}
    for line in lines:
        rec = bytes.fromhex(line[1:])
        if sum(rec) & 0xFF:
            sys.exit("Fehler: Pruefsumme in der Hex-Datei stimmt nicht.")
        if rec[3] == 0:
            addr = rec[1] << 8 | rec[2]
            for i, b in enumerate(rec[4:-1]):
                mem[addr + i] = b
    return lines, mem


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = sys.argv[1]
    lines, mem = read_hex(src)
    image = bytes(mem.get(i, 0xFF) for i in range(max(mem) + 1))
    if len(image) != EXPECTED_SIZE or hashlib.sha256(image).hexdigest() != EXPECTED_SHA256:
        sys.exit("Abbruch: Das ist nicht die erwartete Original-Firmware "
                 "(20241015042037EC1838B). Es wurde nichts geaendert.")

    for addr, old, new in PATCH:
        old, new = bytes.fromhex(old), bytes.fromhex(new)
        assert image[addr:addr + len(old)] == old
        for i, b in enumerate(new):
            mem[addr + i] = b

    out = []
    for line in lines:
        rec = bytearray.fromhex(line[1:])
        if rec[3] == 0:
            addr = rec[1] << 8 | rec[2]
            rec[4:-1] = bytes(mem[addr + i] for i in range(rec[0]))
            rec[-1] = -sum(rec[:-1]) & 0xFF
        out.append(":" + rec.hex().upper())

    raw = open(src, "rb").read()
    nl = "\r\n" if b"\r\n" in raw else "\n"
    os.makedirs("deutsch", exist_ok=True)
    dst = os.path.join("deutsch", "EC1838B.hex")
    with open(dst, "w", newline="") as f:
        f.write(nl.join(out) + (nl if raw.endswith(nl.encode()) else ""))
    print("Fertig:", dst)


if __name__ == "__main__":
    main()
