"""Generate the supplement without changing either earlier checker."""
from hashlib import sha256
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-28-run"))

from build_run import audit, pin, sources, sub


def source(cross=False):
    core = sources()[0]
    pin(core, "f3824b4d0a7801dc57837e0110cb14d5451e34d2fdfa54c12534f667d9f726d2")
    if cross:
        core = audit(core)
        pin(core, "670d29790b786ef228dcaa19ebe0818fbbc487133f1656275b9f81e761301042")
    # Reuse setup, including the exact same 5,769 cuts. The second
    # executable receives *all* the omissions from the first one.
    a = core.index("    int refused=0,walked=0;")
    b = core.index("} catch(", a)
    core = core[:a] + '''    check(count==2512758&&extra==5769,"wrong trial");
    rescue::supplement(pending,argv[13]);
''' + ('    audit::finish();\n' if cross else '') + core[b:]
    for old, new in (
        ('check(argc==13,"usage: check chart rows bres lowres histories... holes < plan");',
         'check(argc==14,"usage: restart chart rows bres lowres histories... holes pending < plan");'),
        ('struct Test {', '''struct Flag;
Int spent=0;
bool substitute(const Query&,int,int,bool,int,const Path&,const Path&,const Flag&);
bool over_limit(int);
int origin_side,origin_tag;
Range old_shape[2];
extern bool reuse_old;
extern Int matched_old;
struct Test {
    const Flag &alert;
    int side,n;'''),
        ('Test test{x,y,sw?-1-k:k,z,target};', 'Test test{f,side,n,x,y,sw?-1-k:k,z,target};'),
        ('      q.visit(0,0);', '''      q.visit(0,0);
      if(!q.need.empty()){
          int prev=depth;depth=8;reuse_old=true;
          origin_side=side;origin_tag=n;
          old_shape[0]={shape(sides[q.i],q.box.x.a),shape(sides[q.i],q.box.x.b)};
          old_shape[1]={shape(sides[q.j],q.box.y.a),shape(sides[q.j],q.box.y.b)};
          q.visit(0,0);
          reuse_old=false;depth=prev;
          if(q.need.empty())++matched_old;
      }'''),
        ('const Row& escape_row(int id,int bin,const Axis& x,const Axis& y) {',
         '''#include "layers.hpp"
const Row& escape_row(int id,int bin,const Axis& x,const Axis& y) {'''),
        ('    auto a=P[isrc][u],b=P[jsrc][v];\n    static const Row blank;',
         '''    if(reuse_old)return resolved(id,bin,u,v,x,y);
    auto a=P[isrc][u],b=P[jsrc][v];
    static const Row blank;'''),
        ('''      if(local_proof && (hit>2||!(dx||dy||dk)) &&
         local_proof(x,y,b,z,q,w,t,x0,x1,y0,y1))return true;
      if(hit>65000||!(dx||dy||dk)){
          return false;
      }''', '''      if(over_limit(hit))return false;
      bool last=!(dx||dy||dk);
      if(substitute(q,side,n,last,hit,x,y,alert))return true;
      if(last||hit>65000){
          if(last&&local_proof&&local_proof(x,y,b,z,q,w,t,x0,x1,y0,y1))return true;
          cerr<<"stuck "<<q.i<<" "<<q.j<<" "<<q.sign<<" "<<q.low<<" "<<q.high<<" "
              <<shape(sides[q.i],q.box.x.a)<<" "<<shape(sides[q.i],q.box.x.b)<<" "
              <<shape(sides[q.j],q.box.y.a)<<" "<<shape(sides[q.j],q.box.y.b)<<" "<<side<<" "<<n;
          for(auto [l,h]:q.need)cerr<<" "<<l<<" "<<h;
          cerr<<endl;
          return false;
      }'''),
        ('if(local_proof)cerr<<"uncovered "', 'cerr<<"uncovered "'),
        ('#ifndef SHIFT_AS_LIBRARY', '''#include "geometry.hpp"
#include "cover.hpp"
#include "restart.hpp"
#ifndef SHIFT_AS_LIBRARY'''),
    ):
        core = sub(core, old, new)
    return core


