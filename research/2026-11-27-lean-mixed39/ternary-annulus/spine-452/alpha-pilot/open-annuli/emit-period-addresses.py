"""Generate only seed arms/addresses; Lean checks them against original bytes."""
import explore_guard as G
import hashlib,json,sys
from pathlib import Path
d=Path(sys.argv[3])
M=json.loads((d/'candidate.meta.json').read_bytes())
A=(d/'adopted.bin').read_bytes()
assert hashlib.sha256((d/'candidate.meta.json').read_bytes()).hexdigest()=='a95fb166338bf5e16679f1baeaf968ca199dad21a83e5441139b8f9b3c0ea102'
assert hashlib.sha256(A).hexdigest()=='d941b01198df9309b40c824ad67a9736825576cae3387e680b3769aa7243a644'
assert len(M['keys'])==30
P="311131312131"
heads=("121213321312131","131212331312131")
def w(s):return '['+', '.join(dict(zip('123',('one','two','three')))[c] for c in s)+']'
def arm(word,i,h):
    assert word.startswith(h)
    post=word[15:]
    end=P+post
    n=M['keys'][i][0]
    m=max(n,2)
    return f'⟨{w(h)},{w(post)},{i},{w(end[:-m])},{w(end[-m:])},{w(end[:-4])},{w(end[-4:])}⟩'
print('''import AnnulusScaleAddress
namespace Berstein.RightAnnulus
open Berstein.GuardTree
''')
for i,(l,r,g,b,t0,t1) in enumerate(G.base[36:81]):
    k=b+140
    off=(g*281+k)*32
    ts=[t for t in range(t0,t1+1) if A[off+t]]
    assert all(t0<=t<=t1 for t in ts) and ts[0]==t0 and ts[-1]==t1
    print(f'def seed{i} : SeedPair := ⟨{arm(l,g//30,heads[0])},\n  {arm(r,g%30,heads[1])},\n  {g},{b},{k},{t0-1}/32,{t1+1}/32,{ts}⟩')
print('def periodSeeds : List SeedPair := ['+', '.join(f'seed{i}' for i in range(45))+']')
print('end Berstein.RightAnnulus')
