"""Bind exact all-position outputs to the physical grafts and compare endpoints."""
import json,sys
from fractions import Fraction as Q
data=[json.loads(s) for s in open(sys.argv[1])]
chain=json.load(open(sys.argv[2]))
expected={(p,q) for _,_,p,q,*_ in chain['chain']}
values=[x for x in data if 'radicals' in x]
assert len(values)==len(expected)==24
assert {tuple(x['root']) for x in values}==expected
assert all(x['radicals']==['0',[[1302,'4/33']]] for x in values)
bg=json.load(open(sys.argv[3]))
assert bg['bans']==['1313','3131','21312','311131213','312131113']
assert bg['radicals']==[['-17/11','2/33',1302],['-16/11','2/33',1302]]
left=Q(chain['guard_floor'])
right=Q(chain['upper'])
gamma_sq=Q(16*1302,33**2)
beta_sq=Q(36*1495,53**2)
assert 0<left==Q('4.37372570')<Q('4.37372570974')<right==Q('4.37719584')
assert left**2<gamma_sq<Q('4.37372570974')**2<beta_sq<right**2
print(json.dumps(dict(exact_guard_roots=len(values),closed_interval=['4 sqrt(1302)/33',str(right)],overlap_old_exact=True)))
