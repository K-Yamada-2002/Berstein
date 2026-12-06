from fractions import Fraction
from pathlib import Path
import json,sys
lo,hi,F,dst=sys.argv[1:]
C=json.loads(Path(F).read_text())
r=Fraction(hi)
for row in C[::-1]:
 assert Fraction(row[0])<r<=Fraction(row[1])
 r=Fraction(row[0])
assert r==Fraction(lo)
Path(dst).write_text(json.dumps(dict(guard_floor=lo,upper=hi,chain=C[::-1]),indent=2)+'\n')
