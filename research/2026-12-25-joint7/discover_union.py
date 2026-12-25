"""Compute minimum finite-memory envelope containing A,B; discover caps.
Final theorem should be rechecked independently on literal de Bruijn graph.
"""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
import json,sys,os
repo=Path(os.environ["BERSTEIN_REPO"]);sys.path.insert(0,str(repo/'research/2026-12-20-width'))
import maxima
p=json.load(open(sys.argv[2]))
A=p['maximal'][1]['bans'];B=p['maximal'][0]['bans']
L=int(sys.argv[1]);words=lambda k:map(''.join,product('123',repeat=k))
def actual(B,n):
 # Here both input grammars include 2-reset and every locally legal word
 # extends both sides: this is independently audited on raw graphs later.
 return {w for w in words(n) if not any(v in w for v in B)}
def ban(W):
 parts=[{''}]+[{w[i:i+n]for w in W for i in range(L-n+1)}for n in range(1,L+1)]
 return sorted(w for n in range(1,L+1)for w in set(words(n))-parts[n] if w[:-1]in parts[n-1] and w[1:]in parts[n-1])
WA=actual(A,L);WB=actual(B,L);C=ban(WA|WB)
print('words',L,len(WA),len(WB),len(WA|WB),'bans',len(C),C,flush=True)
o=dict(L=L,A=A,B=B,union=C,word_counts=[len(WA),len(WB),len(WA|WB)])
try:
 v=maxima.maximum(C);o['maximum']=v;print(v,flush=True)
except AssertionError:
 print('maxima.unique-assumption failed; use independent raw audit',flush=True)
Path(f'union{L}.json').write_text(json.dumps(o,indent=2))
