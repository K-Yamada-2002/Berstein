"""Independent raw-forbidden-word, first-digit gap audit; no Chart states."""
from pathlib import Path
from fractions import Fraction as F
import json
cfg=json.loads(Path('research/2026-12-23-wave-conditioned/hazel-config.json').read_text())
B=cfg['bans'];L='211311';R='2213';Q=1<<40
assert all(x not in L and x not in R for x in B)
# Use raw lexicographic extrema, verifying an infinite periodic greedy tail.
# A chosen legal digit can be followed by the greedy path itself, as its
# finite context/parity repeats; larger/smaller legal alternatives did not
# occur at any greedy choice.
def endpoint(prefix,low):
 ctx=prefix[-(max(map(len,B))-1):];period_seen={};word='';parity=0
 while (ctx,parity)not in period_seen:
  period_seen[ctx,parity]=len(word)
  order='321'if low^bool(parity)else'123'
  choices=[d for d in order if all(b not in ctx+d for b in B)]
  assert choices
  d=choices[0];word+=d;ctx=(ctx+d)[-(max(map(len,B))-1):];parity^=1
 pos=period_seen[ctx,parity];tail=word[:pos]+word[pos:]*100
 return tail[:100],word[:pos],word[pos:]
def apply(w,a,b):
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
lo,stem0,cycle0=endpoint(L,True);hi,stem1,cycle1=endpoint(L,False)
m0,m1=apply(lo,F(0),F(1));M0,M1=apply(hi,F(0),F(1))
rx=F(23,41);rho=F(121671405547,Q)
def norm(z,m,M):return (z-m)/(M-m)*(1+rx*M)/(1+rx*z)
bands=[]
for d in'123':
 if any(b in L+d for b in B):continue
 cl,_,_=endpoint(L+d,True);ch,_,_=endpoint(L+d,False)
 ca,cb=apply(cl,F(0),F(1));Ca,Cb=apply(ch,F(0),F(1))
 a,b=apply(d,ca,Cb)
 x=max(F(0),norm(a,m1,M1));y=min(F(1),norm(b,m0,M0))
 bands.append((x/(1+rho),(y+rho)/(1+rho),d))
bands.sort()
out=[]
for a,b,d in bands:
 out.append(dict(digit=d,lo=str(a),hi=str(b)))
for atom in (70,71):
 t=F(16*atom+1,16*128);eps=F(1,2**20)
 assert all(b<t-eps or t+eps<a for a,b,d in bands)
print(json.dumps(dict(extremal_stems=[stem0,stem1],extremal_periods=[cycle0,cycle1],bands=out),indent=2))
