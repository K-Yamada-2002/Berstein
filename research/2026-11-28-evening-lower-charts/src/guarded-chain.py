"""Exact interval joins after independently re-screening the chosen physical grafts' guards."""
from fractions import Fraction as F
from pathlib import Path
import heapq,json,os,runpy,subprocess,sys
guard=str(Path(__file__).with_name('guard-raw-general.mjs'))
rules=os.environ.get("GUARD_BANS","1313,3131,21312,1113121,1213111")
l,h=map(F,sys.argv[1:3]);out=Path(sys.argv[3]);cap=f"{l.numerator}/{l.denominator}"
rows=[]
for n in sys.argv[4:]:
    rows.extend(json.loads(Path(n).read_text()))
S=sorted((F(a),F(b),[a,b,*r]) for a,b,*r in rows if F(a)<F(b) and F(a)<h and F(b)>l)
i=0;cur=l;chain=[];cache={};q=[]
dfa=None
if os.environ.get("GUARD_AUTOMATON"):
    argv=sys.argv
    try:
        sys.argv=[guard,rules]
        dfa=runpy.run_path(str(Path(guard).with_name("guard-bellman.py")))
    finally:
        sys.argv=argv
def safe(p,q):
    if (p,q) not in cache and dfa is not None:
        bounds=[3+dfa["boxed"](x)[1]+dfa["boxed"](y)[1]
                for _,x,y in dfa["cutmodel"](p,q)+dfa["cutmodel"](q,p)]
        top=max(bounds,default=F(4))
        cache[p,q]=top<=l
        print(json.dumps({"root":[p,q],"passes":cache[p,q],"bounded_by":float(top)}),flush=True)
    if (p,q) not in cache:
        command=["node",guard,rules,p,q,"10",cap]
        if os.environ.get("GUARD_EXTREMAL"):
            command=[sys.executable,str(Path(guard).with_name("guard-extremal.py")),cap,"10",p+"/"+q]
        check = subprocess.run(command,text=True,capture_output=True,timeout=30)
        detail=check.stdout if check.returncode==0 else next((line for line in check.stderr.splitlines()
                              if line.startswith("Error: ")),check.stderr)
        cache[p,q]=check.returncode==0
        print(json.dumps({"root":[p,q],"passes":cache[p,q],"check":detail.strip()}),flush=True)
    return cache[p,q]
while cur<h:
    while i<len(S) and S[i][0]<=cur:
        _,b,r=S[i];i+=1
        heapq.heappush(q,(-b,i,r))
    for _ in range(len(q)):
        neg,j,r=heapq.heappop(q)
        if -neg<=cur:
            q.clear()
            break
        if safe(r[2],r[3]):
            chain.append([str(cur),str(min(-neg,h)),*r[2:]])
            cur=-neg
            break
    else:
        break
    if not q and (not chain or F(chain[-1][1])<cur or cur<h and (i>=len(S) or S[i][0]>cur)):
        break
out.write_text(json.dumps({"chain":list(reversed(chain)),"upper":str(h),"guard_floor":str(l),"reaches":str(cur),
                           "guard_tests":len(cache)},indent=2)+"\n")
print(json.dumps({"chain_rows":len(chain),"first_end":float(cur),"goal":float(h),"tested":len(cache)}))
