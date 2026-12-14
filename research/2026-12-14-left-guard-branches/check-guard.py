"""Independently check a proposed rational guard by raw homographies and DFS."""
import argparse
from fractions import Fraction as Q
from itertools import product

BANS = "1313 3131 21312 31113121 12131113 21113121 12131112 11131213 31213111 31113122 22131113 311111312 213111113 111131212 212131111 2111113121 1213111112".split()
I = (1,0,0,1)

def append(m,d):
    a,b,c,e=m
    return (b,a+d*b,e,c+d*e)

def up(m,i):
    a,b,c,d=m
    r,s=(1,4) if i%2 else (4,5)
    return (a*r+b*s,c*r+d*s)

def legal(w,bans):
    for bad in bans:
        if bad in w:
            return False
    return True

def certify(word, limit, radius, left, right):
    bans=set(BANS+[word,word[::-1]])
    assert bans=={w[::-1] for w in bans}
    assert legal(left,bans) and legal(right,bans)
    assert all(Q(1,4)<=1/(digit+t)<=Q(4,5) for digit,t in product(range(1,4),(Q(1,4),Q(4,5))))
    assert 2+2*Q(4,5)<limit
    num,den=(limit-3).as_integer_ratio()
    def run(j,marks):
        if marks.get(j,"3")!="3":return 0
        todo=[("", "", I,I)]
        n=0
        while todo:
            u,v,A,B=todo.pop()
            n+=1
            a,b=up(A,len(u));c,d=up(B,len(v))
            if (a*d+c*b)*den <= num*b*d:continue
            assert not (len(u)==len(v)==radius),(word,j,u,v)
            # Break ties by advancing the right side, unlike the selector.
            growleft=len(u)<len(v)
            k=(j-1-len(u)) if growleft else j+1+len(v)
            for x in marks.get(k,"321"):
                e,f=(u+x,v) if growleft else (u,v+x)
                whole=e[::-1]+"3"+f
                p=len(e)-j
                if marks and 0<=p<len(whole):
                    if not (legal(whole[:p],bans) and legal(whole[p+1:],bans)):continue
                elif not legal(whole,bans):continue
                C,D=(append(A,int(x)),B) if growleft else (A,append(B,int(x)))
                todo.append((e,f,C,D))
        return n
    visits=run(0,{})
    mark={0:"3"}|{-i:d for i,d in enumerate(left,1)}|{i:d for i,d in enumerate(right,1)}
    near=sum(run(j,mark) for j in range(-radius,radius+1) if j)
    return visits,near

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("word")
    p.add_argument("limit",type=Q)
    p.add_argument("--radius",type=int,default=18)
    p.add_argument("--left",default="11132")
    p.add_argument("--right",default="122112")
    a=p.parse_args()
    print(a.word, str(a.limit), a.radius, certify(a.word,a.limit,a.radius,a.left,a.right))
