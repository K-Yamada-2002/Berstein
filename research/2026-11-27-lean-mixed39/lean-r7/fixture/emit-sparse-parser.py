"""Emit the parser reproducibly from the read-only upstream Lean source."""
from pathlib import Path
from hashlib import sha256
import sys
up=Path(sys.argv[1])
assert sha256(up.read_bytes()).hexdigest()=='6f5db386e8d2e54e8d8818d7bac112357c5ae7240f37281235660706a128c641'
s=up.read_text()
s=s[s.index('/-!'):s.index('\nend Berstein.GraphReplay')+len('\nend Berstein.GraphReplay')]
s=s.replace('Berstein.GraphReplay','Berstein.SparseReplayInput')
s=s.replace('prepareSide raw','SparseGraph.prepareRatios raw').replace('!checkPrepared side','!SparseGraph.checkRatios side')
print('import SparseGraph\n\n'+s)
