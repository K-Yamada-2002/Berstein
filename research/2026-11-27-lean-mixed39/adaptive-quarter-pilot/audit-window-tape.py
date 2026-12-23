"""Independent exact sweep for AdaptiveWindowTape's regression fixture."""
from fractions import Fraction as Q
import json

left_outward = [1,1,1,3,3] + [2]*12 + [3]
right_outward = [1,2,1,3,2]
word = left_outward[::-1] + [3] + right_outward
center = len(left_outward)
radius = 20
cap = Q(437,100)

def cf(word, x):
    a,b,c,d=1,0,0,1
    for j in map(int,word):
        a,b,c,d=b,a+j*b,d,c+j*d
    return (a*x+b)/(c*x+d)

def check(w, j):
    def digit(n): return w[n] if 0<=n<len(w) else 2
    l=[digit(j-i-1) for i in range(radius)]
    r=[digit(j+i+1) for i in range(radius)]
    bounds=[sorted(cf(v,t) for t in (Q(1,4),Q(4,5))) for v in (l,r)]
    return tuple(digit(j)+a+b for a,b in zip(*bounds))

def verify(w, j):
    # These edge representatives are outside the entire supporting strip.
    positions=range(-radius-1,len(w)+radius+1)
    return [(i,check(w,i)[1]) for i in positions if i!=j and check(w,i)[1]>cap]

def main():
    assert center==18 and len(word)==24
    assert not verify(word,center)
    assert verify(word,22)[0][0]==center
    corrupt=word+[1,3,1,2]
    assert verify(corrupt,center)[0][0]==25
    assert check(word,-radius-1)==check(word,len(word)+radius)
    lo,hi=check(word,center)
    assert Q('4.37359635014343')<=lo<=hi<=Q('4.37359635014345')
    j,u=max(((j,check(word,j)[1]) for j in range(-20,len(word)+20) if j!=center),
            key=lambda a:a[1])
    assert j==22 and u<Q('4.15')
    print(json.dumps(dict(length=len(word),center=center,radius=radius,center_box=list(map(str,[lo,hi])),
                          worst_noncentral_upper=[j,str(u)],wrong_center=22,mutation_rejected_at=25),indent=2))

if __name__=='__main__': main()
