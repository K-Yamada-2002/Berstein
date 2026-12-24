"""Repeat one-orbit full contextual relaxation on X's last 11-letter pair.
Threshold is current strict numerical lower endpoint, not rounded cap."""
import json,sys,runpy
from fractions import Fraction as F
from pathlib import Path
import scan
scan.base=set(json.load(open('maximal255/safe-envelope-9-sym.json'))['bans'])
scan.threshold=F('4.3118997824499431300111733')
print(json.dumps(dict(type='meta',base=sorted(scan.base),threshold=str(scan.threshold))),flush=True)
scan.scan_one('32112131123')
