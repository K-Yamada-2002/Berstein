from pathlib import Path
s=Path("demand-proof.cpp").read_text()
s='#include <unordered_map>\n'+s
s=s[:s.index('\nint main(')]+'''
int main(int argc,char** argv) {
    try {
        audit::require(argc>=6,"input.dat candidate.bin out-base limit root-offsets...");
        audit::Verifier v(argv[1],argv[2]);
        const auto B=std::size_t(v.data.bins()), T=std::size_t(v.data.types);
        auto save=[&](std::string suffix,const auto& data){
            std::string file=std::string(argv[3])+suffix;
            std::ofstream out(file+".tmp",std::ios::binary);
            out.write(reinterpret_cast<const char*>(data.data()),data.size());out.close();
            audit::require(bool(out)&&std::rename((file+".tmp").c_str(),file.c_str())==0,"cannot write mask");
        };
        std::size_t log_limit=std::stoull(argv[4]), drop=0, tested=0, verified=0;
        std::vector<unsigned char> state(v.alive.size(),0);
        std::unordered_map<std::size_t,std::vector<std::size_t>> dep,back;
        std::vector<std::size_t> roots;
        std::deque<std::size_t> pending;
        auto push=[&](std::size_t j){
           audit::require(j<state.size(),"index out of range");
           if(v.alive[j]&&!state[j]){pending.push_back(j);state[j]=1;}
        };
        for(int i=5;i<argc;++i){
          auto j=std::stoull(argv[i]);
          audit::require(j<state.size()&&v.alive[j],"invalid root");roots.push_back(j);push(j);
        }
        while(!pending.empty()){
          auto x=pending.front();pending.pop_front();
          if(!v.alive[x]||state[x]!=1)continue;
          v.requested=x%T;
          auto k=(x/T)%B,g=(x/T)/B;
          bool passed=v.verify_cell(g,k,std::cerr);++tested;
          if(passed){
            state[x]=2;++verified;
            auto rows=v.obligations;std::sort(rows.begin(),rows.end());
            rows.erase(std::unique(rows.begin(),rows.end()),rows.end());
            for(auto z:rows){push(z);back[z].push_back(x);}
            dep[x]=std::move(rows);
          } else {
            state[x]=0;v.alive[x]=0;++drop;
            auto start=(g*T+v.requested)*(B+1);
            for(auto q=k+1;q<=B;++q)++v.unavailable_prefix[start+q];
            // Stale reverse incidences may cause unnecessary rechecking; they never hide an obligation.
            for(auto y:back[x])if(state[y]==2){state[y]=0;push(y);}
            if(std::find(roots.begin(),roots.end(),x)!=roots.end()){
              std::cout<<"a root was removed; tested "<<tested<<" dropped "<<drop<<std::endl;
              save(".candidate.bin",v.alive);return 1;
            }
          }
          if(tested%1000==0){
           std::cout<<"tested "<<tested<<" successful "<<verified<<" dropped "<<drop
                     <<" pending "<<pending.size()<<std::endl;
           if(tested%5000==0)save(".candidate.bin",v.alive);
          }
          if(tested>=log_limit){
           std::cout<<"budget reached; tested "<<tested<<" dropped "<<drop
                    <<" pending "<<pending.size()<<std::endl;
           save(".candidate.bin",v.alive);return 2;
          }
        }
        std::vector<unsigned char> out(v.alive.size(),0);
        for(auto r:roots)pending.push_back(r);
        int selected=0;
        while(!pending.empty()){
          auto x=pending.front();pending.pop_front();
          if(out[x])continue;
          audit::require(state[x]==2&&v.alive[x],"unresolved demanded row");
          out[x]=1;++selected;
          for(auto y:dep.at(x))pending.push_back(y);
        }
        save(".closed.bin",out);
        std::cout<<"closed demand closure; "<<selected<<" reachable, "<<tested<<" tested, "<<drop
                 <<" pruned while searching"<<std::endl;
        return 0;
    } catch(const std::exception& e){std::cerr<<e.what()<<std::endl;return 3;}
}
'''
Path('demand-refine.cpp').write_text(s)
