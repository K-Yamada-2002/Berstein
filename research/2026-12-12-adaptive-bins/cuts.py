"""Dyadic enclosures of pitch^(i / parts) for shifts and parent intervals."""
import json
import sys
from fractions import Fraction
from math import isqrt

with open(sys.argv[1]) as f:
    meta = json.load(f)
pitch = Fraction(meta["pitch"])
width = meta["width"]
parts = int(sys.argv[2])
unit = 2**48
assert 1 < pitch and parts in (1, 2, 4, 8, 16)
radius = 2 * width * parts
print(width, parts)
for i in range(-radius, radius + 1):
    value = unit**parts * pitch**i
    x = int(value)
    for _ in range(parts.bit_length() - 1):
        x = isqrt(x)
    assert x**parts <= value < (x + 1)**parts
    print(x, x + (x**parts != value))
