"""Adjust finite horizons in the two previously reviewed split tests."""
from hashlib import sha256
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("assertions required")
HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / "theory/verified/2026-12-28-ordered-bands"


def derive(name, fingerprint, edits):
    data = (SRC / f"{name}.cpp").read_bytes()
    assert sha256(data).hexdigest() == fingerprint
    source = data.decode()
    for old, new in edits + [
        ("4127328000000LL", "4127328000000000000LL"),
        ("4216371000000LL", "4216371000000000000LL"),
    ]:
        assert source.count(old) == 1, old
        source = source.replace(old, new)
    return source


PARAMS = {
    "normal": (288, 16, 14, 32, 0),
    "long": (768, 24, 27, 40, 0),
    "extend": (144, 16, 14, 32, 16),
    "deep": (768, 24, 27, 40, 24),
    "exit": (384, 24, 27, 40, 24),
}


def prepare(work, mode):
    h, k, m, r, look = PARAMS[mode]
    main_edits, proof_edits = [], []
    if mode == "exit":
        main_edits = [
            ("for(int i=0;i<int(p.size());++i)if(height(b+p.substr(0,i),s,tail2)<l){",
             """for(int d:{0,1,3})for(int i=0;i<int(p.size());++i)
        if(height(b+p.substr(0,i)+(d?to_string(d):""),s,tail2)<l){"""),
            ("end=i;", "end=i+d*int(p.size());"),
        ]
        proof_edits = [
            ("end<int(p.size())", "end<4*int(p.size())"),
            ("safe(left,many+p.substr(0,end),{t2,t2+1},lower);",
             """int n=int(p.size());
        string exit_path=many+p.substr(0,end%n);
        if(end>=n)exit_path+=char('0'+end/n);
        safe(left,exit_path,{t2,t2+1},lower);"""),
        ]
    work.mkdir(parents=True, exist_ok=True)
    check = derive("check", "93127d00798a3d62f3b4d7fdb98429a46df6a2567bb34b33831d2c0be1178631", [
        ("unit=Q/1000000000000LL", "unit=1"),
        ("R=32,H=128,K=16", f"R={r},H={h},K={k}"),
        ("b*unit+1,12,", f"b*unit+1,{m},"),
        ("grain=125000;", "grain=1;"),
        ("if(w.size()==H)return true;",
         f"if(w.size()==H)return possible(u,t,{look});"),
    ] + main_edits)
    inspect = derive("inspect", "5558162ed350d23dc8ddc2eeddcb94424b7e0f93414838022439888a581837f2", [
        ("rate=2000000;", "rate=2;"),
        ("later?16:127-j", f"later?{k}:{h-1+look}-j"),
        ("past.size()<12", f"past.size()<{m}"),
        ("upper,127)", f"upper,{h-1+look})"),
        ("p.size()<=42", f"p.size()<={h//3}"),
        ("a.size()+32+p.size()<=128", f"a.size()+{r}+p.size()<={h}"),
        ("seq.size()<128", f"seq.size()<{h}"),
        ("seq.substr(0,128)", f"seq.substr(0,{h})"),
        ("// 32 digits", f"// {r} digits"),
        ("many.size()<32", f"many.size()<{r}"),
        ("many.size()-32", f"many.size()-{r}"),
    ] + proof_edits)
    (work / "check.cpp").write_text(check)
    (work / "inspect.cpp").write_text(inspect)


if __name__ == "__main__":
    assert len(sys.argv) == 3 and sys.argv[2] in PARAMS
    prepare(Path(sys.argv[1]), sys.argv[2])
