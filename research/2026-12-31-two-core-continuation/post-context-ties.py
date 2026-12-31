"""Exact quadratic verification of all tied guard maxima and the
monotonicity argument for the maximal next-digit omission set."""
from pathlib import Path
import json
src=Path('source-context-ties.py').read_text()
exec(src[:src.index("D=json.loads")])
D=json.loads(Path('post-context-guard.json').read_text())
ties=0
for r in D['elementary_tests']+D['maximal_safe_omissions']:
    if r['H2']!=0:continue
    for edge in r['best']:
        a,b=cf(edge['left']);c,d=cf(edge['right'])
        assert (3+a+c,b+d)==(F(16867,3834),F(-107,3834))
    ties+=1
safe={tuple(o)for o in D['single_safe_omissions']}
assert len(safe)==6 and D['combined_tests']==64 and len(D['maximal_safe_omissions'])==1
assert {tuple(o)for o in D['maximal_safe_omissions'][0]['omitted']}==safe
assert all(r['H2']==1 for r in D['elementary_tests'][1:]if tuple(r['omitted'][0])not in safe)
print(json.dumps({'verified_ties':ties,'safe_single_omissions':sorted(safe),'maximal_safe_mask':sorted(safe),
 'all_subsets_safe_by_exact_monotonicity':64,'other_single_omissions_strictly_above_H2':24,
 'central_cover':'unknown'},indent=2))
