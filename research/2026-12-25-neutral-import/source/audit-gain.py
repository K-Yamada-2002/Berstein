"""Independent incremental obligation accounting, using only projected
initial masks and each imported fixed captured proof."""
import struct,json
from pathlib import Path
D=208
w={};p={}
for l in Path('initial-projected-masks.tsv').read_text().splitlines():
 r,a,b=l.split();r=int(r);a=int(a,16);b=int(b,16);assert b&a==b
 w[r]=a;p[r]=b
assert all(v>>D==0 for v in list(w.values())+list(p.values()))
data=Path('imports.bin').read_bytes();h=struct.unpack_from('<7I',data);assert h== (0x48475a31,77,419,208,16,8,616)
at=28;targets=0;new=0;zero=0;zero_targets=0;donor_atoms=0;strictnet=0
def mask(a,b):
 assert 0<=a<b<=D
 return ((1<<(b-a))-1)<<a
for j in range(h[-1]):
 r,nt,nd=struct.unpack_from('<3I',data,at);at+=12
 t=struct.unpack_from('<'+'I'*2*nt,data,at);at+=8*nt
 d=struct.unpack_from('<'+'I'*3*nd,data,at);at+=12*nd
 gain=0;cost=0;z=0
 for a,b in zip(t[::2],t[1::2]):
  v=mask(a,b);assert z&v==0 and v&w[r]==v and v&p[r]==0;z|=v
 gain=z.bit_count();p[r]|=z
 last=None
 for k,a,b in zip(d[::3],d[1::3],d[2::3]):
  if last is not None:assert k>last[0] or k==last[0] and a>last[1]
  last=k,b
  v=mask(a,b);cost+=(v&~w[k]).bit_count();w[k]|=v;donor_atoms+=b-a
 assert gain>0 and 2*cost<=gain
 if cost==0:zero+=1;zero_targets+=gain
 targets+=gain;new+=cost;strictnet+=gain-cost
assert at==len(data) and targets==4951 and new==369 and donor_atoms==31847
print(json.dumps(dict(blocks=h[-1],target_gain=targets,new_demand=new,net_missing_reduction=strictnet,zero_new_demand_blocks=zero,zero_new_demand_targets=zero_targets,donor_atoms=donor_atoms,projected_rows=len(w))))
