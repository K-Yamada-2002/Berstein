"""Materialize a candidate. Prove the two inclusions and exhaust the new obligations."""
from hashlib import sha256
from pathlib import Path
import sys

from reserve import HERE, entries, scan, sub
import build_trim
import cuts

OLD = scan.old


def rows(data):
    return [tuple(map(int,s.split())) for s in data.splitlines() if s.strip()]


def routes():
    result = {-1:(0,-1)}
    base = 0
    for j,header in enumerate(OLD.n.headers()):
        word = header.split()[1]
        for k in range(len(word)+1):
            result[base+k] = j,k
        base += 1+len(word)+1+len(OLD.SIMPLE[5][2])
    assert [u for u,(j,k) in result.items() if k==0] == [0,13,28,43,57,71,85]
    return result


def assemble(edit_data, pending):
    reserved = set(entries())
    initial = rows(cuts.edited())
    first = {line[:5]:line[5:] for line in initial}
    assert len(first)==len(initial)==5772
    end = first.copy()
    starts = routes()
    changes = []
    for i,z,h,tag,l,r in rows(edit_data):
        assert (i,z) in reserved and i!=62405 and h in (0,1)
        assert tag>=0 or (tag,h)==(-1,0)
        assert 0 <= l < r <= 1024
        j,k = starts[tag]
        key = i,z,h,j,k
        assert key not in end or (l<=end[key][0] and end[key][1]<=r)
        assert end.get(key)!=(l,r)
        end[key] = l,r
        changes.append((i,z,h,tag,-2))
    # Independently recover *all* the changes from the endpoint data.
    assert first.keys()<=end.keys()
    inv = {jk:tag for tag,jk in starts.items()}
    assert len(inv)==len(starts)
    actual = []
    for key,(l,r) in end.items():
        if first.get(key)==(l,r):
            continue
        if key in first:
            assert l<=first[key][0]<first[key][1]<=r
        i,z,h,j,k = key
        assert (i,z) in reserved
        actual.append((i,z,h,inv[j,k],-2))
    assert sorted(changes)==sorted(actual)
    before = rows(pending)
    assert len(set(before))==len(before)
    jobs = before+[x for x in changes if x not in before]
    assert set(before)|set(actual)==set(jobs) and len(set(jobs))==len(jobs)
    def dump(a):
        return "".join(" ".join(map(str,line))+"\n" for line in a).encode("ascii")
    return dump([key+end[key] for key in sorted(end)]),dump(jobs),len(changes)


def prepare(root, edits, baseline):
    a,b,count = assemble(edits.read_bytes(),baseline.read_bytes())
    holes,pending = root/"selected",root/"combined"
    holes.write_bytes(a)
    pending.write_bytes(b)
    meta = dict(histories=scan.history(holes),edits=count,
                jobs=list(build_trim.sizes(pending)),sha256=sha256(b).hexdigest())
    return holes,pending,meta


def write(root, pending, count, cross=False):
    out = build_trim.write(root,pending,cross)
    code = sub(out.read_text(),"&&extra==5772,",f"&&extra=={count},")
    dest = root/"cover.cpp"
    dest.write_text(code)
    return dest


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    root,edits,baseline = map(Path,sys.argv[1:4])
    holes,pending,info = prepare(root,edits,baseline)
    count = info["histories"]["exclusions"]
    path = write(root,pending,count,"--cross" in sys.argv[4:])
    print(count,info["edits"],info["jobs"],info["sha256"],sha256(path.read_bytes()).hexdigest())
