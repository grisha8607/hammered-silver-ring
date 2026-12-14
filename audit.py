"""Audit a binary STL in millimeters using only the Python standard library."""
from collections import Counter
from pathlib import Path
from struct import Struct
import sys


def audit(path):
    record = Struct("<12x3f3f3f2x")
    edges = Counter()
    volume6 = 0.0
    with path.open("rb") as stream:
        stream.seek(80)
        count = int.from_bytes(stream.read(4), "little")
        if not count or path.stat().st_size != 84 + count * record.size:
            raise ValueError("Expected a non-empty binary STL")
        for _ in range(count):
            face = record.unpack(stream.read(record.size))
            a, b, c = face[:3], face[3:6], face[6:]
            for u, v in ((a, b), (b, c), (c, a)):
                edges[u, v] += 1
            x, y, z = a
            i, j, k = b
            p, q, r = c
            volume6 += x*(j*r-k*q) + y*(k*p-i*r) + z*(i*q-j*p)
    if any(u == v or n != 1 or edges[v, u] != 1
           for (u, v), n in edges.items()):
        raise ValueError("Unpaired, repeated or collapsed edge")
    volume = volume6 / 6
    if volume <= 0:
        raise ValueError("Non-positive signed volume")
    print(f"{path.name} | {count} triangles | {volume:.2f} mm^3 | {volume*0.01036:.2f} g")


if __name__ == "__main__":
    for model in map(Path, sys.argv[1:] or sorted(Path.cwd().glob("*.stl"))):
        audit(model)

