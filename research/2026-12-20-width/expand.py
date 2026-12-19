"""Expand iris to a uniform 560-bin input for the pre-partition verifier."""
from hashlib import sha256
import json
import lzma
from pathlib import Path
import sys

from chart import Chart, ratio_cuts

HERE = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    out = Path(sys.argv[1])
    out.mkdir()
    cfg = json.loads((HERE/"iris.json").read_text())
    raw = (HERE/"iris.txt.xz").read_bytes()
    assert sha256(raw).hexdigest()==cfg["sha256"]
    scale = cfg["scale"]
    assert cfg["slots"]==4 and cfg["ratio_parts"]==64
    c = Chart(tuple(cfg["bans"]),4*cfg["width"],cfg["grid"],scale)
    assert ratio_cuts(c.width,16,scale)==ratio_cuts(cfg["width"],64,scale)
    c.write(out/"chart",16)
    count = 0
    with (out/"rows").open("x") as f:
        for line in lzma.decompress(raw).splitlines():
            data = iter(map(int,line.split()))
            l = 0
            while l<4:
                h,n = next(data),next(data)
                assert l<h<=4 and n>=0
                row = " ".join(str(next(data)) for _ in range(2*n))
                for _ in range(l,h):
                    print(row,file=f)
                    count += 1
                l = h
            assert next(data,None) is None
    assert count==2*c.n*c.n*c.width


if __name__=="__main__":
    main()
