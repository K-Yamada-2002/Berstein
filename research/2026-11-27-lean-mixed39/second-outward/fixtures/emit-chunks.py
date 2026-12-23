"""Propose small independently checked guard subtrees for exact #53."""
from pathlib import Path
import json, sys
f=json.loads(Path(sys.argv[1]).read_text())
def parse(x):
 v=next(x)
 if v=='.':return None
 return [v,*[parse(x) for _ in range(3)]]
def inline(t):
 if t is None:return '.leaf'
 v,*children=t
 return '(.%s %s)'%('left' if v=='L' else 'right',' '.join(inline(a) for a in children))
def size(t):return 1 if t is None else 1+sum(map(size,t[1:]))
def listword(s):return '['+','.join(['','one','two','three'][int(d)] for d in s)+']'
prefix='''namespace Berstein.SecondGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
open Berstein.FastGuard
set_option maxRecDepth 6000
set_option maxHeartbeats 0
'''
ids=[]
for part in range(0,10):
 name=f'SecondCases{part}'
 lines=['import SecondTree',prefix]
 for name0,enc in list(f['encoding'].items())[part*5:part*5+5]:
  stem='case_'+name0+'_'
  bad=f'bulkBad {"true" if name0.startswith("minus") else "false"}' if name0.endswith('Bulk') else f'reject profile (some ({("-" if name0[0]=="m" else "")+name0[1:]} : Int))'
  lines.append(f'private def {stem}reject : Word → Word → Bool := {bad}')
  def emit(t,l,r,branch):
   p=stem+branch
   L=listword(l);R=listword(r)
   if size(t)<=13:
    lines.append(f'private def {p} : Tree := {inline(t)}')
    proof='by decide +kernel'
   else:
    v,*ch=t
    children=[emit(c,l+d if v=='L' else l,r+d if v=='R' else r,branch+d) for d,c in zip('123',ch)]
    which='left' if v=='L' else 'right'
    lines.append(f'private def {p} : Tree := .{which} '+ ' '.join(children))
    proof=f'{which}_ok _ _ _ _ _ _ (by decide) '+' '.join(x+'_ok' for x in children)
   lines.append(f'private theorem {p}_ok : checkFast 24 {stem}reject 3 testFloor {L} {R} {p} = true := {proof}')
   return p
  inp=iter(enc)
  t=parse(inp)
  assert next(inp,None) is None
  root=emit(t,'','','r')
  lines += [f'def sharpTree_{name0} : Tree := {root}',
     f'theorem sharpCase_{name0} : validate ({bad}) sharpTree_{name0} = true := {root}_ok']
 lines.append('end Berstein.SecondGuard')
 Path(name+'.lean').write_text('\n'.join(lines)+'\n')
 ids.append(name)
