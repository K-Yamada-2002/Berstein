"""Account for executed Lean receipts, not a substitute for Lean checking."""
import json,re,sys
from hashlib import sha256
from pathlib import Path
gcount,bins,types=3844,281,32
root=Path(sys.argv[1])
data=root/'fixture'
logs=root/'logs'
frozen=(data/'adopted.bin').read_bytes()
assert len(frozen)==gcount*bins*types
assert sha256(frozen).hexdigest()=='83cc1146dab7d0804b6614a05f18d0bc4724a1bcc2d18ab54df69960f1753b7b'
assert set(frozen)=={0,1}
expected=[]
for i in range(gcount):
    row=frozen[i*bins*types:(i+1)*bins*types]
    expected.append((row.count(1),sum(1 in row[b*types:(b+1)*types] for b in range(bins))))
covered={}
shards=[]
for p in sorted(logs.glob('sweep-*.pass'),key=lambda p:int(p.stem.split('-')[-1])):
    n=int(p.stem.split('-')[-1])
    compiler=logs/f'sweep-{n}.lean'
    exporter=logs/f'sweep-{n}.export'
    # A duplicate export can be in progress while the previous receipt is
    # still on disk. Only account for a completed exporter followed by a
    # newer full Lean replay followed by its completion marker.
    if not (exporter.is_file() and compiler.is_file() and exporter.stat().st_mtime_ns <= compiler.stat().st_mtime_ns <= p.stat().st_mtime_ns):
        continue
    report_lines=exporter.read_text().splitlines()
    if not report_lines:
        continue
    r=json.loads(report_lines[-1])
    if "passed" not in r:
        continue
    assert r['passed'] and r['failed_cells']==0

    left,right=r['geometry_range']
    assert left==n and left<right<=gcount
    re_run=re.compile(r'accepted through (\d+): (\d+) cells, (\d+) adopted rows, elapsed_ms=(\d+)(?:; grouped=(true|false))?')
    lines=compiler.read_text().splitlines()
    assert lines[0]=='preflight: 62 states, 511 extensions, 281 ratio bins, 34565248 bitmap bytes'
    receipts=[m.groups() for line in lines[1:] if (m:=re_run.fullmatch(line))]
    assert len(receipts)==len(lines)-1==right-left,(left,len(receipts),len(lines),right)
    mode=None
    total=ncells=0
    for g,(g1,c,b,ms,group) in zip(range(left,right),receipts,strict=True):
        assert int(g1)==g and g not in covered
        count,cells=expected[g]
        total+=count
        ncells+=cells
        assert (int(c),int(b))==(ncells,total),(g,int(c),int(b),ncells,total)
        group=group=='true'
        if mode is not None: assert group==mode
        mode=group
        f=data/'tape'/f'geometry_{g}.bin'
        covered[g]=sha256(f.read_bytes()).hexdigest()
    assert total==r['adopted_rows'] and ncells==r['adopted_cells']
    shards.append(dict(geometry_range=[left,right],adopted_rows=total,cells=ncells,
      input_exporter_seconds=r.get('seconds'),lean_elapsed_ms=int(receipts[-1][3]),
      mode="grouped" if mode else "ungrouped",transcript_sha256=sha256(compiler.read_bytes()).hexdigest()))
missing=[]
for i in range(gcount):
    if i in covered:continue
    if missing and missing[-1][1]==i:missing[-1][1]+=1
    else:missing.append([i,i+1])
manifest=''.join(f'{covered[i]}  geometry_{i}.bin\n' for i in sorted(covered))
result=dict(verified_geometries=len(covered),total_geometries=gcount,
    verified_adopted_rows=sum(s['adopted_rows'] for s in shards),
    total_adopted_rows=frozen.count(1),verified_active_bins=sum(s['cells'] for s in shards),
    complete=not missing,missing=missing,shards=shards,
    tape_manifest_sha256=sha256(manifest.encode()).hexdigest())
if len(sys.argv)==3:
    Path(sys.argv[2]).write_text(manifest)
print(json.dumps(result,indent=2))
