"""A candidate local box that passed must be rejected when all donors are removed."""
from certify import Graph,Table,prove
import sys
G=Graph(sys.argv[1]);T=Table(sys.argv[2],G)
k=(0,0,0,0,5,0)
assert T.data[T.idx(*k)] and prove(G,T,k)[0]
T.data=bytearray(len(T.data))
ok,n,left=prove(G,T,k)
assert not ok and left>0
print('removed child table rejected',n,left)
