"""Audit packaged native first-band receipts against the exact first-rank input.
Usage: python3 audit-receipt-package.py /fixed/first-rank.txt
The recorded checker executions are operational evidence; this audit does
not replace re-emission and actual native replay of every certificate.
"""
from pathlib import Path
import hashlib, json, re, sys

here = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()
pins = json.loads((here/'runtime-pins.json').read_text())
source = Path(sys.argv[1])
assert sha(source.read_bytes()) == pins['first-rank.txt']
expected = {r: {} for r in range(1,14)}
for line in source.open():
    r, i, *a = map(int,line.split())
    assert i not in expected[r]
    expected[r][i] = sum(b-a for a,b in zip(a[::2],a[1::2]))
want = {}
for r, data in expected.items():
    ordered = sorted(data)
    for j in range(0,len(ordered),32768):
        want[f'rank{r:02}-{j//32768:03}'] = ordered[j:j+32768]
tot = {r: dict(rows=0,atoms=0,boxes=0,donors=0,leaves=0,splits=0,batches=0) for r in range(1,14)}
seen = set()
for packfile in sorted(here.glob('rank-receipts-*.jsonl')):
    for line in packfile.open():
        pack = json.loads(line)
        rec, e, l = pack['receipt'], pack['emitter_log'], pack['lean_log']
        assert rec['pins'] == pins
        r, batch = rec['rank'], rec['batch']
        assert batch not in seen and batch.startswith(f'rank{r:02}-')
        ids = want[batch]
        assert rec['ids_sha256'] == sha(''.join(f'{i}\n' for i in ids).encode())
        assert rec['emitter_log_sha256'] == sha(e.encode())
        assert rec['lean_log_sha256'] == sha(l.encode())
        ej = json.loads(e.splitlines()[-1])
        assert ej['cells'] == len(ids) == rec['rows'] and ej['failures'] == 0
        assert ej['atoms'] == sum(expected[r][i] for i in ids)
        m = re.search(r'rows\s*:=\s*(\d+),\s*boxes\s*:=\s*(\d+),\s*donors\s*:=\s*(\d+),\s*leaves\s*:=\s*(\d+),\s*splits\s*:=\s*(\d+)', l)
        keys = ('rows','boxes','donors','leaves','splits')
        assert m and list(map(int,m.groups())) == [rec[k] for k in keys]
        for k in keys:
            tot[r][k] += rec[k]
        tot[r]['atoms'] += ej['atoms']
        tot[r]['batches'] += 1
        seen.add(batch)
for r in tot:
    d = tot[r]; d['expected_rows'] = len(expected[r]); d['expected_atoms'] = sum(expected[r].values())
    d['missing_rows'] = d['expected_rows'] - d['rows']
    d['complete'] = d['missing_rows'] == 0
    if d['complete']:
        assert d['atoms'] == d['expected_atoms']
out={'ranks':tot,'accepted_records':sum(d['rows'] for d in tot.values()),
     'accepted_atoms':sum(d['atoms'] for d in tot.values()),
     'accepted_donors':sum(d['donors'] for d in tot.values()),
     'complete':seen==set(want)}
assert json.loads(json.dumps(out)) == json.loads((here/'audit-summary.json').read_text())
print(json.dumps(out,indent=2))
