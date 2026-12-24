"""Independent strict inclusion/reversal audit on raw literal contexts."""
import json
from pathlib import Path
from independent_switch import raw_graph,a,b

def accepts(G,w):
    S=set(G)
    for d in map(int,w):
        S={u for s in S for u in G[s].get(d,())}
        if not S: return False
    return bool(S)

def main():
    bans=json.loads(Path(__file__).with_name('safe-envelope-9-sym.json').read_text())['bans']
    assert set(bans)=={w[::-1] for w in bans}
    graphs={k:raw_graph(K,A,B)[0] for k,K,A,B in [('A',0,a,None),('B',0,b,None),('K2',2,a,b),('SFT',0,bans,None)]}
    # Absence of every forbidden word from recurrent raw graphs proves all-length containment in SFT.
    for k,G in graphs.items():
        for w in bans: assert not accepts(G,w),(k,w)
    strict='1213112212131';larger='121311212131'
    v1={k:accepts(G,strict) for k,G in graphs.items()};v2={k:accepts(G,larger) for k,G in graphs.items()}
    assert v1==dict(A=False,B=False,K2=True,SFT=True)
    assert v2['SFT'] and not v2['K2']
    # Long finite central witness: the periodic arms and all finite windows across
    # the splice are independently legal in the SFT, so the exact periodic cap is attained.
    left='121133'+'1323'*20;right='112313'+'2313'*20;word=left[::-1]+'3'+right
    assert accepts(graphs['SFT'],word) and accepts(graphs['K2'],word) and accepts(graphs['B'],word)
    assert all(w not in word for w in bans)
    print(json.dumps(dict(reversal_closed=True,vertices={k:len(G) for k,G in graphs.items()},all_forbidden_words_rejected_per_graph=len(bans),strict_witness=strict,strict_membership=v1,larger_witness=larger,larger_membership=v2,periodic_witness_length=len(word),periodic_membership={k:accepts(G,word) for k,G in graphs.items()})))
if __name__=='__main__':main()
