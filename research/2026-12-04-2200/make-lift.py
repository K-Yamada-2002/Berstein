from pathlib import Path
s=Path('scope.cpp').read_text()
def sub(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y)
sub('int failed_type=-1;\n    };','''int failed_type=-1;
        std::vector<std::vector<std::array<int,6>>> paths;
    };''')
s='#include <array>\n'+s
sub('const std::string& bits):data(read_input(input))','const std::string& bits,bool preference=true):data(read_input(input))')
sub('if(const char* f=std::getenv("PREFER_ATOMS"))','if(const char* f=preference?std::getenv("PREFER_ATOMS"):nullptr)')
sub('CellResult& result,int lean) const','CellResult& result,int lean,bool export_path=false) const')
sub('auto& [counts,per_atom,failed_atoms,diagnostic,failed_type]=result;', 'auto& [counts,per_atom,failed_atoms,diagnostic,failed_type,paths]=result;\n        if(export_path)paths.resize(data.types);')
sub('const auto& v=vertices[path[j]];\n                for(int k=v.first;', '''const auto& v=vertices[path[j]];
                if(export_path)paths[t].push_back({v.left_extension,v.right_extension,kept[j].first,kept[j].second,v.first,v.last});
                for(int k=v.first;''')
sub('} // namespace audit',r'''
struct Lift {
    Verifier old;
    std::vector<int> to_old;
    mutable std::atomic<uint64_t> offered{0}, accepted{0}, illegal{0}, dead{0}, direct_cells{0};
    Lift(const std::string& prefix,const std::string& mapping,const Verifier& v)
    :old(prefix+"/candidate.dat",prefix+"/adopted.bin",false) {
        std::ifstream f(mapping);int a;
        while(f>>a)to_old.push_back(a);
        require(to_old.size()==size_t(v.data.states)&&old.data.types==v.data.types&&
                old.data.bins()==v.data.bins()&&old.knots==v.knots,"invalid projection size");
        for(auto a:to_old)require(0<=a&&a<old.data.states,"invalid projection state");
    }
    void check(const Verifier& v,int g,int k,const std::vector<int>& types,std::ostream& err,
               Verifier::CellResult& result)const {
        const int n=v.data.states,o=old.data.states,i=g/n,j=g%n;
        const int a=to_old[i],b=to_old[j],og=a*o+b,T=v.data.types;
        std::vector<int> want;
        for(auto t:types)if(old.alive[old.index(og,k,t)])want.push_back(t);
        if(want.empty()){v.check(g,k,types,err,result);return;}
        offered+=want.size();
        Verifier::CellResult donor;
        std::ostringstream errors;
        old.check_using(og,k,want,errors,donor,0,true);
        std::vector<std::vector<size_t>> transferred(T);
        int hits=0;
        for(auto t:want){
            if(donor.paths[t].empty())continue;
            auto& x=transferred[t];
            bool ok=true;
            for(auto [u,w,l,h,k0,k1]:donor.paths[t]){
                const auto& U=v.data.sides[i].transitions[u];
                const auto& W=v.data.sides[j].transitions[w];
                if(U.state<0||W.state<0){++illegal;ok=false;break;}
                require(to_old[U.state]==old.data.sides[a].transitions[u].state&&
                        to_old[W.state]==old.data.sides[b].transitions[w].state,"wrong target projection");
                int lo,hi;
                require(v.mapped_bins(k,U,W,lo,hi)&&lo==k0&&hi==k1,"wrong projected ratio bins");
                for(int z=k0;z<=k1&&ok;++z)for(int c=l;c<h;++c){
                    const auto id=v.index(U.state*n+W.state,z,c);
                    if(!v.alive[id]){++dead;ok=false;break;}
                    x.push_back(id);
                }
                if(!ok)break;
            }
            if(!ok)x.clear();
            else {require(!x.empty(),"empty transfer");++hits;}
        }
        accepted+=hits;
        if(!hits){v.check(g,k,types,err,result);return;}
        std::vector<int> missing;
        for(auto t:types)if(transferred[t].empty())missing.push_back(t);
        if(!missing.empty())v.check(g,k,missing,err,result);
        else {++direct_cells;result.per_atom.resize(T);}
        for(auto t:types)if(!transferred[t].empty())result.per_atom[t]=std::move(transferred[t]);
    }
};
} // namespace audit''')
sub('auto st=std::chrono::steady_clock::now();\n  auto stats', '''std::unique_ptr<audit::Lift> lift;
  if(const char* f=std::getenv("LIFT_DONOR")){
    const char* m=std::getenv("LIFT_MAPPING");audit::require(m!=nullptr,"missing map");
    lift=std::make_unique<audit::Lift>(f,m,v);
  }
  auto st=std::chrono::steady_clock::now();
  auto stats''')
sub('  stats();\n  if(benchmark)return 0;', '''  stats();
  if(lift)std::cout<<"{\"lift_offered\":"<<lift->offered<<",\"lift_accepted\":"<<lift->accepted
    <<",\"lift_illegal\":"<<lift->illegal<<",\"lift_dead\":"<<lift->dead
    <<",\"lift_direct_cells\":"<<lift->direct_cells<<"}"<<std::endl;
  if(benchmark)return 0;'''.replace('"{"lift_','"{\\"lift_') if False else r'''  stats();
  if(lift)std::cout<<"{\"lift_offered\":"<<lift->offered<<",\"lift_accepted\":"<<lift->accepted
    <<",\"lift_illegal\":"<<lift->illegal<<",\"lift_dead\":"<<lift->dead
    <<",\"lift_direct_cells\":"<<lift->direct_cells<<"}"<<std::endl;
  if(benchmark)return 0;''')
sub('          v.check(c/stride,c%stride,j.types,errors,j.result);','''          if(lift)lift->check(v,c/stride,c%stride,j.types,errors,j.result);
          else v.check(c/stride,c%stride,j.types,errors,j.result);''')
s='#include <memory>\n'+s
Path('lift.cpp').write_text(s)
