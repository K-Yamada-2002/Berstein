"""Extract the physical B19 entry from the independently pinned release data."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
from direct_cert import source,interp
from format_chart import chart,box
base = Path(__file__).resolve().parent
entry=json.loads((base/'released-entry.json').read_text())
[(L,H,l,r,g,k,a,idx,b)] = entry['chain']
L,H=Q(L),Q(H)
assert (L,H)==(Q(entry['guard_floor']),Q(entry['upper']))
N,lo,_,_,_,calc,data,bits=source(Path(sys.argv[1]))
A,U,_,bins,_=calc(l,r,g)
k0=k-lo
assert bins==[k0] and idx==(g*281+k0)*32+a
assert bits(g,k0)[a:b+1]==[1]*(b-a+1)
assert interp(A[1],U[1],Q(a,32))<=L<=H<=interp(A[0],U[0],Q(b+1,32))
ch=data(l,r,g,k0,a,b)
ch['bits']=[a<=j<=b for j in range(32)]
print('''import B19Conditional
namespace Berstein.B19Guard
open Berstein.DirectChart Berstein.GuardTree Berstein.TernaryAnnulus.WideRoot''')
print('def releaseChart : Chart :=\n'+chart(ch))
print('def releaseEntry : WideGraft := ⟨⟨releaseChart, '+box((L,H))+'⟩, '+str(list(range(a,b+1)))+'⟩')
print('end Berstein.B19Guard')
