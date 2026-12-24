"""Bind the two frozen masks and one-state local-test graph to the audited return alphabet."""
from pathlib import Path
import json
x=Path('subset18.graph').read_text().splitlines()
N,Q=x[0].split();name,*info,m=x[1].split()
E=[z for z in x[2:2+int(m)] if z.split()[0]=='0' and z.split()[1]!='~']
W=[z.split()[1] for z in E]
assert len(W)==len(set(W))==18
assert set(W)==set(json.load(open('bcap18.graph.json'))['wordlist'])
expected=f'1 {Q}\n'+name+' '+' '.join(info)+f' {len(E)}\n'+'\n'.join(E)+'\n'
assert Path('subset18only.graph').read_text()==expected
h,A=Path('tri18.mask.initial').read_bytes().split(b'\n',1)
g,B=Path('tri18.mask.r0').read_bytes().split(b'\n',1)
assert h==g and len(A)==len(B)==4*16*96 and set(A)<={0,1} and set(B)<={0,1}
assert all(a>=b for a,b in zip(A,B))
assert Path('tri18-r0-1.mask').read_bytes()==b'1 '+g+b'\n'+B
print(json.dumps({'one_state_words_identical_to_audited_clock':True,'initial_mask_triangles':sum(A),'fixed_candidate_triangles':sum(B),'local_hull_mask_bound':True},sort_keys=True))
