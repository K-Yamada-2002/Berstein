"""Extract only the byte ranges read by the real adaptive row.
Usage: python3 extract-mask-bytes.py rows witness.txt > AdaptiveMaskData.lean
The entire packed input is checked against the frozen #66 SHA-256.
Offsets are independently reconstructed from the geometry and signed bin;
the emitted data are bytes, not the decoded integers in AdaptiveSampleData.
"""
from hashlib import sha256
from pathlib import Path
import sys

data = Path(sys.argv[1]).read_bytes()
expected = '5e338a54e0e8fb5a148b8cb323462ed0937227a20dc3397fbb5150da1b38182a'
if len(data) != 56 * 56 * 155 * 8 or sha256(data).hexdigest() != expected:
    raise SystemExit('not the frozen #66 packed table')
entries = {}
count = 0
for line in Path(sys.argv[2]).read_text().splitlines():
    what, *args = line.split()
    if what != 'hop':
        continue
    v = list(map(int, args))
    lg, rg, a, b = (v[i] for i in (4, 5, 10, 11))
    for k in range(a,b+1):
        l,r,j = (lg,rg,k) if k < 0 else (rg,lg,-1-k)
        ix = 8 * ((l*56+r)*155+155+j)
        assert 0 <= ix <= len(data)-8
        entries[ix] = list(data[ix:ix+8])
        count += 1
print('import AdaptiveSample\n\nnamespace Berstein.AdaptiveQuarter')
print(f'-- {len(entries)} distinct words ({count} reads, repeated reads coalesced).')
print('def sampleMaskBytes : List (Nat × List Nat) := [')
print(',\n'.join(f'  ({i}, {w})' for i,w in sorted(entries.items())))
print(']\nend Berstein.AdaptiveQuarter')
