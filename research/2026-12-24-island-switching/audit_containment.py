import json
from independent import A,B,E,raw,occurs
assert E and len(E)==15 and max(map(len,E))==11
assert set(E)=={w[::-1]for w in E}
assert {'1312','1313','2131','3131'}<=set(E)
G1,_,_=raw(0,[A]);G2,_,_=raw(0,[B]);G,_,_=raw(2,[A,B])
w='111311132212311131112'
assert all(not occurs(H,x)for H in (G1,G2,G)for x in E)
assert occurs(G,w) and not occurs(G1,w) and not occurs(G2,w)
print(json.dumps(dict(A_states=len(G1),B_states=len(G2),switch_states=len(G),absent_bans=len(E),reversal=True,strict_word=w,switch_contains_both_by_optional_mode=True),indent=2))
