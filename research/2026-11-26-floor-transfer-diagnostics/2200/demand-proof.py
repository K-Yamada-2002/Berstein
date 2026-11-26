from pathlib import Path
from os import environ
s=Path(environ.get('PINNED_AUDIT_SRC','../upstream/Markov_interior/old/audit.cpp')).read_text()
s='#include <deque>\n#include <functional>\n'+s
s=s.replace('    Counts counts;','''    Counts counts;
    int requested=-1;
    std::vector<std::size_t> obligations;''')
s=s.replace('        if(adopted.empty())return true;', '''        if(requested>=0){
           require(alive[index(geometry,k,requested)]==1,"missing requested row");
           adopted={requested};
        }
        if(adopted.empty())return true;''')
s=s.replace('        std::vector<Vertex> vertices;', '''        std::vector<Vertex> vertices;
        struct Child{int geometry,lo,hi;};
        std::vector<Child> child;''')
s=s.replace('                vertices.push_back({pair.left,pair.right,band.lower,band.upper,lower,upper});',
'''                vertices.push_back({pair.left,pair.right,band.lower,band.upper,lower,upper});
                child.push_back({x.state*data.states+y.state,first,last});''')
s=s.replace('        Forest forest(vertices);','''        Forest forest(vertices);
        std::vector<std::vector<int>> edges(vertices.size());
        auto join=[&](int i,int j){
          if(forest.join(i,j)){
            edges[i].push_back(j);edges[j].push_back(i);++counts.unions;
          }
        };
        auto record=[&](){
          if(requested<0)return;
          obligations.clear();
          int L=band_knots[requested].first,R=band_knots[requested].second;
          std::deque<int> q;
          std::vector<int> p(vertices.size(),-2);
          for(int i=0;i<(int)vertices.size();++i)if(vertices[i].left_knot<=L){
            q.push_back(i);p[i]=-1;
          }
          int f=-1;
          while(!q.empty()){
             int i=q.front();q.pop_front();
             if(vertices[i].right_knot>=R){f=i;break;}
             for(auto v:edges[i])if(p[v]==-2){p[v]=i;q.push_back(v);}
          }
          require(f>=0,"forest has no recorded path");
          for(int i=f;i>=0;i=p[i]){
             const auto& v=vertices[i];const auto& c=child[i];
             Integer l=v.lower;
             while(l<v.upper){
                int pick=-1;Integer r=l;
                for(int t=0;t<data.types;++t){
                   auto a=data.bands[t];
                   if(a.lower<=l&&a.upper>r&&available(c.geometry,c.lo,c.hi,t)){
                      r=a.upper;pick=t;
                   }
                }
                require(pick>=0,"missing donor sub-band");
                for(int t=c.lo;t<=c.hi;++t)obligations.push_back(index(c.geometry,t,pick));
                l=r;
             }
          }
        };''')
s=s.replace('else if(forest.join(i,owner[knot]))++counts.unions;','else join(i,owner[knot]);')
s=s.replace('if(covered())return true;','if(covered()){record();return true;}')
s=s.replace('forest.join(i,j);++counts.unions;','join(i,j);')
start=s.index('\nint main(')
s=s[:start]+'''
int main(int argc,char** argv) {
    try {
        audit::require(argc>=6,"input.dat candidate.bin out-mask limit root-offsets...");
        audit::Verifier v(argv[1],argv[2]);
        std::size_t log_limit=std::stoull(argv[4]);
        std::vector<unsigned char> proof(v.alive.size(),0);
        std::vector<int> ranks(v.alive.size(),-1);
        std::deque<std::size_t> pending;
        auto push=[&](std::size_t j,int d){
          audit::require(j<proof.size()&&v.alive[j],"invalid seed");
          if(ranks[j]<0){pending.push_back(j);ranks[j]=d;}
        };
        for(int i=5;i<argc;++i)push(std::stoull(argv[i]),0);
        std::size_t visited=0;
        while(!pending.empty()){
          std::size_t x=pending.front();pending.pop_front();
          v.requested=x%v.data.types;
          auto k=(x/v.data.types)%v.data.bins(),g=(x/v.data.types)/v.data.bins();
          bool passed=v.verify_cell(g,k,std::cerr);
          if(!passed){ std::cout<<"blocked at "<<x<<" depth "<<ranks[x]<<" checked "<<visited
            <<" pending "<<pending.size()<<std::endl;return 1;}
          proof[x]=1;++visited;
          for(auto z:v.obligations)push(z,ranks[x]+1);
          if(visited%1000==0)std::cout<<"verified "<<visited<<" pending "<<pending.size()<<std::endl;
          if(visited>=log_limit) {std::cout<<"budget reached, pending "<<pending.size()<<std::endl;return 2;}
        }
        std::ofstream out(argv[3],std::ios::binary);
        out.write(reinterpret_cast<const char*>(proof.data()),proof.size());out.close();
        audit::require(bool(out),"cannot write extracted mask");
        std::cout<<"closed demanded subgraph, checked "<<visited<<std::endl;
        return 0;
    } catch(const std::exception& e){std::cerr<<e.what()<<std::endl;return 3;}
}
'''
Path('demand-proof.cpp').write_text(s)
