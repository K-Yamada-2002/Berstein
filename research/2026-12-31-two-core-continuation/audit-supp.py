"""Exact ordered target audit of a completed no-reuse pair supplement."""
from pathlib import Path
from hashlib import sha256
import json,sys
name,inputfile=sys.argv[1:3]
F=[tuple(map(int,l.split()))for l in Path(inputfile).read_text().splitlines()];assert len(F)==len(set(F))>0
raw=Path(name+'.raw').read_bytes();log=Path(name+'.log').read_bytes();r=json.loads(raw);ls=log.decode('ascii').splitlines()
assert r['jobs']==len(F) and r['ordinary_responses']==0
firsts=[int(l.split()[2])for l in ls if l.startswith('starting stage ')];assert len(firsts)<=1;first=firsts[0]if firsts else 0;assert 0<=first<=7
D=[tuple(map(int,l.split()[1:5]))for l in ls if l.startswith('defer ')];end=[tuple(map(int,l.split()[2:6:3]))for l in ls if l.startswith('end pass ')]
assert end==[(j,st['remaining'])for j,st in enumerate(r['rounds'],first)]
active=list(range(1,len(F)+1));k=0;stages=[]
for j,st in enumerate(r['rounds'],first):
 assert st['tested']==len(active)>0 and 0<=st['remaining']<=len(active)
 batch=D[k:k+st['remaining']];k+=len(batch)
 assert all(p==j and v==0 and work>=0 for p,i,v,work in batch)
 actual=[i for p,i,v,work in batch];S=set(actual);assert len(S)==len(actual) and actual==[i for i in active if i in S]
 stages.append({'stage':j,'input':len(active),'remaining':len(actual),'accepted':len(active)-len(actual)});active=actual
assert k==len(D) and len(active)==r['remaining']
assert r['trials']==r['tasks']+r['empty']+r['reused'] and r['covered']<=r['tasks'] and r['max_back']<=22
assert r['rewind_passed']<=r['rewind_trials'] and r['center_covers']<=r['center_tests']
status=Path(name+'.status').read_text().strip();assert status==('0'if not active else '1')
remaining=[F[i-1]for i in active];Path(name+'-pending.txt').write_text(''.join(' '.join(map(str,v))+'\n'for v in remaining))
print(json.dumps({'run':name,'input':len(F),'stages':stages,'remaining':len(remaining),'no_prior_responses':True,'input_sha256':sha256(Path(inputfile).read_bytes()).hexdigest(),'raw_sha256':sha256(raw).hexdigest(),'log_sha256':sha256(log).hexdigest()},indent=2))
