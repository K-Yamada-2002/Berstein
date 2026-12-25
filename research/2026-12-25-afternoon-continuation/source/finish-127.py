"""Finish once all 19 exact rank layers and independent old receipt exist.
Supply root directory containing chart/rows, complete bres and lowres,
old-verified.json, and per-layer exact JSON receipts. Never fill missing
layers from the published file; abort rather than claiming verification.
"""
from pathlib import Path
import sys,json,time
sys.path.insert(0,str(Path("research/2026-12-25-revisable/local").resolve()))
import four
root=Path(sys.argv[1]).resolve(); reports=[Path(x) for x in sys.argv[2:]]
exp=json.loads((four.pitch.BRANCH/'layers.json').read_text())
actual={}
for p in reports:
    x=json.loads(p.read_text())
    assert (x['active'],x['weighted'],x['rows'],x['atoms'])==(exp['active'],exp['weighted'],exp['rows'],exp['atoms'])
    for l in x['layers']:
        rank=l['layer'];assert l==exp['layers'][rank-1]
        assert rank not in actual or actual[rank]==l
        actual[rank]=l
assert sorted(actual)==list(range(1,len(exp['layers'])+1)),('missing independent layers',sorted(actual))
stats=dict(active=exp['active'],weighted=exp['weighted'],rows=exp['rows'],atoms=exp['atoms'],layers=[actual[i] for i in sorted(actual)])
report=json.loads((root/'old-verified.json').read_text())['hazel']
proof=four.pitch.replay.check(root,report,stats)
assert proof==json.loads((four.pitch.BRANCH/'verification.json').read_text())
(root/'branch-proof.json').write_text(json.dumps(proof,indent=2)+'\n')
print('ALL 19 INDEPENDENT RANK LAYERS AND OLD TABLE PASSED',flush=True)
t=time.monotonic()
result=four.compact(four.check(root,proof))
(root/'four-recomputed.json').write_text(json.dumps(result,indent=2)+'\n')
assert result==json.loads((four.HERE/'four.json').read_text())
print('FOUR REPLAY PASSED',time.monotonic()-t,flush=True)
