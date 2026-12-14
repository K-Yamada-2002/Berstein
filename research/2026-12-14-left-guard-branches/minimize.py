"""Greedily drop reversal pairs that provably are unnecessary for a fixed guard."""
import argparse
from fractions import Fraction as Q
import json
from importlib.machinery import SourceFileLoader
g=SourceFileLoader("g","front-guard.py").load_module()

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("word")
    p.add_argument("ceiling",type=Q)
    p.add_argument("--order", choices=["ascending","descending"],default="descending")
    p.add_argument("--depth",type=int,default=18)
    args=p.parse_args()
    groups=sorted({min(w,w[::-1]) for w in g.COMMON},key=lambda w:(len(w),w),reverse=args.order=="descending")
    original=set(g.COMMON)
    B=original.copy()
    records=[]
    for w in groups:
        trial=B-{w,w[::-1]}
        g.COMMON=sorted(trial)
        g.box.cache_clear()
        q=g.calc(args.word,args.depth,args.ceiling)
        passes=all(not q[x]["leading_leaf_found"] for x in ("ordinary","entry_noncentral"))
        records.append({"removed_pair":sorted({w,w[::-1]}),"passes":passes,
                        "bulk":q["ordinary"],"near":q["entry_noncentral"]})
        if passes: B=trial
    B|={args.word,args.word[::-1]}
    print(json.dumps({"word":args.word,"ceiling":str(args.ceiling),"radius":args.depth,
      "order":args.order,"bans":sorted(B),"removed_from_base":sorted(original-B),
      "records":records}))
