"""Independently verify the finite graft using rational CF brackets only."""
import hashlib,json,sys
from fractions import Fraction as Q
from pathlib import Path
from functools import lru_cache
if not __debug__:
    raise RuntimeError('Verification requires Python assertions; do not use -O')
meta_path,mask_path,*proof_paths=map(Path,sys.argv[1:])
if len(proof_paths) not in (1,4):
    raise SystemExit('Use one proof for a diagnostic or all four required reuse proofs')
meta=json.loads(meta_path.read_text())
mask=mask_path.read_bytes()
digest=hashlib.sha256(mask).hexdigest()
assert digest=='d941b01198df9309b40c824ad67a9736825576cae3387e680b3769aa7243a644'
bad=('31313','13131','31213')
assert meta['forbidden']==[list(map(int,w)) for w in bad] and meta['memory']==2
assert meta['base']=='51/50' and meta['low']==-140 and meta['high']==140 and meta['grid']==32
P={w[:j] for w in bad for j in range(5)}
keys={(a,b,''.join(map(str,c))):i for i,(a,b,c) in enumerate(meta['keys'])}
assert len(keys)==30
def legal(w):
    return set(w)<=set('123') and all(f not in w for f in bad)
def cf(w,x=Q(0)):
    for d in reversed(w): x=1/(int(d)+x)
    return x
def enclosure(w):
    return sorted((cf(w,Q(0)),cf(w,Q(1))))
@lru_cache(None)
def params(w):
    assert len(w)>=4 and legal(w)
    state=max((p for p in P if w.endswith(p)),key=len)
    i=keys[(len(state),len(w)%2,w[-2:])]
    proto=''.join(map(str,meta['prototypes'][i]))
    assert max((p for p in P if proto.endswith(p)),key=len)==state
    suffix=w[-max(2,len(state)):][::-1]
    r=cf(w[::-1])
    assert min(cf(suffix,Q(1,4)),cf(suffix,Q(4,5)))<=r<=max(cf(suffix,Q(1,4)),cf(suffix,Q(4,5)))
    def tail(abs_min):
        raw_min=abs_min==(len(w)%2==0)
        trail=''
        for j in range(70):
            opts=[d for d in '123' if legal((w+trail)[-4:]+d)]
            assert '2' in opts
            trail += opts[-1] if raw_min==(j%2==0) else opts[0]
        return trail
    a,b=tail(True),tail(False)
    fac=tuple(r.denominator*(1+r*t) for t in enclosure(a))
    return i,enclosure(w+a),enclosure(w+b),fac
def bracket(root,u,v,k):
    left=params(root+u);right=params('1311'+v)
    theta=Q(k,32)
    return tuple(3+(1-theta)*(left[1][j]+right[1][j])+theta*(left[2][j]+right[2][j]) for j in (0,1))
def verify_document(chain_path):
    document=json.loads(chain_path.read_text())
    ROOT=document['left']
    assert ROOT in ('1211','1212') and document['maskSha256']==digest
    components=document['components']
    assert isinstance(components,list) and components, f'Empty components in {chain_path}'
    for component in components:
        L,H=(Q(int(component[k]),100000000) for k in ('l','h'))
        assert Q(450720882,100000000)<=L<H<=Q(451125527,100000000)
        cert=component['chain']
        assert Q(4507208813515 if ROOT=='1211' else 4507210928046,10**12)<L
        coverage_lower=coverage_upper=L
        signature=None
        for row in cert:
            u,v,g,b,t,bidx=(row[k] for k in ('u','v','geometry','bin','type','byte'))
            assert u or v
            left,right=params(ROOT+u),params('1311'+v)
            assert g==left[0]*30+right[0] and -140<=b<=140 and 0<=t<32
            ratio_lo=(left[3][0]/right[3][1])**2
            ratio_hi=(left[3][1]/right[3][0])**2
            assert Q(51,50)**b <= ratio_lo <= ratio_hi <= Q(51,50)**(b+1)
            off=(g*281+b+140)*32+t
            assert bidx==off and mask[off]==1
            lo,hi=(0,32) if t==0 else (t-1,t+1)
            a,bb=bracket(ROOT,u,v,lo),bracket(ROOT,u,v,hi)
            assert (u,v,lo)==signature or a[1]<=coverage_lower
            assert bb[0]>coverage_upper
            coverage_lower,coverage_upper=bb
            signature=(u,v,hi)
        assert coverage_lower >= H
    return {'passed':True,'left':ROOT,'intervals':[(c['l'],c['h'],len(c['chain'])) for c in components]}

def merge(intervals):
    merged=[]
    for lo,hi in sorted(intervals):
        if merged and lo<=merged[-1][1]:
            merged[-1][1]=max(merged[-1][1],hi)
        else:
            merged.append([lo,hi])
    return merged

results=[verify_document(path) for path in proof_paths]
if len(proof_paths)==4:
    expected_roots={'1211.json':'1211','1212.json':'1212',
                    'bridge-451049931.json':'1212','bridge-451050479.json':'1212'}
    by_name={path.name:result['left'] for path,result in zip(proof_paths,results)}
    assert by_name==expected_roots, 'Missing, duplicate or misidentified reuse proof'
    merged=merge((int(lo),int(hi)) for result in results for lo,hi,_ in result['intervals'])
    assert merged==[[450720882,451050429],[451050436,451125526]], f'Unexpected reuse union: {merged}'
for result in results:
    print(json.dumps(result))
