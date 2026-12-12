"""Enclose integer powers for the relative child-bin test."""
from fractions import Fraction
import json
from math import ceil, floor
import sys

with open(sys.argv[1]) as stream:
    metadata = json.load(stream)
pitch = Fraction(metadata["pitch"])
bins = 2 * metadata["width"] + 1
for i in range(-bins, bins + 1):
    value = 2**48 * pitch**i
    print(floor(value), ceil(value))
