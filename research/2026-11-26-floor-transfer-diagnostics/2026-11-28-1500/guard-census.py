"""Bracket certified noncentral thresholds (not spectrum gaps)."""
from fractions import Fraction as F
from pathlib import Path
import json,subprocess,sys
guard=str(Path(__file__).with_name('guard-raw-general.mjs'))
rules="1313,3131,21312,1113121,1213111"
def test(L,R,k,n):
    t=F(k,10**8)
    q=subprocess.run(["node",guard,rules,L,R,str(n),f"{t.numerator}/{t.denominator}"],
                     capture_output=True,text=True,timeout=12)
    if q.returncode==0:return True,""
    return False,next((line for line in q.stderr.splitlines() if line.startswith("Error: ")),"run failed")
for r in sys.argv[1:]:
    l,s=r.split('/')
    a,b=435025000,435126000
    assert not test(l,s,a,12)[0] and test(l,s,b,12)[0]
    while b-a>1:
        m=(a+b)//2
        if test(l,s,m,12)[0]:b=m
        else:a=m
    print(json.dumps({"root":r,"first_passing_cap":str(F(b,10**8)),
                     "decimal":b/10**8,"just_below_failing":test(l,s,a,12)[1]}),flush=True)
