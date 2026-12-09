import json,sys,numpy as np
from pathlib import Path
from collections import Counter
src,dst,out=sys.argv[1:]
s=json.load(open(src+'.json'));t=json.load(open(dst+'.json'))
assert s['base_graph_sha256']==t['base_graph_sha256']
n,_,l,h,a,*_=map(int,Path(src+'.dat').open().readline().split()[1:])
m,_,ll,hh,aa,*_=map(int,Path(dst+'.dat').open().readline().split()[1:])
assert (l,h,a)==(ll,hh,aa)
prefix={w[:i]for w in s['additional_bans']for i in range(len(w))}
I={tuple(p):j for j,p in enumerate(s['copied_base_states'])}
lift=[I[(i,max((p for p in prefix if q.endswith(p)),key=len))]for i,q in t['copied_base_states']]
G=np.fromfile(Path(src).with_name('adopted.bin'),np.uint8).reshape(n,n,h-l+1,a)
H=G[np.array(lift)[:,None],np.array(lift)[None,:]]
H.tofile(out)
print(json.dumps(dict(mapping=lift,old_states=n,new_states=m,projected=int(H.sum()),old=int(G.sum()))))
