"""Produce finite-word decision trees. Untrusted. Lean rechecks all branches."""
import sys,json
from fractions import Fraction as Q
from functools import cache
from pathlib import Path

CAP='4.37347324126200887870633421106'
DEPTH=32
WIDTH=24
X=('12121213'+'2313'*6)[:WIDTH]
Y=('11131212121213'*3)[:WIDTH]
B='1313,3131,21312,311131213,312131113,131212131,3121213,13111312121213,31113121212131113121212,1312121213111312121'.split(',')
REV=[b[::-1] for b in B]
FIXED={-i:d for i,d in enumerate('11133',1)}|{0:'3'}|{i:d for i,d in enumerate('12132',1)}

@cache
def bounds(w):
    l,h=Q(1,4),Q(4,5)
    for d in reversed(w): l,h=1/(int(d)+h),1/(int(d)+l)
    return l,h

def legal(w,bs):return not any(b in w for b in bs)
def tree(k,rev):
    def go(l,r):
        w=l[::-1]+'3'+r
        if k is None:
            if not legal(w,REV if rev else B):return '.'
            a,b=(Y,X) if rev else (X,Y)
            if l.startswith(a) and r.startswith(b):return '.'
        else:
            i=k-len(l);j=-i
            if any(FIXED.get(i+n,c)!=c for n,c in enumerate(w)):return '.'
            if j<0:
                if not legal(w,B):return '.'
            elif j>=len(w):
                if not legal(w,REV):return '.'
            elif not legal(w[:j],REV) or not legal(w[j+1:],B):return '.'
            if abs(k)>WIDTH:
                a,b=(Y,X) if k<0 else (X,Y)
                if l.startswith(a) and r.startswith(b):return '.'
        x,y=bounds(l);u,v=bounds(r)
        if 3+y+v<=Q(CAP):return '.'
        if len(l)==len(r)==DEPTH or 3+x+u>Q(CAP):raise RuntimeError((k,rev,l,r,float(3+x+u),float(3+y+v)))
        left=len(r)==DEPTH or len(l)<DEPTH and y-x>=v-u
        return ('L' if left else 'R')+''.join(go(l+d,r) if left else go(l,r+d) for d in '123')
    return go('','')

def read_tree(s):
    tok=iter(s)
    def go():
        c=next(tok)
        return () if c=='.' else (c,go(),go(),go())
    t=go()
    assert next(tok,None) is None
    return t

def nodes(t):return 1 if not t else 1+sum(map(nodes,t[1:]))
def word(w):return '['+', '.join(('one','two','three')[int(d)-1] for d in w)+']'
def tree_literal(t):
    if not t:return 'Berstein.GuardTree.Tree.leaf'
    c,*rest=t
    return '(Berstein.GuardTree.Tree.'+('left' if c=='L' else 'right')+' '+' '.join(map(tree_literal,rest))+')'

def checked_tree(name,k,encoded):
    bad=f'(pointBad ({k} : Int))'
    out=[]
    def go(t,l,r):
        a=f't{name}_{len(l)}_{l}_{r}'
        if nodes(t)<=16:
            out.append(f'private def {a} : Tree := {tree_literal(t)}')
            pr='by decide +kernel'
        else:
            c,*rest=t
            children=[go(x,l+d,r) if c=='L' else go(x,l,r+d) for x,d in zip(rest,'123')]
            tag='left' if c=='L' else 'right'
            out.append(f'private def {a} : Tree := .{tag} '+' '.join(children))
            pr=f'{tag}_ok {bad} {word(l)} {word(r)} _ _ _ (by decide) '+' '.join('ok_'+w for w in children)
        out.append(f'private theorem ok_{a} : checkFast 32 {bad} 3 testFloor {word(l)} {word(r)} {a} = true := {pr}')
        return a
    root=go(read_tree(encoded),'','')
    out.append(f'def case{name} := "{encoded}"')
    out.append(f'theorem ok{name} : validate {bad} case{name} = true :=\n  from_tree {bad} case{name} {root} (by decide +kernel) ok_{root}')
    return '\n'.join(out)+'\n'

def emit(p):
    dest=Path(p)
    cases=[(k,tree(k,False)) for k in range(-DEPTH,DEPTH+1) if k]
    f,r=tree(None,False),tree(None,True)
    print('max near',max(len(z) for _,z in cases),'far',len(f),len(r))
    header='import B19SharpBase\nnamespace Berstein.B19Sharp\nset_option maxHeartbeats 0\nset_option maxRecDepth 9000\n'
    bulk=f'def fw := "{f}"\ndef bw := "{r}"\ntheorem fwOK : validate (bulkBad false) fw = true := by decide +kernel\ntheorem bwOK : validate (bulkBad true) bw = true := by decide +kernel\n'
    (dest/'B19SharpBulk.lean').write_text(header+bulk+'end Berstein.B19Sharp\n')
    body=',\n'.join(f'  ({k}, "{t}")' for k,t in cases)
    (dest/'B19PointedData.lean').write_text(header+'def pointed : List (ℤ × String) := [\n'+body+']\nend Berstein.B19Sharp\n')
if __name__=='__main__':emit(sys.argv[1])
