"""Strict gap in a single donor for the new ratio; other donors survive."""
from new_annulus import *
M=-256269239634351505867928553863497841
L,U=M-t.inward('5e-8'),M+t.inward('5e-8')
ROOT=('111','112') # 2/12

def split_receipt(exact):
    todo=[ROOT]; left=[];right=[];n=0
    while todo:
        w,z=todo.pop();n+=1
        a,b=t.side(0,w,False,exact);c,d=t.side(1,z,False,exact)
        if b+d<L:left.append((w,z));continue
        if a+c>U:right.append((w,z));continue
        assert n<10000 and len(w)+len(z)<76
        if b-a>=d-c:todo.extend((v,z) for v in t.opts(w))
        else:todo.extend((w,v) for v in t.opts(z))
    return n,left,right

def ends(group,high):
    vals=[]
    for w,z in group:
        a,b=attained(0,w,high,True);c,d=attained(1,z,high,True)
        vals.append((a+c,b+d,w,z))
    if high:
        p=max(vals); assert all(h<p[0] or (w,z)==p[2:] for _,h,w,z in vals)
    else:
        p=min(vals); assert all(l>p[1] or (w,z)==p[2:] for l,_,w,z in vals)
    return p

def main():
    n,left,right=split_receipt(False)
    assert (n,left,right)==split_receipt(True)
    A,B=ends(left,True),ends(right,False)
    assert A[1]<L<U<B[0]
    eps=t.inward('1e-9')
    w,z,vis,_,_=nearest(M,eps,('11111','11112'))
    a,b=attained(0,w,exact=True);c,d=attained(1,z,exact=True)
    assert L<M-eps<=a+c<=b+d<=M+eps<U
    print(json.dumps(dict(n=n,leaves=[len(left),len(right)],extrema=[A,B],
                          admitted=[L,U],alternative=[w,z,a+c,b+d,vis]),indent=2))
if __name__=='__main__': main()
