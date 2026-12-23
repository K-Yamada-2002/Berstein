"""Emit the fixed verifier with a capped dependency traversal for one row."""
import sys
from pathlib import Path
s=Path(sys.argv[1]).read_text()
s=s[:s.index("int main(int argc,char **argv)")]
s="#include <set>\n#include <map>\n"+s
key="struct Box {"
assert s.count(key)==1
s=s.replace(key,r'''using Cell=tuple<int,int,int>;
vector<Cell> deps;
long long hops=0, chains=0, spines=0;
bool trim=false;
struct Box {''')
key="        return span_mask(a,b);"
assert s.count(key)==1
print(s.replace(key,r'''
        chains++;
        hops+=path.size();
        auto chosen=path;
        if(trim) {
          Point rightEnd{0,0,b};
          for(size_t u=chosen.size();u>0;u--){
            auto &h=chosen[u-1];
            auto p=c.data.pairs[h.pair_id];
            while(h.end>h.begin+1 && ge({p.left,p.right,h.end-1},rightEnd)) --h.end;
            rightEnd={p.left,p.right,h.begin};
          }
          Point prev{0,0,a};
          for(auto &h:chosen){
            auto p=c.data.pairs[h.pair_id];
            while(h.begin+1<h.end && ge(prev,{p.left,p.right,h.begin+1})) ++h.begin;
            check_hop(h,p);
            require(ge(prev,{p.left,p.right,h.begin}),"trim opened gap");
            prev={p.left,p.right,h.end};
          }
          require(ge(prev,{0,0,b}),"trim missed parent endpoint");
        }
        for(auto h:chosen) {
          auto p=c.data.pairs[h.pair_id];
          spines+=p.spine;
          auto x=left.transitions[p.left], y=right.transitions[p.right];
          for(int v=h.first_bin;v<=h.last_bin;v++) {
            int cg=x.state*c.n+y.state, k=v;
            if(k>=0) { cg=y.state*c.n+x.state; k=-1-k; }
            for(int j=h.begin;j<h.end;j++) deps.emplace_back(cg,k,j);
          }
        }
'''+key))
print(r'''
int main(int argc,char **argv) {
  require(argc==8 || argc==9, "usage: probe graph cuts rows geometry bin atom cap [trim]");
  trim=(argc==9 && string(argv[8])=="trim");
  auto g0=stoi(argv[4]), k0=stoi(argv[5]), j0=stoi(argv[6]), cap=stoi(argv[7]);
  Chart c(argv[1],argv[2],argv[3]);
  vector<Cell> queue{{g0,k0,j0}};
  set<Cell> seen(queue.begin(),queue.end());
  map<int,vector<Offer>> menus;
  long long split=0, retries=0;
  size_t q=0;
  for(;q<queue.size() && q<size_t(cap);q++){
    auto [g,k,j]=queue[q];
    auto mask=Mask(1)<<j;
    require(c.row(g,k)&mask,"missing dependency in fixed table");
    if(!menus.count(g)) menus[g]=menu(c,g);
    auto &m=menus[g];
    deps.clear();
    if(!(cover(Box(c,g,k,0,c.parts),m,mask)&mask)) {
      split++;
      for(int i=0;i<c.parts;i++){
        Box b(c,g,k,i,i+1);
        if (!(cover(b,m,mask)&mask)) {
          retries++;
          require(retry(b,m,j)&mask,"fixed table did not replay a required row");
        }
      }
    }
    for(auto a:deps) if(seen.insert(a).second) queue.push_back(a);
  }
  cout<<"{\"root\":["<<g0<<","<<k0<<","<<j0<<"],\"cap\":"<<cap
      <<",\"trim\":"<<(trim?"true":"false")<<",\"checked\":"<<q<<",\"discovered\":"<<queue.size()
      <<",\"geometries_checked\":"<<menus.size()<<",\"chains\":"<<chains
      <<",\"hops\":"<<hops<<",\"spines\":"<<spines<<",\"split\":"<<split
      <<",\"retries\":"<<retries<<",\"closed\":"<<(q==queue.size()?"true":"false")
      <<"}\n";
}
''')
