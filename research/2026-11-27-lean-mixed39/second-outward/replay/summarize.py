from pathlib import Path
import hashlib,json,re,sys
scope=110**2
stride=281*32
mask=Path(sys.argv[2]).read_bytes()
assert len(mask)==scope*stride and hashlib.sha256(mask).hexdigest()=="686567831366041036b5df2878cafe1ee4db15e578352525f29e7f01f91caa43"
assert all(b in (0,1) for b in set(mask))
done=bytearray(scope)
accepted=0; receipts=[]
for p in sorted(Path(sys.argv[1]).glob("range-*.pass")):
    lo,hi=map(int,re.fullmatch(r"range-(\d+)-(\d+)",p.stem).groups())
    assert 0<=lo<hi<=scope and not any(done[lo:hi]), p
    result=re.fullmatch(r"accepted through (\d+): (\d+) cells, (\d+) adopted rows, elapsed_ms=(\d+); grouped=true\n?",p.read_text())
    assert result, p
    g,c,r,ms=map(int,result.groups())
    rows=mask[lo*stride:hi*stride]
    expected=sum(rows)
    cells=sum(any(rows[i:i+32]) for i in range(0,len(rows),32))
    assert g==hi-1 and r==expected and c==cells,(p,c,cells,r,expected)
    assert p.with_suffix(".lean").read_text().endswith(p.read_text())
    exported=json.loads(p.with_suffix(".export").read_text().splitlines()[-1])
    assert exported["passed"] and exported["geometry_range"]==[lo,hi]
    assert exported["adopted_rows"]==r and exported["adopted_cells"]==c

    done[lo:hi]=bytes([1])*(hi-lo); accepted+=r
    receipts.append(dict(geometry_range=[lo,hi],rows=r,cells=c,lean_ms=ms))
if len(sys.argv)>3:
    assert sys.argv[3]=="--queue"
    q=[]; lo=0
    while lo<scope:
        if done[lo]: lo+=1; continue
        hi=lo+1
        while hi<scope and hi-lo<32 and not done[hi]:hi+=1
        q.append((sum(mask[lo*stride:hi*stride]),lo,hi))
        lo=hi
    # Heaviest first; the exporter and checker can also check zero-active slabs
    # by merging them into an adjacent shard; frozen #53 has no such slab.
    assert all(n for n,_,_ in q)
    for _,lo,hi in sorted(q,reverse=True)[:int(sys.argv[4])]:print(lo,hi)
else:
    assert sum(mask)==7130815
    print(json.dumps(dict(full_successor_replay=all(done),geometry_count=sum(done),scope=scope,
        adopted_rows_accepted=accepted,adopted_rows_total=7130815,full_kernel_reduction=False,shards=receipts),indent=2))
