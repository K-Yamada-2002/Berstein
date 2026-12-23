import re,json,functools,sys,hashlib,time
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter

def rows(p,k,sha=None):
    b=Path(p).read_bytes()
    if sha: assert hashlib.sha256(b).hexdigest()==sha
    a=json.loads(re.search(rb'const inputs=(\[.*?\]);',b,re.S)[1])
    assert len(a)==k
    return a
base=rows(sys.argv[1],36,'314dda6432aa141b3b0744302b775930e2fb033916dc346d6d378cbca23c95e3')+rows(sys.argv[2],57,'994ba43fc330fd5e64354c4b3ff241c2e07b8d5099972d83bf482f445fbfa86c')
ban={'31313','13131','31213'}
alpha='123'
lo,hi=Q(1,4),Q(4,5)
def cf(w,x):
    p,q=x.numerator,x.denominator
    for a in w[::-1]:p,q=q,int(a)*q+p
    return Q(p,q)
@functools.lru_cache(None)
def box(w):
    return cf(w,lo if len(w)%2 else hi)
@functools.lru_cache(None)
def greedy(w,maxi):
    z=w[-4:]; s=''
    for j in range(42):
        d=next(d for d in ('123' if (j%2==0)==maxi else '321') if z+d not in ban)
        z=(z+d)[-4:];s+=d
    return sorted((cf(s,lo),cf(s,hi)))
def min_lower(w):
    l,h=greedy(w,len(w)%2>0)
    return cf(w,h if len(w)%2 else l)
def max_lower(w):
    l,h=greedy(w,len(w)%2==0)
    return cf(w,h if len(w)%2 else l)
def floor_cut(l,r,p):
    return 3+(1-p)*(min_lower(l)+min_lower(r))+p*(max_lower(l)+max_lower(r))
def no_new(w,fs,rs):
    # w in physical order, fs and rs are numbers of external digits shown
    for i in range(len(w)-4):
        if (i<fs or i+5>len(w)-rs) and w[i:i+5] in ban:
            return False
    return True
def generate(a,b,cap,depth_limit):
    lens=(len(a),len(b)); core=a[::-1]+'3'+b
    def known(j):
        w=j+len(a)
        return core[w] if 0<=w<len(core) else None
    def solve(k):
        stats=Counter()
        def rec(l,r):
            stats['n']+=1
            # Pruned by a fixed-digit mismatch at the instant of assignment,
            # or only by a ban involving an appended digit on either arm.
            w=l[::-1]+'3'+r
            start=k-len(l); end=k+len(r)
            el=max(0,-len(a)-start); er=max(0,end-len(b))
            if not no_new(w,el,er):
                stats['banned']+=1
                return '.'
            if 3+box(l)+box(r)<=cap:
                stats['accepted']+=1
                stats['max depth']=max(stats['max depth'],len(l),len(r))
                return '.'
            if min(len(l),len(r))==depth_limit:
                stats['failure']+=1
                raise ValueError(k,l,r,float(3+box(l)+box(r)-cap))
            # Choose the larger actual enclosure width, except that a known
            # digit is cheaper, and extending an exhausted arm is disallowed.
            opts=[]
            for left,p,j in ((True,l,k-1-len(l)),(False,r,k+1+len(r))):
                if len(p)==depth_limit:continue
                x=known(j)
                if x: score=(1,abs(cf(p,hi)-cf(p,lo)))
                else: score=(0,abs(cf(p,hi)-cf(p,lo)))
                opts.append((score,left,x))
            _,left,x=max(opts)
            ans='L' if left else 'R'
            for d in alpha:
                if x and d!=x:ans+='.';stats['mismatch']+=1
                else:ans+=rec(l+d,r) if left else rec(l,r+d)
            return ans
        return rec('',''),stats
    out=[]; ct=Counter()
    for k in range(-len(a)-3,len(b)+4):
        if k==0 or known(k) in ('1','2'):continue
        s,counts=solve(k);out.append([k,s]);m=max(ct['max depth'],counts['max depth']);ct.update(counts);ct['max depth']=m
    return out,ct

if __name__=='__main__':
    cases=[]; start=time.monotonic();total=Counter()
    for i,(l,r,g,k,a,b) in enumerate(base):
        c=floor_cut(l,r,Q(a-1 if a else 0,32))
        cap=Q("4.520730" if i<70 else "4.520780")
        assert cap + Q(1,1000000) < c
        try: proof,stats=generate(l,r,cap,24)
        except ValueError as e:
            print('failed',i,e,flush=True);raise
        total.update({k:v for k,v in stats.items() if k!='max depth'})
        total['max depth']=max(total['max depth'],stats['max depth'])
        cases.append(dict(i=i,l=l,r=r,cap=[cap.numerator,cap.denominator],proof=proof,stats=dict(stats)))
        print(i,len(proof),dict(stats),flush=True)
    print('total',total,'wall',time.monotonic()-start)
    Path(sys.argv[3]).write_text(json.dumps(cases,separators=(',',':'))+'\n')
