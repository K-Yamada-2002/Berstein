"""Copy an exact witness export into Lean literals. The kernel checks the literals."""
import sys
pieces = []
for line in sys.stdin:
    kind, *nums = line.split()
    n = list(map(int, nums))
    if kind == 'piece':
        pieces.append((n, [], []))
    elif kind == 'hop':
        assert len(n) >= 25
        pid,lm,rm,sp,lg,rg,xsp,ysp,xt,yt,a,b,i,j,xl,xu,yl,yu,sl,slo,sh,shi,p,q,*mask = n
        s,t,*_ = pieces[-1][0]
        assert sl == 4*a-s and sh == 4*(b+1)-t
        assert not (xt and xt == yt) and (not sp or xsp and ysp)
        pieces[-1][1].append(([pid,lm,rm,lg,rg,a,b,i,j,xl,xu,yl,yu,slo,shi,p,q],mask))
    elif kind == 'end':
        pieces[-1][2].extend(n)
    else:
        raise ValueError(kind)
assert len(pieces) == 4
assert [piece[0][:2] for piece in pieces] == [[i,i+1] for i in range(-408,-404)]
print('import AdaptiveQuarter\n\nnamespace Berstein.AdaptiveQuarter\n')
for i,(header,hops,finish) in enumerate(pieces):
    print(f'def sample{i} : Piece := ⟨'+', '.join(map(str,header))+', [')
    print(',\n'.join('  ⟨'+', '.join(map(str,hop))+', '+str(mask)+'⟩' for hop,mask in hops))
    print('  ], ⟨dy ('+str(finish[0])+'), dy ('+str(finish[1])+')⟩⟩\n')
print('end Berstein.AdaptiveQuarter')
