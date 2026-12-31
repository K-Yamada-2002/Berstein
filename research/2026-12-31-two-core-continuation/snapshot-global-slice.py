"""Freeze the proven processed prefix of an interrupted same-stage slice.
Retry the suffix with the exact SAME full active list and stage. Do not
credit any result after the last explicit complete defer/progress record.
"""
from pathlib import Path
from hashlib import sha256
import json,sys
name,inputfile,dest=sys.argv[1:4];F=Path(inputfile).read_bytes().splitlines();assert len(F)==len(set(F))>0
log=Path(name+'.log').read_bytes();raw=Path(name+'.raw').read_bytes();ls=log.decode('ascii').splitlines();ls=ls if log.endswith(b'\n')else ls[:-1];S=[tuple(map(int,l.split()[1:]))for l in ls if l.startswith('slice ')and l.split()[1].isdigit()];assert len(S)==1;stage,lo,hi,n=S[0];assert n==len(F)and 0<=lo<hi<=n and 'slice complete'not in ls
D=[tuple(map(int,l.split()[1:5]))for l in ls if l.startswith('defer ')];assert all(p==stage and lo<i<=hi and v==0 and cost>=0 for p,i,v,cost in D);A=[i for p,i,v,cost in D];assert A==sorted(set(A));P=[]
for l in ls:
 if l.startswith(f'pass {stage} '):
  q=l.split();assert q[3]=='of' and int(q[4])==n;P.append(int(q[2]))
last=max([i-lo for i in A]+P+[0]);assert 0<last<=hi-lo
record={'run':name,'stage':stage,'original_range':[lo,hi],'range':[lo,lo+last],'tested':last,'remaining':len(A),'unprocessed_range':[lo+last,hi],'input_sha256':sha256(Path(inputfile).read_bytes()).hexdigest(),'raw_sha256':sha256(raw).hexdigest(),'log_sha256':sha256(log).hexdigest(),'ordinary_responses':None}
Path(dest+'.log').write_bytes(log);Path(dest+'.raw').write_bytes(raw);Path(dest+'.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
