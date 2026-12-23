"""Choose a child actually cited by the retained geometry-8489 witness."""
from pathlib import Path
import struct,sys
from direct_cert import source
d,t,out=map(Path,sys.argv[1:])
n,_,pairs,ext,sides,_,_,_=source(d)
g=8489
raw=t.read_bytes()
def u(offset):return struct.unpack_from('<I',raw,offset)[0]
assert u(0)==0x3143474c and u(4)==g
bin=u(8)
assert u(12)>0
p,_,_,first,last,mask,_,_=struct.unpack_from('<IQQIIIII',raw,16)
l,r,_kind=pairs[p]
dst=sides[g//n][3][l][0]*n+sides[g%n][3][r][0]
assert dst!=g
B=bytearray((d/'adopted.bin').read_bytes())
for k in range(first,last+1):
    for j in range(32):
        idx=(dst*281+k)*32+j
        if mask>>j&1 and B[idx]==1:
            B[idx]=0
            out.write_bytes(B)
            print(f'parent={g} parent_bin={bin} child={dst} child_bin={k} type={j} erased={idx}')
            raise SystemExit
raise RuntimeError('no cited child')
