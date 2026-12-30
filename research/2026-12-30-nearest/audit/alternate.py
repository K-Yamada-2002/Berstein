"""Recheck exhaustive branch traversal against independently built trie/failure
automata and the integer normalized engine. Reuse only traversal ordering and
exact pressure verifier. The original receipts remain unchanged.
"""
from independent import trim,minimize
from collections import deque
from functools import lru_cache
from pathlib import Path
import sys,json
D=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(D))
import optimal
from fast import Server
from fractions import Fraction as F

@lru_cache(None)
def signed(bans):
    alpha="ABCDE"; child=[{}]; terminal=[False]
    for word in sorted(bans):
        i=0
        for c in word:
            if c not in child[i]:
                child[i][c]=len(child);child.append({});terminal.append(False)
            i=child[i][c]
        terminal[i]=True
    # AC failure transitions built breadth-first.
    fail=[0]*len(child);goto=[[0]*5 for _ in child];todo=deque()
    for c,a in enumerate(alpha):
        if a in child[0]:
            j=child[0][a];goto[0][c]=j;todo.append(j)
    while todo:
        i=todo.popleft(); terminal[i]|=terminal[fail[i]]
        for c,a in enumerate(alpha):
            if a in child[i]:
                j=child[i][a];fail[j]=goto[fail[i]][c];goto[i][c]=j;todo.append(j)
            else:goto[i][c]=goto[fail[i]][c]
    rows=[tuple(-1 if terminal[i] or terminal[j] else j for j in r) for i,r in enumerate(goto)]
    x=trim(rows)
    return minimize(x) if x else []

# Soundness of input conflict list checked independently by conflicts.py
conflicts=frozenset(json.load(open(Path(__file__).with_name("conflicts.json"))))
optimal.forced=lambda d: conflicts if d==13 else (_ for _ in ()).throw(AssertionError(d))
optimal.signed=signed
exe=str(Path(__file__).with_name("probe"))
for n in sorted(optimal.MID):
    engine=Server(exe,F(optimal.MID[n]-1,optimal.T))
    try:r=optimal.control(n,engine=engine)
    finally: engine.finish()
    print(json.dumps(r,sort_keys=True),flush=True)
    signed.cache_clear()
