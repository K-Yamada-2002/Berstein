"""Generate independent literal-DP checks of extremal masks, excluded
singletons, recurrent context lists, and nested old/new/Hazel languages.
Read scan results only for the proposed candidate masks; recompute all
necessary/monotonicity facts separately from those records.
"""
from pathlib import Path
import json,subprocess,os
from fractions import Fraction as F
Q=1<<60;t=F('4.31185');rows=list(map(json.loads,open('scan.jsonl')))
B=set(rows[0]['base'])
def canon(s):return min(s,s[::-1])
def align(bans):return sorted(w for w in bans if not any(z!=w and z in w for z in bans))
def ctx_all(u):return sorted({canon(a+w+b)for w in (u,u[::-1])for a in '123'for b in '123'})
def bans_for(u,c,mask):
 return align((B-{u,u[::-1]})|{w for i,z in enumerate(c)if not mask>>i&1 for w in(z,z[::-1])})
cases=[]
def add(name,bans,queries=None,expect=None,cap=None):
 cases.append(dict(name=name,bans=sorted(bans),queries=queries or [],expect=expect,cap=cap))
for r in (x for x in rows if x['type']=='end'):
 u=r['u'];c=r['ctx'];mask,=r['maxmasks'];assert r['safe']==2**mask.bit_count();assert r['unsafe']==len(c)-mask.bit_count();
 # All potential contexts tested directly, including the dropped ones.
 a=ctx_all(u);add('unrestricted-'+u,B-{u,u[::-1]},a,[int(w in c)for w in a])
 maxb=bans_for(u,c,mask)
 add('max-'+u,maxb,c, [int(bool(mask>>i&1))for i,w in enumerate(c)],'safe')
 for i,w in enumerate(c):
  if not mask>>i&1:add('singleton-'+u+'-'+str(i),bans_for(u,c,1<<i),[w],[1],'unsafe')
r187=next(r for r in rows if r['type']=='test' and r['u']=='211213112'and r['mask']==187)
r191=next(r for r in rows if r['type']=='test' and r['u']=='211213112'and r['mask']==191)
new=json.loads(Path('maximal255/safe-envelope-9-sym.json').read_text())['bans']
repo=Path(os.environ['BERSTEIN_REPO']);hazel=json.loads((repo/'research/2026-12-20-width/hazel.json').read_text())['bans']
# All new bans contain old Wave13 bans. Conversely new contains Hazel's entire
# 11-ban set as a subset of its restrictions, so only strict witnesses need testing.
assert hazel is not None
assert all(any(v in w for v in B) for w in new);assert set(hazel)<=set(new)
extra=sorted(set(new)-set(hazel));assert extra==['32112131123','32113121123']
compact=json.loads((repo/'research/2026-12-24-wave-excursions/receipts/compact-72.json').read_text())['bans']
add('strict-old',B,['211213112'],[0]);add('strict-new',new,['211213112']+extra,[1,0,0],'safe')
add('strict-hazel',hazel,extra,[1,1])
# Actual language inclusion compact72 ⊆ new iff every new forbidden word
# is absent from compact72. Conversely identify a compact72 forbidden word present in new.
add('compact72-in-new',compact,new,[0]*len(new))
add('new-in-compact72',new,compact,None)
add('mask187',r187['bans'],[], [],'safeB')
add('mask191',r191['bans'],[], [],'safeLow')
inp=''.join(f"{c['name']} {len(c['bans'])} {len(c['queries'])} 32 "+' '.join(c['bans']+c['queries'])+'\n' for c in cases)
Path('independent-input.txt').write_text(inp)
out=subprocess.run(['./independent'],input=inp,text=True,capture_output=True,check=True).stdout
assert len(out.splitlines())==len(cases)
for c,line in zip(cases,out.splitlines()):
 s,n,e,l,h,*q=line.split();n,e,l,h=map(int,(n,e,l,h));q=list(map(int,q));assert s==c['name']
 assert l<=h and n>0 and e>0
 if c['expect'] is not None:assert q==c['expect'],(s,q,c['expect'])
 if c['cap']=='safe':assert F(h,Q)<t
 if c['cap']=='unsafe':assert F(l,Q)>F('4.3118997824499431300111733')
 if c['cap']=='safeB':assert F(h,Q)<F('4.31005')
 if c['cap']=='safeLow':assert F(h,Q)<F('4.3113')
 if s=='new-in-compact72':assert 1 in q
 print(json.dumps(dict(case=s,vertices=n,edges=e,lower=str(F(l,Q)),upper=str(F(h,Q)),dec=[float(F(l,Q)),float(F(h,Q))],queries=dict(zip(c['queries'],q)),cap=c['cap'])))
