#!/usr/bin/env python3
"""Aggregate completed batch receipts, not partial process prefixes.
Run in the 30 December replay directory; no mathematical checks are
replaced by this bookkeeping. A receipt is tied to IDs, traces and
the exact native logs. Complete selected covers require repaired or
clear/bank acceptance, not merely geometric closure."""
import hashlib,json,re
from pathlib import Path as P
def sha(p):
    with P(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(P(p).read_text())
def ids(p):return list(map(int,P(p).read_text().split()))
def ok(p):return P(p).exists() and P(p).read_text().strip()=='0'
def receipt(p):
    j=read(p)
    for f,h in j['sha256s'].items():assert sha(f)==h,(f,'hash')
    return j
def disjoint(*sets):return sum(map(len,sets))==len(set().union(*sets))
def repair_receipts(pattern):
    found=set(); out=[]
    for log in sorted(P('.').glob(pattern)):
        pre=str(log).removesuffix('.lean.log')
        if not ok(pre+'.lean.exit'):continue
        f=P(pre+'.success.ids')
        if not f.exists():
            # Earlier ordinary runs had exact all-success IDs.
            f=P(pre+'.ids')
            if not f.exists():f=P(pre.replace('.repair','.repair')+'.ids')
        if not f.exists():continue
        ii=ids(f)
        m=re.search(r'rows := (\d+)',log.read_text())
        assert m and int(m.group(1))==len(ii),(pre,len(ii))
        assert len(ii)==len(set(ii))
        # Same repaired row may have multiple attempted traces; union
        # only accepted witnesses.
        found.update(ii)
        out.append(dict(prefix=pre,rows=len(ii),ids_sha256=sha(f),trace_sha256=sha(pre+'.trace'),log_sha256=sha(log)))
    return found,out
def range_summary(kind):
    src=ids('rank06.ids' if kind=='rank06' else 'ordinary.ids')
    checked=set(); clear=set(); bank=set(); repair=set(); batches=[]
    if kind=='rank06':
        files=P('r6safe').glob('rank06-*.safe.json')
        fixed,rep=repair_receipts('rank06-repair-*.lean.log')
        for f in sorted(files):
            j=read(f); b=f.name.removesuffix('.safe.json')
            g=receipt(b+'.receipt.json')
            assert sha(b+'.receipt.json')==j['geometry_receipt_sha256']
            assert sha(b+'.trace.zst')==j['trace_sha256']
            ii=ids(b+'.ids'); assert ii==src[j['start']:j['end']]
            sets=[set(ids(P('r6safe')/(b+'.'+k+'.ids'))) for k in ['clear','bank','repair']]
            for k in ['clear','bank']:
                p=P('r6safe')/(b+'.'+k)
                if not ids(str(p)+'.ids'):
                    assert k not in j['receipt'];continue
                assert sha(str(p)+'.ids')==j['receipt'][k]['id_sha256']
                assert sha(str(p)+'.lean.log')==j['receipt'][k]['log_sha256']
            assert disjoint(*sets) and set(ii)==set.union(*sets)
            assert not checked.intersection(ii)
            checked.update(ii); clear.update(sets[0]);bank.update(sets[1]);repair.update(sets[2])
            batches.append(dict(start=j['start'],end=j['end'],geometry_sha256=sha(b+'.receipt.json'),safe_sha256=sha(f),counts=j['counts']))
    else:
        fixed,rep=repair_receipts('ordinary-*-repair.lean.log')
        # First two ranges were previously fully accepted; exact successful
        # ids and hashes verified in the first-phase published receipt.
        for b in ['ordinary-0-5000','ordinary-5000-25000']:
            ii=ids(b+'.ids');lo,hi=map(int,b.split('-')[1:])
            assert ii==src[lo:hi]
            for phase in ['lean','clear','bank']:
                assert ok(b+'.'+phase+'.exit')
            s=[set(ids(b+'.'+k+'.ids')) for k in ['clear','bank','repair']]
            assert set(ii)==set.union(*s) and disjoint(*s)
            checked.update(ii);clear.update(s[0]);bank.update(s[1]);repair.update(s[2]);fixed.update(s[2])
            assert ok(b+'.repair.lean.exit') and re.search(r'rows := '+str(len(s[2]))+r'\b',P(b+'.repair.lean.log').read_text())
            batches.append(dict(start=lo,end=hi,counts=dict(zip(['clear','bank','repair'],map(len,s))),geometry_log_sha256=sha(b+'.lean.log'),trace_sha256=sha(b+'.trace.zst'),repair_log_sha256=sha(b+'.repair.lean.log')))
        for f in sorted(P('.').glob('ordinary-*.receipt.json')):
            j=receipt(f); b=f.name.removesuffix('.receipt.json')
            if b in ["ordinary-0-5000","ordinary-5000-25000"]: continue
            ii=ids(b+'.ids');assert ii==src[j['start']:j['end']]
            s=[set(ids(b+'.'+k+'.ids')) for k in ['clear','bank','repair']]
            assert disjoint(*s) and set(ii)==set.union(*s)
            assert not checked.intersection(ii)
            checked.update(ii);clear.update(s[0]);bank.update(s[1]);repair.update(s[2])
            batches.append(dict(start=j['start'],end=j['end'],geometry_sha256=sha(f),counts=j['counts']))
        # Evidence from earlier group repair output uses old filename.
        p=P('ordinary-25000-105000')
        if ok(str(p)+'.repair.lean.exit'):
            f=str(p)+'.repair.ids'
            ii=ids(f); assert int(re.search(r'rows := (\d+)',P(str(p)+'.repair.lean.log').read_text()).group(1))==len(ii)
            fixed.update(ii)
            rep.append(dict(prefix=str(p)+'.repair',rows=len(ii),ids_sha256=sha(f),trace_sha256=sha(str(p)+'.repair.trace'),log_sha256=sha(str(p)+'.repair.lean.log')))
    assert disjoint(clear,bank,repair)
    assert checked==clear|bank|repair
    accepted=clear|bank|(repair&fixed)
    return dict(source_total=len(src),source_sha256=sha('rank06.ids' if kind=='rank06' else 'ordinary.ids'),geometry=len(checked),selected_safe=len(accepted),clear=len(clear),bank=len(bank),repairs=len(repair&fixed),unresolved=sorted(repair-fixed),batches=sorted(batches,key=lambda x:x['start']),repair_receipts=rep)
if __name__=='__main__':
    j={k:range_summary(k) for k in ['rank06','ordinary']}
    P('aggregate31.json').write_text(json.dumps(j,indent=2)+'\n')
    print({k:{a:b for a,b in v.items() if a not in ['batches','repair_receipts','unresolved']}|{'unresolved':len(v['unresolved'])} for k,v in j.items()})
