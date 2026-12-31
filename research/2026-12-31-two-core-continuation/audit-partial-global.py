"""Audit immutable partial receipts of a frozen whole-active-set pass.
Unlike final-global-report, this never advances the stage. It emits exact
independent suffix ranges for a cold resume using the SAME input file."""
from hashlib import sha256
from pathlib import Path
import json,sys
inputfile,stage,alloc=sys.argv[1:4]
stage=int(stage);F=Path(inputfile).read_bytes().splitlines()
assert F and len(F)==len(set(F));digest=sha256(Path(inputfile).read_bytes()).hexdigest()
bounds=json.loads(Path(alloc).read_text())
assert bounds[0][0]==0 and bounds[-1][1]==len(F)
assert all(x[1]==y[0]for x,y in zip(bounds,bounds[1:]))
names=sys.argv[4:];assert len(names)==len(bounds)
records=[];defer=set();unprocessed=[]
for name,(a,b) in zip(names,bounds):
    raw=Path(name+'.raw').read_bytes();log=Path(name+'.log').read_bytes();lines=log.decode('ascii').splitlines();lines=lines if log.endswith(b'\n')else lines[:-1]
    S=[tuple(map(int,l.split()[1:]))for l in lines if l.startswith('slice ')and l.split()[1].isdigit()]
    assert S==[(stage,a,b,len(F))]
    D=[tuple(map(int,l.split()[1:5]))for l in lines if l.startswith('defer ')]
    assert all(s==stage and a<i<=b and v==0 and cost>=0 for s,i,v,cost in D)
    ds=[i for s,i,v,cost in D];assert ds==sorted(set(ds));assert not defer.intersection(ds)
    defer.update(ds)
    P=[]
    for l in lines:
        if l.startswith(f'pass {stage} '):
            q=l.split();assert q[3]=='of' and int(q[4])==len(F);P.append(int(q[2]))
    complete=(lines[-1]=='slice complete' and Path(name+'.status').exists() and Path(name+'.status').read_text().strip()=='0')
    if complete:
        x=json.loads(raw)
        assert x['jobs']==len(F) and len(x['rounds'])==1
        assert x['rounds'][0]['tested']==b-a and x['remaining']==x['rounds'][0]['remaining']==len(ds)
        assert x['trials']==x['tasks']+x['empty']+x['reused'] and x['max_back']<=22
        E=[tuple(map(int,l.split()[2:6:3]))for l in lines if l.startswith('end pass ')]
        assert E==[(stage,len(ds))]
        last=b
    else:
        assert 'slice complete' not in lines
        last=a+max([i-a for i in ds]+P+[0])
        assert a<=last<=b
        if last<b:unprocessed.append([last,b])
    records.append(dict(run=name,original_range=[a,b],processed_range=[a,last],complete=complete,
                        deferred=len(ds),raw_sha256=sha256(raw).hexdigest(),log_sha256=sha256(log).hexdigest()))
tested=sum(r['processed_range'][1]-r['processed_range'][0]for r in records)
assert tested+sum(b-a for a,b in unprocessed)==len(F)
print(json.dumps(dict(stage=stage,stage_advanced=False,input=len(F),input_sha256=digest,
                      tested=tested,accepted=tested-len(defer),deferred=len(defer),
                      unprocessed=len(F)-tested,resume_ranges=unprocessed,slices=records),indent=2))
