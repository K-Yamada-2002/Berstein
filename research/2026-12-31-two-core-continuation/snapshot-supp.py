"""Freeze an interrupted supplement, retaining only completed stage
receipts and the explicitly proven processed prefix of the current pass.
No unlogged later result is assumed. Intended for exact no-reuse runs.
"""
from pathlib import Path
from hashlib import sha256
import json,re,sys
name,inputfile,dest=sys.argv[1:4];F=[tuple(map(int,l.split()))for l in Path(inputfile).read_text().splitlines()];assert len(F)==len(set(F))>0
raw=Path(name+'.raw').read_bytes();log=Path(name+'.log').read_bytes();ls=log.decode('ascii').splitlines();s=raw.decode('ascii');assert not any('pair complete' in l for l in ls)
firsts=[int(l.split()[2])for l in ls if l.startswith('starting stage ')];assert len(firsts)<=1;first=firsts[0]if firsts else 0
m=re.match(r'^\{"jobs":(\d+),"rounds":\[',s);assert m and int(m.group(1))==len(F),'need complete initial header'
D=[tuple(map(int,l.split()[1:5]))for l in ls if l.startswith('defer ')];E=[tuple(map(int,l.split()[2:6:3]))for l in ls if l.startswith('end pass ')];active=list(range(1,len(F)+1));pos=m.end();stage=first;k=0;records=[];dec=json.JSONDecoder()
while pos<len(s):
 try:o,end=dec.raw_decode(s,pos)
 except json.JSONDecodeError:break
 assert o['tested']==len(active)>0 and 0<=o['remaining']<=len(active);assert E[stage-first]==(stage,o['remaining'])
 batch=D[k:k+o['remaining']];k+=len(batch);assert all(p==stage and v==0 and cost>=0 for p,i,v,cost in batch);A=[i for p,i,v,cost in batch];S=set(A);assert len(A)==len(S) and A==[i for i in active if i in S]
 records.append({'stage':stage,'tested':len(active),'remaining':len(A)});active=A;stage+=1;pos=end
 if pos<len(s)and s[pos]==',':pos+=1
 else:break
assert pos>=len(s)or s[pos]!=']','complete report, use audit-supp.py'
assert len(E)==len(records);batch=D[k:];assert all(p==stage and v==0 and cost>=0 for p,i,v,cost in batch);A=[i for p,i,v,cost in batch];S=set(A);assert len(S)==len(A) and A==[i for i in active if i in S]
progress=[tuple(map(int,l.split()[1:4:2]))for l in ls if l.startswith('pass ') and l.split()[1]==str(stage)] if False else []
# "pass j tested of size pending count ...": emitted after tested item.
for l in ls:
 if l.startswith(f'pass {stage} '):
  words=l.split();assert words[3]=='of' and int(words[4])==len(active);progress.append(int(words[2]))
last=max([active.index(i)+1 for i in A]+progress+[0]);assert 0<=last<=len(active) and all(i in set(active[:last])for i in A)
left=[i for i in active if i in S or i in set(active[last:])];partial={'stage':stage,'processed_prefix':last,'deferred_in_prefix':len(A),'accepted':last-len(A),'remaining':len(left)}
Path(dest+'.raw').write_bytes(raw);Path(dest+'.log').write_bytes(log);Path(dest+'-pending.txt').write_text(''.join(' '.join(map(str,F[i-1]))+'\n'for i in left));record={'run':name,'input':len(F),'completed':records,'partial':partial,'remaining':len(left),'resume_stage':stage,'input_sha256':sha256(Path(inputfile).read_bytes()).hexdigest(),'raw_sha256':sha256(raw).hexdigest(),'log_sha256':sha256(log).hexdigest()};Path(dest+'.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
