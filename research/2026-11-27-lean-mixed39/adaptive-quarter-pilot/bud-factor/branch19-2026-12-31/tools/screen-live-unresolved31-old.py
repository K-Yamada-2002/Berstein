from pathlib import Path as P
import importlib.util,sys,json
spec=importlib.util.spec_from_file_location('graft',P('graft-rank6-31.py'))
g=importlib.util.module_from_spec(spec);sys.modules['graft']=g;spec.loader.exec_module(g)
Q=1<<40
p=P('../lean-current/repair')
g.bank={}
for l in P('protected-bank.txt').open():
    i,z,n,*a=l.split();g.bank[int(i),int(z)]={(int(a[2*j]),a[2*j+1]) for j in range(int(n))}
groups={}
for i in (11,13,14):
    base=p/f'rank{i}.orig-unresolved'
    groups[f'rank{i}']=[(P(str(base)+'.trace'),set(map(int,P(str(base)+'.plus7.unprotected-rows').read_text().split())))]
groups['ordinary']=[(p/(n+'.unresolved.trace'),set(map(int,(p/(n+'.unresolved.ids')).read_text().split())))for n in ('ordinary-305000-325000','ordinary-385000-405000')]
def chunks(f):
    r=None;ls=[]
    for l in f.open():
        if l.startswith('R '):
            if r is not None:yield r,ls
            r=int(l.split()[1]);ls=[]
        else:ls.append(l.strip())
    if r is not None:yield r,ls
res=[]
for group,fs in groups.items():
    ready={}
    requests=[];stats={'dropped':0,'grafts':0}
    for f,ids in fs:
        for rid,lines in chunks(f):
            if rid not in ids:continue
            node,end=g.parse(lines);assert end==len(lines)
            assert all(a%Q==0 and b%Q==0 for a,b in node.need)
            deleted={z for z,side,s,o,w in g.flagrows[rid]if s==0 and not w}
            orig={z for a,b in node.need for z in range(a//Q,b//Q)}
            need=[(z*Q,(z+1)*Q)for z in sorted(orig-deleted)]
            rq=[];st={'dropped':0,'grafts':0}
            t=g.render(rid,node,need,1,1,rq,{},st)
            result=dict(group=group,id=rid,deleted_in_target=sorted(deleted&orig),live_grafts_remaining=len(rq),dropped_donors=st['dropped'])
            res.append(result)
            if not rq:ready[rid]=t
            print(result,flush=True)
    if ready:
        P(f'{group}-repair-live31-old.success.ids').write_text(''.join(f'{rid}\n'for rid in sorted(ready)))
        P(f'{group}-repair-live31-old.trace').write_text(''.join(f'R {rid}\n'+'\n'.join(ready[rid])+'\n'for rid in sorted(ready)))
    print(group,'complete live traces',len(ready))
P('screen-live-unresolved31-old.json').write_text(json.dumps(res,indent=2)+'\n')