def specialization(post=None):
    import json
    if post is None:
        import post

    def brace(x):
        if isinstance(x, (tuple,list)):
            return "{"+",".join(map(brace,x))+"}"
        return json.dumps(x)

    result = [
        "const vector<vector<pair<int,string>>> after="+brace(post.expansions())+";",
        "void put_bans(vector<set<string>>& banwords){",
        "    check(rules.size()==after.size(),\"rule count\");",
        "    auto put=[&](int k,set<int> s,string t,string w,string b){",
        "        auto& r=rules.at(k);",
        "        string a=r.activated?(r.start==21?\"1\":\"2\"):\"\";",
        "        check(s==r.source&&t==a&&w==r.core&&b==r.post&&r.alternatives.empty(),\"old rule\");",
        "        for(auto& [i,p]:after.at(k)){",
        "            check(s.count(i),\"specialized source\");",
        "            banwords.at(i).insert(t+w+b+p);",
        "        }",
        "    };",
    ]
    for k,row in enumerate(post.old.SIMPLE):
        result.append(f"    put({k},"+",".join(map(brace,row))+");")
    result.extend(["}","void verify_graph(){"])
    nodes,edges = post.graph()
    step = {(i,d):j for i,d,j in edges}
    assert len(step) == len(edges)
    result.append("    const vector<pair<int,vector<string>>> states = "+brace(nodes)+";")
    result.append("    const vector<array<int,3>> edges = "+brace([
        [step.get((i,d),-1) for d in (1,2,3)] for i in range(len(nodes))])+";")
    result.extend([
        "    check(G.size()==states.size()&&G.size()==edges.size(),\"size\");",
        "    for(size_t i=0;i<G.size();++i){",
        "        check(G[i].i==states[i].first&&G[i].live==states[i].second,\"state\");",
        "        check(G[i].next==edges[i],\"edges\");",
        "    }",
        "}",
    ])
    return "\n".join(result)



def check_reuse(text):
    """The second visit can call earlier responses to whole-cell cuts.

    For old hands verify the open tests separately. At trim() the
    extra sweep compares the fractional cuts still subtracted there.
    The first visit and all source tests keep the original audit.
    """
    text = sub(text, 'namespace audit {',
               'namespace repeat_check { extern Int whole; }\nnamespace audit {')
    text = sub(text, 'const Pieces& actual, IsBanned banned){',
               'const Pieces& actual, IsBanned banned, bool second_visit=false){')
    text = sub(text,
               '    for(auto [z,h,n]:hist.bans[id])if(banned(h,n))bad.push_back(lookup(id,z,h,n));',
               '''    for(auto [z,h,n]:hist.bans[id])if(banned(h,n)){
        auto cut=lookup(id,z,h,n);
        if(second_visit&&cut.second-cut.first==1024){
            for(auto r:runs)if(r.lo<=z*Q&&r.hi>z*Q){
                ++repeat_check::whole;break;
            }
        }else bad.push_back(cut);
    }''')
    text = sub(text, '        return hist.before(p,n)>=-1;\n    });',
               '        return hist.before(p,n)>=-1;\n    },reuse_old);')
    insert = 'const Row& escape_row(int id,int bin,const Axis& x,const Axis& y) {'
    text = sub(text, insert, (HERE/'repeat.hpp').read_text()+'\n'+insert)
    text = sub(text, '    if(reuse_old)return resolved(id,bin,u,v,x,y);',
               '''    if(reuse_old){
        const auto& row=resolved(id,bin,u,v,x,y);
        repeat_check::verify(id,bin,u,v,row);
        return row;
    }''')
    text = sub(text, '        setup(j);level(remaining);',
               '''        setup(j);level(remaining);
        repeat_check::pending.clear();
        for(auto &item:remaining){
            auto &f=item.flag;
            repeat_check::pending[f.id].push_back({f.z,f.side,f.rule,f.count,item.variant});
        }''')
    return sub(text, '    audit::finish();',
               '    repeat_check::finish();\n    audit::finish();')


def write(root, cross=False):
    text = source(cross)
    for name in ("layers", "geometry", "cover", "restart"):
        text = sub(text, f'#include "{name}.hpp"', (HERE / f"{name}.hpp").read_text())
    text = sub(text, '#include "specialization.inc"', specialization())
    if cross:
        text = check_reuse(text)
    out = root / "supplement.cpp"
    out.write_text(text)
    return out


if __name__ == "__main__":
    path = write(Path(sys.argv[1]), "--cross" in sys.argv[2:])
    print(sha256(path.read_bytes()).hexdigest())
