"""Finite sign and size check of the scale adjustment using whole digit words.

This checks the denominator part for sample words, including the direction
of the change. It does not replace the asymptotic estimate for all words.
"""
from ties import BLOCK, PAIRS, Q, F, Z, matrix, multiply, conjugate


def denominator(w,x):
    a,b,c,d = Z
    _,_,e,h = multiply(multiply(Z,matrix(w)),(d,-b,-c,a))
    return (e*x+h)/(a*d-b*c)


def factor(words,bits,x,y):
    w = "".join(words[int(i)] for i in bits)
    v = "".join(words[1-int(i)] for i in bits)
    return denominator(w,x)*denominator(v,y)


def check():
    count = 0
    for (u,v),e in zip(PAIRS,(1,16,1)):
        for m in (1,6):
            words = u+BLOCK*m,v+BLOCK*m
            scale = conjugate(words[0])[1]
            for j in (2,3,6,13):
                near = "1"+"0"*(j-1)+"1"+"0"*(j+2)
                far = "1"+"0"*j+"1"+"0"*(j+1)
                expected = Q(2*e)
                for _ in range(j):
                    expected *= scale
                for prefix,suffix,x,y in (("00","",0,1),("111","01",1,0),
                                           ("0101","110",F(1,2),F(1,3))):
                    old = factor(words,prefix+near+suffix,x,y)
                    new = factor(words,prefix+far+suffix,x,y)
                    assert old>new>0
                    assert 999*new*expected < 1000*(old-new) < 1001*new*expected
                    count += 1
    return count


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(check(),"whole-word comparisons")
