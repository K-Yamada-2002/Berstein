"""Credit only complete receiver rows strictly before a later logged
initial failure (or progress marker). The pinned original checker walks
all flags in exact sorted row order; each preceding flag finished before
that marker, and every negative result was logged. No partially tested row.
"""
from pathlib import Path
from hashlib import sha256
import json,re,sys
name=sys.argv[1];idx=int(re.match(r'pair(\d+)',name).group(1));a,b,n=json.load(open('ranges.json'))[idx]
f=open('pair-live.plan');[next(f)for _ in range(5)];flags=[tuple(map(int,l.split())) for l in f];assert len(flags)==1167207 and flags==sorted(flags) and len(set(flags))==len(flags)
log=Path(name+'.log').read_bytes();ls=log.decode('ascii').splitlines();assert not any(l.startswith('initial complete ')for l in ls)
fail=[tuple(map(int,l.split()[2:]))for l in ls if l.startswith('initial fail ')];assert fail and fail==sorted(fail) and len(fail)==len(set(fail));S={v for v in flags if a<=v[0]<b};assert len(S)==n and set(fail)<=S
cut=max(v[0]for v in fail);assert a<cut<b
# A complete failure record at a later row is positive evidence of having
# executed the loop fully up to that row. Only full preceding rows count.
P={v for v in S if v[0]<cut};F={v for v in fail if v[0]<cut};assert F<=P
snap=name+'-initial-snapshot';Path(snap+'.log').write_bytes(log);Path(snap+'-pending.txt').write_text(''.join(' '.join(map(str,v))+'\n'for v in sorted(F)))
x=dict(run=name,original=[a,b,n],complete_prefix=[a,cut],selected=len(P),initial_fail=len(F),latest_completed_failure=list(fail[-1]),remaining_range=[cut,b],remaining_selected=n-len(P),log_sha256=sha256(log).hexdigest());Path(snap+'.json').write_text(json.dumps(x,indent=2)+'\n');print(json.dumps(x,indent=2))
