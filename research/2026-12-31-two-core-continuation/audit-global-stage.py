"""Verify all disjoint slices of one global frozen open-list pass. The
active file is the entire unproved set (the caller binds it to prior
proofs). Each slice program loads exactly this file before level().
"""
from pathlib import Path
from hashlib import sha256
import json,sys
activefile,stage,out=sys.argv[1:4];stage=int(stage);names=sys.argv[4:];F=[tuple(map(int,l.split()))for l in Path(activefile).read_text().splitlines()];assert len(F)==len(set(F))>0
all_def=[];bounds=[];R=[]
for name in names:
 if name.startswith('prefix:'):
  name=name.split(':',1)[1];d=json.load(open(name+'.json'));log=Path(name+'.log').read_bytes();raw=Path(name+'.raw').read_bytes();ls=log.decode('ascii').splitlines();ls=ls if log.endswith(b'\n')else ls[:-1];S=[tuple(map(int,l.split()[1:]))for l in ls if l.startswith('slice ')and l.split()[1].isdigit()];assert len(S)==1;st,lo,hi,n=S[0];assert st==stage==d['stage'] and n==len(F) and d['original_range']==[lo,hi] and 'slice complete'not in ls
  D=[tuple(map(int,l.split()[1:5]))for l in ls if l.startswith('defer ')];assert all(p==stage and lo<i<=hi and v==0 and cost>=0 for p,i,v,cost in D);A=[i for p,i,v,cost in D];assert A==sorted(set(A));P=[]
  for l in ls:
   if l.startswith(f'pass {stage} '):
    q=l.split();assert q[3]=='of' and int(q[4])==n;P.append(int(q[2]))
  last=max([i-lo for i in A]+P+[0]);assert 0<last<=hi-lo and d['range']==[lo,lo+last] and d['tested']==last and d['remaining']==len(A) and d['input_sha256']==sha256(Path(activefile).read_bytes()).hexdigest() and d['raw_sha256']==sha256(raw).hexdigest()and d['log_sha256']==sha256(log).hexdigest();bounds.append((lo,lo+last));all_def.extend(A);R.append(dict(d,run=name));continue
 raw=Path(name+'.raw').read_bytes();log=Path(name+'.log').read_bytes();ls=log.decode('ascii').splitlines();ls=ls if log.endswith(b'\n')else ls[:-1];x=json.loads(raw);S=[tuple(map(int,l.split()[1:]))for l in ls if l.startswith('slice ') and l.split()[1].isdigit()];assert len(S)==1 and S[0][0]==stage and S[0][3]==len(F);_,a,b,_=S[0];assert 0<=a<b<=len(F);bounds.append((a,b));assert x['jobs']==len(F) and len(x['rounds'])==1 and x['rounds'][0]['tested']==b-a
 D=[tuple(map(int,l.split()[1:5]))for l in ls if l.startswith('defer ')];assert len(D)==x['remaining']==x['rounds'][0]['remaining'];assert all(p==stage and a<i<=b and v==0 and cost>=0 for p,i,v,cost in D);active=[i for p,i,v,cost in D];assert active==sorted(set(active));all_def.extend(active)
 E=[tuple(map(int,l.split()[2:6:3]))for l in ls if l.startswith('end pass ')];assert E==[(stage,len(D))] and ls[-1]=='slice complete' and Path(name+'.status').read_text().strip()=='0'
 assert x['trials']==x['tasks']+x['empty']+x['reused'] and x['max_back']<=22;R.append({'run':name,'range':[a,b],'tested':b-a,'remaining':len(D),'ordinary_responses':x['ordinary_responses'],'raw_sha256':sha256(raw).hexdigest(),'log_sha256':sha256(log).hexdigest()})
bounds.sort();assert bounds[0][0]==0 and bounds[-1][1]==len(F)and all(x[1]==y[0]for x,y in zip(bounds,bounds[1:]));assert len(all_def)==len(set(all_def));remaining=[F[i-1]for i in sorted(all_def)];Path(out).write_text(''.join(' '.join(map(str,v))+'\n'for v in remaining))
print(json.dumps({'stage':stage,'input':len(F),'slices':R,'remaining':len(remaining),'input_sha256':sha256(Path(activefile).read_bytes()).hexdigest(),'output_sha256':sha256(Path(out).read_bytes()).hexdigest()},indent=2))
