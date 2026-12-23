"""Smallest finite-memory containing languages for unions of safe backgrounds."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'2026-12-23-transfer-independent'))
from independent import *
import max_audit
def hull_bans(names,limit):
    gs=[graph(langs[n])[:2] for n in names]
    stack=[('',tuple(frozenset(L) for E,L in gs))]
    bans=[];nodes=0
    def suffix_legal(w):
      return any(admits(E,L,w) for E,L in gs)
    def advance(S,a):
      return tuple(frozenset(E[p][a] for p in T if a in E[p] and E[p][a] in L) for (E,L),T in zip(gs,S))
    while stack:
       w,S=stack.pop();nodes+=1
       if len(w)==limit:continue
       for a in '123':
         t=advance(S,a);u=w+a
         if any(t):stack.append((u,t));continue
         if suffix_legal(u[1:]):bans.append(u)
    assert len(set(bans))==len(bans) and set(bans)=={w[::-1] for w in bans}
    return sorted(bans),nodes
def guard_or_witness(bans,t):
    E,L,s=graph(bans)
    assert s and all('3' in w for w in bans)
    stack=[('','')];n=0
    while stack:
      l,r=stack.pop();n+=1
      a,b=box(l);c,d=box(r)
      if 3+b+d<t:continue
      if 3+a+c>t and admits(E,L,l[::-1]+'3'+r):
        return dict(safe=False,visited=n,left=l,right=r,lower=str(3+a+c),states=len(L))
      if len(l)+len(r)>64:raise RuntimeError((l,r))
      left=b-a>=d-c
      for k in '123':
        x,y=(l+k,r) if left else (l,r+k)
        if not any(w in x[::-1]+'3'+y for w in bans):stack.append((x,y))
    return dict(safe=True,visited=n,states=len(L))
def main():
    maxdata=json.loads((audit/'compare-short.json').read_text())
    out={}
    # exact minimal safe memory at cutoff 4.1 - 10^-5; also lower memory
    # witnesses above 4.1 itself where feasible.
    for label,names,first,last,result in [
      ('mix13cp35',('short13','cp35'),8,12,cp['cp35']),
      ('mix1317',('short13','short17'),8,10,maxdata['short17']['maximum'])]:
      rows={}
      for limit in range(first,last+1):
        bans,nodes=hull_bans(names,limit)
        q=guard_or_witness(bans,F('4.09999'));assert q['safe']==(limit==last)
        if not q['safe']:
          q['witness_41']=guard_or_witness(bans,F('4.1'))
        q['limit']=limit;q['bans']=len(bans);q['legal_words_visited']=nodes
        rows[str(limit)]=q
      E,L,s=graph(bans)
      hub=''
      for k in '2'*last:hub=E[hub][k]
      reached={hub};steps=0
      while reached!=L:
        reached|={p for p in L if any(t in reached for t in E[p].values())};steps+=1
      assert E[hub]['2']==hub and steps<=6
      inclusions={}
      for n in names:
        e,l,_=graph(langs[n]);assert not any(admits(e,l,w) for w in bans)
        admitted=[w for w in langs[n] if admits(E,L,w)]
        assert admitted
        inclusions[n]=admitted
      deletions={}
      for w in bans:
        if w>w[::-1]:continue
        q=guard_or_witness(sorted(set(bans)-{w,w[::-1]}),F('4.09999'))
        assert not q['safe']
        deletions[w]=q
      langs[label]=bans
      rows['safe']=dict(bans=bans,maximum=max_audit.verify(label,result),to_hub=steps,strict_witnesses=inclusions,single_orbit_deletion_witnesses=deletions)
      out[label]=rows
    E,L,_=graph(langs['mix1317'])
    assert not any(admits(E,L,w) for w in langs['mix13cp35'])
    E,L,_=graph(langs['mix13cp35'])
    witness=[w for w in langs['mix1317'] if admits(E,L,w)]
    assert witness
    out['mix1317_strictly_contained_in_mix13cp35']=witness
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
