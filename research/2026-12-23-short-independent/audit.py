"""Independent check of PR #106's X/A/B claims.
No imports from the source repository. Inputs: the three committed
polynomial vectors and an optionally available #105 short13 list.
"""
from pathlib import Path
import os,json
from hashlib import sha256
from common import *
import max_audit
import dim_audit
HERE=Path(__file__).resolve().parent
R=Path(os.environ.get("BERSTEIN_ROOT",HERE.parents[1]))
source=Path(os.environ.get("SHORT106_INPUT", R/"research/2026-12-23-short"))
# PR #105 db6a386..., dim-short.json, short13. Keep the complete input
# literal so this audit remains independently replayable on #106 even
# when #105 has not yet been merged.
short13="1123121 1213211 131 21213212 21231212 21231213 21322 21323 22312 2313 31213212 3132 32312".split()
p=R/"research/2026-12-21-transfer-audit/dim-short.json"
if p.is_file():assert json.loads(p.read_text())['short13']['bans']==short13
def revclose(b):return sorted(set(b)|{x[::-1] for x in b})
F0=revclose(["131","2313","21322","21323"]); U="123121"
langs=dict(X=revclose(F0+[U]),A=revclose(F0+["1"+U,"2"+U]),
           B=revclose(F0+["1"+U,U+"2",U+"3"]),short13=short13,
           cp33=json.loads((R/"research/2026-12-20-width/maxima.json").read_text())['cp33']['bans'])
max_audit.langs=langs
def guard_word(w,index=None):
  vals=[3+box(w[:i][::-1])[0]+box(w[i+1:])[0] for i,d in enumerate(w) if d=='3' and (index is None or index==i)]
  ans=max(vals);assert ans>F(41,10);return str(ans)
def legal_full(w,b):return not any(a in '2'*8+w+'2'*8 for a in b)
def classify():
  X,A,B=[set(langs[n]) for n in ('X','A','B')]
  forced={w:guard_word(w) for w in F0}
  assert legal_full('2112312',X)
  assert '2112312'[-5:]==U[:5]
  assert '2112312'[-6:]==('1'+U)[:6]
  splice=guard_word('21123121',4)
  conflicts={}
  for x,y in [('13212312','2'),('22212312','3')]:
    assert legal_full(x,X)
    assert x[-6:]==('2'+U)[:6] and ('2'+U)[-6:]==(U+y)[:6]
    w=x+'1'+y;conflicts[w]=guard_word(w,len(w)-5)
  assert legal_full('1231231212',A) and not legal_full('1231231212',B)
  assert legal_full('21231211',B) and not legal_full('21231211',A)
  period='2112312312113';w=period*9
  assert not any(x in w for x in A)
  assert '2112312' in w and U in w
  v=[(3+box(w[:i][::-1])[0]+box(w[i+1:])[0],3+box(w[:i][::-1])[1]+box(w[i+1:])[1]) for i in range(4*len(period),5*len(period)) if w[i]=='3']
  a,b=max(x for x,y in v),max(y for x,y in v)
  assert F("4.08019193")<a<=b<F("4.08019194")
  return dict(forced=forced,splice=splice,conflicts=conflicts,period=period,period_bounds=[str(a),str(b)])
def main():
  target=dict(stems=['1223111','2113231'],period=['323111','113231'],algebraic=[609,-31,26,110])
  out={'classification':classify()}
  for n,b in langs.items():
    E,live,strong=graph(b)
    assert strong
    hub=''
    for k in '2'*max(map(len,b)):hub=E[hub][k]
    assert hub in live and E[hub]['2']==hub
    reached={hub};distance=0
    while reached!=live:
        reached|={p for p in live if any(t in reached for t in E[p].values())};distance+=1
    out[n]=dict(bans=len(b),length=max(map(len,b)),states=len(live),to_hub=distance,
      admitted_foreign_bans={m:[w for w in bb if admits(E,live,w)] for m,bb in langs.items() if m!=n})
    if n not in ('X','A','B'):continue
    out[n]['maximum']=max_audit.verify(n,target)
    pn={'X':'base','A':'left','B':'right'}[n]
    data=(source/(pn+'.poly')).read_bytes()
    vec=[list(map(int,l.split())) for l in data.decode().splitlines()]
    s=F({'X':'0.649110741755','A':'0.649535624842','B':'0.650277769704'}[n])
    out[n]['dim']={'lower':str(s),'upper':str(s+F(1,10**12)),
      'lower_margin_times_10_22':dim_audit.verify(b,vec,s,True),
      'upper_margin_times_10_22':dim_audit.verify(b,vec,s+F(1,10**12),False),
      'input_sha256':sha256(data).hexdigest()}
  for n in ('A','B'):
    assert not out[n]['admitted_foreign_bans']['short13']
    assert out['short13']['admitted_foreign_bans'][n]
  assert not out['B']['admitted_foreign_bans']['cp33'] and out['cp33']['admitted_foreign_bans']['B']
  print(json.dumps(out,indent=2))
if __name__=='__main__':main()
