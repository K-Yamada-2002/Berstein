"""Derive a faster discovery pass from #88's compact search. Not a proof."""
from pathlib import Path
import sys
s = Path(sys.argv[1]).read_text()

def sub(a,b):
    global s
    assert s.count(a)==1
    s=s.replace(a,b)

# Compensate shared endpoints by trying both extreme 2x2 transports.
sub("Sample at(", """Integer lower(const Side& side,int u,int a,int v,int b) {
    auto x=side.transitions[u].endpoint;
    auto y=side.transitions[v].endpoint;
    auto f=[&](int i,int j){return side.delta(x[i],y[j]).lower;};
    auto val=[&](int t){
        return (64-a-b+t)*f(0,0)+(b-t)*f(0,1)+(a-t)*f(1,0)+t*f(1,1);
    };
    Integer z=max(val(max(0,a+b-64)),val(min(a,b)));
    return z>=0 ? z/64 : -1-((-1-z)/64);
}

Sample at(""")
sub("if (!cuts.empty()) prepare_differences(side);", """if (!cuts.empty()) {
            prepare_differences(side);
            for (auto t:side.differences) require(t.lower> -4*unit && t.lower<4*unit,"bound");
        }""")
sub("""        Integer t=unit/atoms*a.j, s=unit/atoms*b.j;
        Integer u=endpoint_difference(chart.sides[g/n],{a.u,t},{b.u,s}).lower;
        Integer v=endpoint_difference(chart.sides[g%n],{a.v,t},{b.v,s}).lower;""",
"""        Integer u=lower(chart.sides[g/n],a.u,a.j,b.u,b.j);
        Integer v=lower(chart.sides[g%n],a.v,a.j,b.v,b.j);""")
sub("            while (pos<atoms && ge(front,at(x,y,pos+1))) pos++;","""            int end=min(64,int(64*score(front)/(x.size[0]+r*y.size[0])+1e-8));
            while(end>pos && !ge(front,at(x,y,end))) --end;
            pos=max(pos,end);""")
sub("if (it%8==0)", "if (it%4==0)")
sub("parts=stoi(argv[5]);","parts=stoi(argv[5]); require(parts==16,\"parts\");")
sub("return x<0 ? -1-((-1-x)/parts) : x/parts;", "return x<0 ? -1-((-1-x)/16) : x/16;")
sub("    prepare();","    require(skew==0 && !cuts.empty(),\"exact-grid repair only\");\n    prepare();")
print(s,end="")
