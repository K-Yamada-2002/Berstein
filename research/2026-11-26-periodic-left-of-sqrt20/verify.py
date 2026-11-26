from fractions import Fraction as F
I=(1,0,0,1)
def mat(A,B):
    a,b,c,d=A;e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def word(w):
    out=I
    for v in map(int,w):out=mat(out,(v,1,1,0))
    return out
U,V=word('3121'),word('3221')
assert U==(15,11,4,3) and V==(24,17,7,5)
powers=[I]
for _ in range(80):powers.append(mat(powers[-1],U))
T=[29,520]
C=[7,117]
# T recurrence reflected in the cyclic trace. C uses two parity branches.
for i in range(79):
    T.append(18*T[-1]-T[-2])
    C.append(18*C[-1]-C[-2]+(-12 if i%2==0 else -8))
for n in range(1,81):
    per='3121'*n+'3221'
    assert '313' not in per*2
    r=[word(per[a:]+per[:a]) for a in range(0,len(per),4)]
    a=(n+1)//2
    c=min(t[2] for t in r)
    assert [i for i,t in enumerate(r) if t[2]==c]==[n-a]
    assert c==C[n] and all(t[0]+t[3]==T[n] and t[0]*t[3]-t[1]*t[2]==1 for t in r)
    num=T[n]**2-4
    assert F(16)<F(num,c*c)<20
    if n>1:assert F(T[n-1]**2-4,C[n-1]**2)<F(num,c*c)
print('80 independently rotated exact periodic witnesses and recurrence: PASS')
