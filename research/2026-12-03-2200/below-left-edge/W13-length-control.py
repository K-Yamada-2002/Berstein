"""W13's exact tail shift is not specified by bans of length at most 12."""
from itertools import product
import json
B='1313,21312,311131213,312131113,3131,131212131,2121311131212'.split(',')
W=B[-1];n=len(W);assert n==13
C=[W,W[:-1]+'1','1'+W[1:]]
P=['2'*n+s+'2'*n for s in C]
hits=[[w for w in B if w in v]for v in P]
assert hits==[[W],[],[]]
def windows(s,k):return {s[i:i+k]for i in range(len(s)-k+1)}
U=windows(P[0],n-1)
assert U<=windows(P[1],n-1)|windows(P[2],n-1)
print(json.dumps(dict(rejected=C[0],legal_controls=C[1:],surroundings='all twos',
   rejected_bans=hits[0],distinct_length_12_windows=len(U),one_legal_control_for_every_window=True)))
