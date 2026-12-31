"""Reassemble complete disjoint ordinary receiver ranges, exact initial-row
prefixes and cold continuations, then independently verify supplemental
chains. Every still-unproved item remains in the final residual set.
"""
import importlib.util, json,sys,re
from pathlib import Path
from hashlib import sha256
spec=importlib.util.spec_from_file_location('ordinary','audit-pair.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def rows(path):
 v=[tuple(map(int,l.split()))for l in Path(path).read_text().splitlines()];assert len(v)==len(set(v));return v

def initial_prefix(name,a,b):
 p=Path(name+'.json');d=json.loads(p.read_text());assert d['original'][:2]==[a,b]
 log=Path(name+'.log').read_bytes();assert sha256(log).hexdigest()==d['log_sha256'];ls=log.decode('ascii').splitlines();assert not any(l.startswith('initial complete ')for l in ls)
 fail=[tuple(map(int,l.split()[2:]))for l in ls if l.startswith('initial fail ')];assert fail==sorted(fail) and len(fail)==len(set(fail))>0
 assert d['latest_completed_failure']==list(fail[-1]);cut=fail[-1][0];assert a<cut<b and d['complete_prefix']==[a,cut]
 S={v for v in m.flags if a<=v[0]<b};P={v for v in S if v[0]<cut};F={v for v in fail if v[0]<cut};assert set(fail)<=S and len(P)==d['selected'] and len(F)==d['initial_fail'] and len(S)-len(P)==d['remaining_selected']
 assert set(rows(name+'-pending.txt'))==F
 return d,F,cut

def span_prefix(name,a,b):
 d=json.load(open(name+'.json'));assert d['complete_prefix']==[a,b]
 lo,hi=d['original_range'];assert lo==a and a<b<hi
 log=Path(name+'.log').read_bytes();assert sha256(log).hexdigest()==d['log_sha256'];ls=log.decode('ascii').splitlines();assert not any(l.startswith('initial complete ')for l in ls)
 fail=[tuple(map(int,l.split()[2:]))for l in ls if l.startswith('initial fail ')];accept=[tuple(map(int,l.split()[2:]))for l in ls if l.startswith('bundle accept ')]
 assert max([r[0]for r in fail]+[r[0]for r in accept])==b
 P={v for v in m.flags if a<=v[0]<b};Q={v for v in fail if v[0]<b};assert len(Q)==sum(r[0]<b for r in fail) and Q<=P
 from collections import defaultdict
 by=defaultdict(set)
 for i,z,h,k,j in P:by[i,h,k,j].add(z)
 done=set()
 for i,h,k,j,l,r in accept:
  if i>=b:continue
  A={(i,z,h,k,j)for z in by[i,h,k,j]if l<=z<r};assert A and min(v[1]for v in A)==l and max(v[1]for v in A)==r-1 and done.isdisjoint(A);done.update(A)
 assert done.isdisjoint(Q)and done|Q==P and len(P)==d['selected'] and len(Q)==d['initial_fail'] and len(done)==d['accepted'];assert set(rows(name+'-pending.txt'))==Q
 return d,Q

def supp_noreuse(name,inputfile):
 F=rows(inputfile);assert F
 raw=Path(name+'.raw').read_bytes();log=Path(name+'.log').read_bytes();x=json.loads(raw);ls=log.decode('ascii').splitlines();assert x['jobs']==len(F) and x['ordinary_responses']==0
 firsts=[int(l.split()[2])for l in ls if l.startswith('starting stage ')];assert len(firsts)<=1;first=firsts[0]if firsts else 0;assert 0<=first<=7
 D=[tuple(map(int,l.split()[1:5]))for l in ls if l.startswith('defer ')];end=[tuple(map(int,l.split()[2:6:3]))for l in ls if l.startswith('end pass ')]
 assert end==[(j,r['remaining'])for j,r in enumerate(x['rounds'],first)];active=list(range(1,len(F)+1));k=0;stages=[]
 for j,r in enumerate(x['rounds'],first):
  assert r['tested']==len(active)>0 and 0<=r['remaining']<=len(active);batch=D[k:k+r['remaining']];k+=len(batch);assert all(p==j and v==0 and cost>=0 for p,i,v,cost in batch)
  A=[i for p,i,v,cost in batch];S=set(A);assert len(A)==len(S) and A==[i for i in active if i in S];stages.append([len(active),len(A)]);active=A
 assert k==len(D) and len(active)==x['remaining'];assert x['trials']==x['tasks']+x['empty']+x['reused'] and x['max_back']<=22
 assert Path(name+'.status').read_text().strip()==('0'if not active else '1')
 return dict(name=name,input=len(F),remaining=len(active),stages=stages,raw_sha256=sha256(raw).hexdigest(),log_sha256=sha256(log).hexdigest(),input_sha256=sha256(Path(inputfile).read_bytes()).hexdigest()),{F[i-1]for i in active}

def supp_prefix(name,inputfile):
 d=json.load(open(name+'.json'));F=rows(inputfile);raw=Path(name+'.raw').read_bytes();log=Path(name+'.log').read_bytes();ls=log.decode('ascii').splitlines();s=raw.decode('ascii')
 assert d['input']==len(F) and d['input_sha256']==sha256(Path(inputfile).read_bytes()).hexdigest() and d['raw_sha256']==sha256(raw).hexdigest() and d['log_sha256']==sha256(log).hexdigest()
 firsts=[int(l.split()[2])for l in ls if l.startswith('starting stage ')];assert len(firsts)<=1;first=firsts[0]if firsts else 0
 m0=re.match(r'^\{"jobs":(\d+),"rounds":\[',s);assert m0 and int(m0.group(1))==len(F)
 D0=[tuple(map(int,l.split()[1:5]))for l in ls if l.startswith('defer ')];E=[tuple(map(int,l.split()[2:6:3]))for l in ls if l.startswith('end pass ')];active=list(range(1,len(F)+1));pos=m0.end();stage=first;k=0;records=[];dec=json.JSONDecoder()
 while pos<len(s):
  try:o,end=dec.raw_decode(s,pos)
  except json.JSONDecodeError:break
  assert o['tested']==len(active)>0 and 0<=o['remaining']<=len(active) and E[stage-first]==(stage,o['remaining'])
  batch=D0[k:k+o['remaining']];k+=len(batch);assert all(p==stage and v==0 and cost>=0 for p,i,v,cost in batch);A=[i for p,i,v,cost in batch];S=set(A);assert len(A)==len(S) and A==[i for i in active if i in S];records.append({'stage':stage,'tested':len(active),'remaining':len(A)});active=A;stage+=1;pos=end
  if pos<len(s)and s[pos]==',':pos+=1
  else:break
 assert pos>=len(s)or s[pos]!=']';assert len(E)==len(records) and records==d['completed'];batch=D0[k:];assert all(p==stage and v==0 and cost>=0 for p,i,v,cost in batch);A=[i for p,i,v,cost in batch];S=set(A);assert len(S)==len(A) and A==[i for i in active if i in S]
 progress=[]
 for l in ls:
  if l.startswith(f'pass {stage} '):
   words=l.split();assert words[3]=='of' and int(words[4])==len(active);progress.append(int(words[2]))
 last=max([active.index(i)+1 for i in A]+progress+[0]);assert 0<=last<=len(active);left=[i for i in active if i in S or i in set(active[last:])]
 assert d['partial']=={'stage':stage,'processed_prefix':last,'deferred_in_prefix':len(A),'accepted':last-len(A),'remaining':len(left)} and d['resume_stage']==stage and d['remaining']==len(left)
 Q={F[i-1]for i in left};assert Q==set(rows(name+'-pending.txt'));return d,Q

D=json.load(open(sys.argv[1]));reports=[];pending_all=set();targets=0;covered_ranges=[]
for t in D['ranges']:
 i=t['index'];a,b,n=m.R[i];report={'index':i,'range':[a,b],'targets':n};covered_ranges.append((a,b));targets+=n
 if 'direct' in t:
  r,P=m.proof(t['direct'],a,b);report['ordinary']=r
 else:
  d,P,cut=initial_prefix(t['prefix'],a,b);parts=[];start=cut
  for part in t['spans']:
   assert part['lo']==start and part['lo']<part['hi']<=b
   if part.get('kind')=='prefix':r,Q=span_prefix(part['run'],part['lo'],part['hi'])
   else:
    r,Q=m.proof(part['run'],part['lo'],part['hi']);assert r['finished'] and not r['stages']
   assert P.isdisjoint(Q);P|=Q;parts.append(r);start=part['hi']
  assert start==b and d['selected']+sum(x['selected']for x in parts)==n;report['initial_prefix']=d;report['initial_spans']=parts
 report['ordinary_pending']=len(P)
 for retry in t.get('resume',[]):
  file=retry['input'];F=set(rows(file));assert F<=P and (retry.get('subset',False)or F==P)
  r,Q=m.proof(retry['run'],a,b,initial=F,start=retry['stage'],params_override=retry.get('params'));assert Q<=F;P.difference_update(F-Q);report.setdefault('resume',[]).append(r)
 # All no-reuse supplements may be split into disjoint subsets of the
 # current residual. No previous answers are assumed or used by them.
 for s in t.get('supp',[]):
  file=s['input'];F=set(rows(file));assert F<=P
  if s.get('kind')=='prefix':r,Q=supp_prefix(s['run'],file)
  else:r,Q=supp_noreuse(s['run'],file)
  assert Q<=F;P.difference_update(F-Q);report.setdefault('supp',[]).append(r)
 report['remaining']=len(P);assert pending_all.isdisjoint(P);pending_all|=P;reports.append(report)
covered_ranges.sort();assert all(x[1]<=y[0]for x,y in zip(covered_ranges,covered_ranges[1:]));full=covered_ranges==[tuple(r[:2])for r in m.R];assert not full or targets==1167207
Path('combined-pending.txt').write_text(''.join(' '.join(map(str,r))+'\n'for r in sorted(pending_all)))
print(json.dumps(dict(ranges=reports,full_partition=full,targets=targets,remaining=len(pending_all),closed=full and not pending_all),indent=2))
