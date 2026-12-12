"""Input ranges for the optional floating-point gap proposals."""
from decimal import Decimal
from pathlib import Path

seen = set()
for filename, offset in [("west-a", 0), ("west-b", 78004)]:
    for row in Path(filename).read_text().splitlines():
        seen.add(int(row.split()[0])+offset)
start = Decimal("4.07999998")
step = Decimal("5e-9")
margin = Decimal("6e-9")
last = -1
for i in sorted(seen | {78004+47952}):
    if i > last+1:
        print(start + step*(last+1) - margin, start + step*i + margin)
    last = i
