from pathlib import Path as P
import importlib.util,sys
spec=importlib.util.spec_from_file_location('graft',P('graft-rank6-31.py'))
g=importlib.util.module_from_spec(spec);sys.modules['graft']=g;spec.loader.exec_module(g)
Q=1<<40
group=sys.argv[1];S=int(sys.argv[2]);F=int(sys.argv[3]);mode=sys.argv[4]
p=P('../lean-current/repair')
if group=='rank13':wanted={272309};files=[p/'rank13.orig-unresolved.trace']
else:
    assert group=='ordinary'
    wanted={1095431,1095540,1097472,1097473}
    files=[p/'ordinary-305000-325000.unresolved.trace',p/'ordinary-385000-405000.unresolved.trace']
def chunks(f):
    r=None;ls=[]
    for l in f.open():
        if l.startswith('R '):
            if r is not None:yield r,ls
            r=int(l.split()[1]);ls=[]
        else:ls.append(l.strip())
    if r is not None:yield r,ls
base=P(f'graft-{group}-S{S}-F{F}')
resolved={}
if mode=='finish':
    for l in P(str(base)+'.local.trace').read_text().splitlines():
        if l.startswith('G '):key=int(l.split()[1]);resolved[key]=[]
        else:resolved[key].append(l)
requests=[];stats={'dropped':0,'grafts':0};trees={}
for f in files:
    for rid,ls in chunks(f):
        if rid not in wanted:continue
        node,end=g.parse(ls);assert end==len(ls)
        deleted={z for z,side,s,o,w in g.flagrows[rid]if s==0 and not w}
        orig={z for a,b in node.need for z in range(a//Q,b//Q)}
        need=[(z*Q,(z+1)*Q)for z in sorted(orig-deleted)]
        trees[rid]=g.render(rid,node,need,S//16,F,requests,resolved,stats)
assert set(trees)==wanted
P(str(base)+'.requests').write_text(''.join(' '.join(map(str,r))+'\n'for r in requests))
print(group,stats,{rid:sum(r[1]==rid for r in requests)for rid in wanted})
if mode=='finish':
    accepted=[rid for rid,t in trees.items()if not any(l.startswith('UNRESOLVED ')for l in t)]
    P(str(base)+'.success.ids').write_text(''.join(f'{i}\n' for i in sorted(accepted)))
    P(str(base)+'.trace').write_text(''.join(f'R {rid}\n'+'\n'.join(trees[rid])+'\n' for rid in sorted(accepted)))
    print('grafted rows',accepted,'local accepted',len(resolved),'/',len(requests))
