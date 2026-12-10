"""Generate the 93 physical roots on the original length-four table."""
import contextlib,io,json,re,runpy,sys
from fractions import Fraction as Q
from pathlib import Path
from format_chart import chart,box
from hashlib import sha256
data,proposer,source1,source2=map(Path,sys.argv[1:])
assert sha256((data/'adopted.bin').read_bytes()).hexdigest()=='d941b01198df9309b40c824ad67a9736825576cae3387e680b3769aa7243a644'
sys.argv=[str(proposer),str(data)]
with contextlib.redirect_stdout(io.StringIO()): A=runpy.run_path(str(proposer))
D=(data/'adopted.bin').read_bytes()
cases=[]
for path,casesize in ((source1,36),(source2,57)):
    a=json.loads(re.search(r'const inputs=(\[.*?\]);',path.read_text(),re.S)[1])
    assert len(a)==casesize
    cases.extend(a)
print('''import FixedExceptionRoots
namespace Berstein.RightFixedEntries
open Berstein.DirectChart Berstein.GuardTree Berstein.TernaryAnnulus.WideRoot
''')
def arm(w,i):
    par,shape,raw,rows=A['inputSides'][i]
    assert par==len(w)%2
    assert w.endswith(A['descs'][i][0])
    _,_,c,d=A['matrix'](w)
    assert shape[0]<=Q(c,d)<=shape[1]
    return shape,*[raw[k] for k in rows[0][-2:]]
def ceiling(q):
    a=q*10**40
    return Q(-((-a.numerator)//a.denominator),10**40)
prior=Q('4.52074679392250')
for i,(u,v,g,k,a,b) in enumerate(cases):
    L,x,y=arm(u,g//30)
    R,z,w=arm(v,g%30)
    t0,t1=(a-1,b) if a else (0,31)
    cut=Q(51,50)**k,Q(51,50)**(k+1)
    off=(g*281+k+140)*32
    ts=[j for j in range(a,b+1) if D[off+j]]
    assert ts and ts[0]==a and ts[-1]==b
    payload=dict(l=u,r=v,boxes=[x,y,z,w],shape=[L,R],g=g,bin=k,cut=cut,
                 types=[t0,t1],bits=[t0<=j<=t1 for j in range(32)])
    def val(w,t):
        a,b,c,d=A['matrix'](w)
        return (a*t+b)/(c*t+d)
    def rng(w,x):
        return sorted(val(w,t) for t in x)
    atom0,atom1=Q(t0,32),Q(t1+1,32)
    u0,u1=rng(u,x),rng(u,y)
    v0,v1=rng(v,z),rng(v,w)
    lo0=3+ (u0[1]+v0[1])*(1-atom0)+(u1[1]+v1[1])*atom0
    hi0=3+ (u0[0]+v0[0])*(1-atom1)+(u1[0]+v1[0])*atom1
    low,high=ceiling(lo0),-ceiling(-hi0)
    assert low<=prior<=high, (i,float(low-prior),float(high-prior))
    prior=high
    print(f'def chart{i} : Chart :=\n{chart(payload)}')
    print(f'def root{i} : WideGraft := ⟨⟨chart{i}, {box((low,high))}⟩, {ts}⟩')
print('def exactSpan : QBounds := ⟨1808298717569/400000000000,22603971129460006888483/5000000000000000000000⟩')
print('def allRoots : List WideGraft := ['+', '.join(f'root{i}' for i in range(len(cases)))+']')
print('end Berstein.RightFixedEntries')
assert prior>=Q('4.5207942258920013776966')
