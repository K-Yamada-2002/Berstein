"""Replay the fixed interval. The optional discovery scripts are not executed."""
import base64
import hashlib
import json
import lzma
from pathlib import Path
import subprocess
import sys
import tempfile
from fractions import Fraction as Q

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SRC = ROOT / "research/2026-11-29-evening-palindrome/src"
BASE = ROOT / "research/2026-12-12-adaptive-bins"
BANS = ("1313,3131,21312,31113121,12131113,21113121,12131112,"
        "11131213,31213111,31113122,22131113,311111312,213111113,"
        "111131212,212131111,2111113121,1213111112,2213111213,3121113122")
MASK = "50f4462878acad07d7819a7a20c06daeca5777fef18f2b2e6c405796454549a9"
GRAPH = "fa0dfc0fd789a7ca23da07fbe394cd4bba70efa31debccd0b417f1cd0dc5bb64"
LOW, HIGH = "4.343891466596", "4.3438983"
LEFT, RIGHT = "11132", "122112"
GEOM, BIN, ATOM = 5344, -42, 13
N, W, T, ROWS = 144, 155, 64, 158445613

def run_json(*args,**kwargs):
    return json.loads(subprocess.check_output(args,text=True,**kwargs))

def main():
    assert __debug__, "assertions must be enabled"
    py = [sys.executable, "-B"]
    subprocess.run([*py, ROOT/"scripts/check_upstream.py"], check=True,
                   stdout=subprocess.DEVNULL)
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)
        def run(*a): return subprocess.check_output(a,text=True,cwd=p)
        run(*py,SRC/"generate-selective.py","dec-orig",BANS,"--memory","2",
            "--depth","4","--spine","10","--grid","64","--width","155",
            "--pitch","509/500","--shape-steps","12")
        run(*py,SRC/"bands-atomic.py","dec-orig","dec-atom")
        run(*py,SRC/"add-balanced.py","dec-atom","g","3/2")
        assert hashlib.sha256((p/"g.dat").read_bytes()).hexdigest()==GRAPH
        meta=json.loads((p/"g.json").read_text())
        assert (len(meta["geometry"]), meta["width"],meta["grid"])==(N,W,T)
        parts=sorted(HERE.glob("rows.xz.b64.part-*"))
        assert parts and [t.name for t in parts]==[f"rows.xz.b64.part-{i:02d}" for i in range(len(parts))]
        raw=lzma.decompress(base64.b64decode(b"".join(b"".join(f.read_bytes().split()) for f in parts),validate=True))
        assert len(raw)==8*N*N*W and hashlib.sha256(raw).hexdigest()==MASK
        (p/"rows").write_bytes(raw)

        a,b=str(Q(LOW)),str(Q(HIGH))
        idx=(GEOM*(2*W+1)+BIN+W)*T+ATOM
        row=[a,b,LEFT,RIGHT,GEOM,BIN,ATOM,idx,ATOM]
        chain={"guard_floor":a,"upper":b,"chain":[row]}
        assert json.loads((HERE/"chain.json").read_text())==chain
        (p/"entry.json").write_text(json.dumps({"chain":[row[:8]]}))
        d=json.loads(run(*py,SRC/"audit-input-unfolded.py","g.dat","g.json","entry.json"))
        assert d["concrete_chain_exact_shape"]==1 and d["states"]==N
        s=(SRC/"audit-root-families.mjs").read_text()
        assert s.count("t===32")==1
        (p/"entry.mjs").write_text(s.replace("t===32","t===64"))
        expand=[bytes((x>>i)&1 for i in range(8)) for x in range(256)]
        with (p/"entry.bin").open("wb") as f:
            for i in range(0,len(raw),8*W):
                f.write(b"".join(expand[x] for x in raw[i:i+8*W]))
                f.write(bytes(T*(W+1)))
        e=json.loads(run("node","entry.mjs","g.dat","g.json","entry.bin",HERE/"chain.json",a,b,f"{LEFT}/{RIGHT}"))
        assert e["exact"] and e["claimed_graft_join_exact"]
        (p/"entry.bin").unlink()
        # This checks both independent guard front ends and all padding joins.
        guard=run_json(*py,HERE/"run-extra-guard.py",p/"g.json",LOW,cwd=ROOT)
        assert guard["padding_pairs"]==5776 and guard["window_positions"]==36
        assert Q(LOW)<Q("4.343892032320643313")<Q(HIGH)
        (p/"cuts").write_text(run(*py,BASE/"cuts.py","g.json","16"))
        s=(SRC/"audit-closure.cpp").read_text()
        token="bool condition, const std::string& message"
        assert s.count(token)==1
        (p/"audit-closure.cpp").write_text(s.replace(token,"bool condition, const char* message"))
        src=(BASE/"verify.cpp").read_text()
        assert src.count("n <= 100")==1
        (p/"verify.cpp").write_text(src.replace("n <= 100",f"n <= {N}"))
        run("c++","-std=c++17","-O3","verify.cpp","-o","verify")
        c=json.loads(run("./verify","g.dat","cuts","rows"))
        assert c["rows"]==ROWS and c["failures"]==0
        print(json.dumps(dict(lower=LOW,upper=HIGH,graph_sha256=GRAPH,
             mask_sha256=MASK,geometry=d,entry=e,guard=guard,closure=c),indent=2))

if __name__ == "__main__":
    main()
