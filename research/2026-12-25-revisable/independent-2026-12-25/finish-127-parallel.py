"""Actual rank receipts + parallel inverse first pass, then original later passes.

Run from the pinned #127 checkout. Args: absolute replay dir; absolute compiled
local-checkpoint-parallel; independent JSON reports for every rank. Resume
only a first-pass receipt generated in this run family, verified against
all input hashes and the measured first-pass result. The source does not
fill any missing receipt from #127. All final counters and data hashes must
match the original complete four.json before reporting acceptance.
"""
from pathlib import Path
from hashlib import sha256
import sys,json,time,os,subprocess
sys.path.insert(0,str(Path("research/2026-12-25-revisable/local").resolve()))
import four
root=Path(sys.argv[1]).resolve();binary=Path(sys.argv[2]).resolve()
reports=[Path(x) for x in sys.argv[3:]]
exp=json.loads((four.pitch.BRANCH/'layers.json').read_text())
actual={}
def digest(p):
    h=sha256()
    with Path(p).open('rb') as f:
        while b:=f.read(1<<20):h.update(b)
    return h.hexdigest()
for p in reports:
    x=json.loads(p.read_text())
    assert all(x[k]==exp[k]for k in ('active','weighted','rows','atoms'))
    for l in x['layers']:
        rank=l['layer'];assert l==exp['layers'][rank-1]
        assert rank not in actual or actual[rank]==l
        actual[rank]=l
assert sorted(actual)==list(range(1,len(exp['layers'])+1)),('missing ranks',sorted(actual))
stats=dict(active=exp['active'],weighted=exp['weighted'],rows=exp['rows'],atoms=exp['atoms'],layers=[actual[i] for i in sorted(actual)])
expect=json.loads((four.HERE/'four.json').read_text())
assert digest(root/'lowres')==expect['early'] and digest(root/'bres')==expect['source']
report=json.loads((root/'old-verified.json').read_text())['hazel']
proof=four.pitch.replay.check(root,report,stats)
assert proof==json.loads((four.pitch.BRANCH/'verification.json').read_text())
(root/'branch-proof.json').write_text(json.dumps(proof,indent=2)+'\n')
print('ALL 19 INDEPENDENT RANK LAYERS AND OLD TABLE PASSED',flush=True)
cfg,_,bind,graph,rows=four.pitch.replay.base.data(root)
entry=bind.chain(cfg['roots'][:1],four.LOWER,four.pitch.UPPER)
assert entry==expect['entry']
c=four.pitch.Controller(graph,stats)
text,details=four.pitch.plan(c,root/'bres',stats,four.WORDS,four.EXTRA,four.LOWER)
assert sha256(text.encode()).hexdigest()==expect['flags_sha256']
details=json.loads(json.dumps(details))
assert all(details[k]==expect[k] for k in details), [(k,details[k],expect[k]) for k in details if details[k]!=expect[k]]
data=' '.join(map(str,c.active))+'\n'+text
flagfile=root/'full-flags.txt';flagfile.write_text(data)
print('INDEPENDENT FLAG INPUT AND HEIGHT GRAPH MATCH',flush=True)
keys=['flags','prefixes','pairs','ratios','bins','requests','boxes','visits','refused','cells']
receipt=root/'local-first-receipt.bin';receipt_json=root/'local-first-receipt.json'
meta=root/'local-first-meta.json'
pins={p.name:digest(p) for p in [binary,graph,rows,root/'bres',root/'lowres',flagfile]}
if meta.exists():
    md=json.loads(meta.read_text());assert md['pins']==pins
    assert md['receipt_sha']==digest(receipt) and md['receipt_json_sha']==digest(receipt_json)
    before=json.loads(receipt_json.read_text())
    assert all(before[k]==expect['strategy'][k]for k in keys)
else:
    env=dict(os.environ,LOCAL_FIRST_ONLY='1',LOCAL_WORKERS=os.environ.get('LOCAL_WORKERS','8'),LOCAL_FIRST_RECEIPT=str(receipt))
    env.pop('LOCAL_RESUME_FIRST',None)
    with flagfile.open() as f,(root/'local-first-native.log').open('w')as err,receipt_json.open('w')as out:
        subprocess.run([str(binary),str(graph),str(rows),str(root/'bres'),str(root/'lowres')],cwd=root,env=env,stdin=f,stdout=out,stderr=err,check=True)
    before=json.loads(receipt_json.read_text())
    assert all(before[k]==expect['strategy'][k]for k in keys)
    assert len(before['failed'])==before['refused'] and before['failed']==sorted(set(before['failed']))
    meta.write_text(json.dumps(dict(pins=pins,receipt_sha=digest(receipt),receipt_json_sha=digest(receipt_json)),indent=2)+'\n')
print('FULL PARALLEL INVERSE FIRST PASS MATCHED',flush=True)
env=dict(os.environ,LOCAL_RESUME_FIRST='1',LOCAL_FIRST_RECEIPT=str(receipt))
env.pop('LOCAL_FIRST_ONLY',None)
with flagfile.open()as f,(root/'local-later-native.log').open('w')as err,(root/'local-recomputed-raw.json').open('w')as out:
    subprocess.run([str(binary),str(graph),str(rows),str(root/'bres'),str(root/'lowres')],cwd=root,env=env,stdin=f,stdout=out,stderr=err,check=True)
route=json.loads((root/'local-recomputed-raw.json').read_text())
assert route['flags']==sum(details['landings'])+len(four.EXTRA)
result=four.compact(dict(source=proof['sha256'],early=digest(root/'lowres'),entry=entry,
          strategy=route,flags_sha256=sha256(text.encode()).hexdigest(),**details,
          lower=str(four.LOWER),upper=str(four.pitch.UPPER)))
(root/'four-recomputed.json').write_text(json.dumps(result,indent=2)+'\n')
assert json.loads(json.dumps(result))==expect
print('FULL FOUR-WORD INDEPENDENT REPLAY PASSED',flush=True)
