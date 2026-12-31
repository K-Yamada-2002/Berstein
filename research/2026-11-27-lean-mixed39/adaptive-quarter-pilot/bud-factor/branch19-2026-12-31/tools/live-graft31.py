from pathlib import Path as P
import importlib.util,sys
spec=importlib.util.spec_from_file_location('graft',P('graft-rank6-31.py'))
g=importlib.util.module_from_spec(spec);sys.modules['graft']=g;spec.loader.exec_module(g)
Q=1<<40
rid=1116484;node=g.get_trace(rid)
assert all(a%Q==0 and b%Q==0 for a,b in node.need)
deleted={z for z,side,s,o,mark in g.flagrows[rid] if s==0 and not mark}
need=[(z*Q,(z+1)*Q)for a,b in node.need for z in range(a//Q,b//Q) if z not in deleted]
req=[];stats={'dropped':0,'grafts':0}
t=g.render(rid,node,need,1,1,req,{},stats)
print('root original',node.need,'deleted',sorted(deleted),'live atom targets',[(a//Q,b//Q)for a,b in need],stats)
if req:
 print('unresolved live requests',req)
 raise SystemExit(2)
P('rank06-repair-live31.trace').write_text(f'R {rid}\n'+'\n'.join(t)+'\n')
P('rank06-repair-live31.success.ids').write_text(f'{rid}\n')
print('live graft complete; untrusted trace only')
