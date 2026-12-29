"""Derive the ordinary scan for three sets of activating states and two cores."""
from hashlib import sha256
from pathlib import Path
import sys

from pair_plan import HERE, RULES
from build_run import audit, pin, sources as original, sub


def substitute(code):
    changes = (
        ("constexpr int guarded_rule=5;","constexpr int guarded_rule=0;"),
        ("if(enhanced && (f.rule==guarded_rule||f.rule==8))",
         "if(enhanced && f.rule==guarded_rule)"),
        ("if((f.rule==5||f.rule==8) && !enhanced)","if(f.rule==guarded_rule && !enhanced)"),
        ("rules.size()==11","rules.size()==3"),
        ("hist.init(j,start,w,r.core);",'hist.init(j,start,w,r.core+"3");'),
        ('''    check(rules[8].activated && rules[8].source==r.source &&
          rules[8].start==r.start && rules[8].core==r.core.substr(0,8) &&
          rules[8].post=="2","shared histories");''',
         '''    check(r.start==17 && r.core=="11312112" && r.post.empty(),"first path");
    check(rules[1].activated && rules[1].source==set<int>({11,13,22,30,31,33}) &&
          rules[1].start==17 && rules[1].core==r.core && rules[1].post.empty(),"other origins");
    check(rules[2].activated && rules[2].source==set<int>({7,18,19,20}) &&
          rules[2].start==21 && rules[2].core=="21311231" && rules[2].post.empty(),"second path");
    for(const auto& q:rules)check(q.alternatives.empty(),"unexpected alternatives");'''),
        ("// Rules 6 and 9 use the same 7 histories. Rule 9 retains its post.",
         "// Rule zero uses the seven histories. Preserve the old route indices."),
    )
    for a,b in changes:
        code = sub(code,a,b)
    return code


def sources(cross=False):
    a,b = original()
    pin(a,"f3824b4d0a7801dc57837e0110cb14d5451e34d2fdfa54c12534f667d9f726d2")
    pin(b,"96a95c36e1ed4ef48c895642be2d1ec7c83de35fd7dff6532d88d8cb2eb5b985")
    a = substitute(audit(a) if cross else a)
    a = sub(a,"f.rule!=guarded_rule && f.rule!=8 && !replace_flag(f)",
            "f.rule!=guarded_rule && !replace_flag(f)")
    a = sub(a,"j=0;(f.rule==guarded_rule||f.rule==8) && j<7","j=0;f.rule==guarded_rule && j<7")
    for old,new in (
        ("rules.at(5).core",'rules.at(0).core+"3"'),
        ("{-6,rules[5].core.substr(0,k)}","{-1,rules[0].core.substr(0,k)}"),
        ("for(int j:{4,5,7,8,9,10})","for(int j:{0,1,2})"),
        ("(j==7||j==9)?'1':'2'","j==2?'1':'2'"),
    ):
        b = sub(b,old,new)
    return a,b


def first_four(code):
    # Hand all remaining cells to the supplement after the first
    # four ordinary passes. Keep the complete list of open flags.
    return sub(code, """{16,12,5,1},
          {16,12,4,0},{32,14,4,1},{64,16,4,1}""","{16,12,5,1}")


def write(root,cross,full=False):
    out = root/"main.cpp",root/"forward.cpp"
    main,forward = sources(cross)
    for path,src in zip(out,(main if full else first_four(main),forward)):
        path.write_text(src)
    return out


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    for p in write(Path(sys.argv[1]),"--cross" in sys.argv[2:],"--full" in sys.argv[2:]):
        print(p.name,sha256(p.read_bytes()).hexdigest())
