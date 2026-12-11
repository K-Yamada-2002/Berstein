from guard_frontier import *
from itertools import combinations
from pathlib import Path
def go(t,n):
    data=json.loads(Path(f"raw/{t}-{n}.json").read_text())
    W=data['exhaust']; accepted=[]; tested=0
    for q in range(1,len(W)+1):
        for w in combinations(W,q):
            if any(set(z['bans'])<=set(w) for z in accepted):continue
            c=cap(B+list(w));tested+=1
            if 'cap' in c and F(c['cap'])<F(t):accepted.append(dict(bans=w,**c))
    return dict(t=t,n=n,tested=tested,accepted=sorted(accepted,key=lambda z:(len(z['bans']),sum(map(len,z['bans'])),-F(z['cap']))))
import sys
t,n=sys.argv[1:];print(json.dumps(go(t,n),indent=2))
