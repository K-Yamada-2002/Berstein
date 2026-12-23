from pathlib import Path
import hashlib,json,re,sys
scope=34**2
stride=281*32
mask=Path(sys.argv[2]).read_bytes()
assert len(mask)==scope*stride and hashlib.sha256(mask).hexdigest()=="a0e5ff07122e273c5a6b838f144e1d56556c581234e0296a3ecd277a959bb976"
assert all(b in (0,1) for b in set(mask))
done=bytearray(scope)
accepted=0; receipts=[]
for p in sorted(Path(sys.argv[1]).glob("range-*.pass")):
    lo,hi=map(int,re.fullmatch(r"range-(\d+)-(\d+)",p.stem).groups())
    assert 0<=lo<hi<=scope and not any(done[lo:hi]), p
    result=re.fullmatch(r"accepted through (\d+): (\d+) cells, (\d+) adopted rows, elapsed_ms=(\d+); grouped=true(?:; memo=true)?\n?",p.read_text())
    assert result, p
    g,c,r,ms=map(int,result.groups())
    rows=mask[lo*stride:hi*stride]
    expected=sum(rows)
    cells=sum(any(rows[i:i+32]) for i in range(0,len(rows),32))
    assert g==hi-1 and r==expected and c==cells,(p,c,cells,r,expected)
    assert p.with_suffix(".lean").read_text().endswith(p.read_text())
    x=json.loads(p.with_suffix(".export").read_text().splitlines()[-1])
    assert x["passed"] and x["geometry_range"]==[lo,hi] and x["adopted_rows"]==r

    done[lo:hi]=bytes([1])*(hi-lo); accepted+=r
    receipts.append(dict(geometry_range=[lo,hi],rows=r,cells=c,lean_ms=ms,memo_replay="memo=true" in p.read_text()))
if len(sys.argv)>3:
    assert sys.argv[3]=="--queue"
    q=[]; lo=0
    while lo<scope:
        if done[lo]: lo+=1; continue
        hi=lo+1
        while hi<scope and hi-lo<12 and not done[hi]:hi+=1
        q.append((sum(mask[lo*stride:hi*stride]),lo,hi))
        lo=hi
    # Heaviest first; the exporter and checker can also check zero-active slabs
    # by merging them into an adjacent shard; frozen length-four has no such slab.
    assert all(n for n,_,_ in q)
    for _,lo,hi in sorted(q,reverse=True)[:int(sys.argv[4])]:print(lo,hi)
else:
    assert sum(mask)==7890579
    print(json.dumps(dict(full_successor_replay=all(done),geometry_count=sum(done),scope=scope,
        adopted_rows_accepted=accepted,adopted_rows_total=7890579,full_kernel_reduction=False,shards=receipts),indent=2))
