"""Trial selector: verified-to-date atoms, then visited frontier, then full mask.
All three options use the same exact acceptance predicate and final proof audit.
"""
from pathlib import Path
import sys
p=Path(sys.argv[1]).read_text().replace('elementary,preferred;','elementary,preferred,verified_preferred;')
p=p.replace('last,bool lean','last,int lean').replace('result,bool lean','result,int lean')
a='const auto* P=lean?&preferred[std::size_t(geometry)*data.bins()]:nullptr;'
assert p.count(a)==1
p=p.replace(a,'''const auto off=std::size_t(geometry)*data.bins();
        const auto* P=lean==2?&verified_preferred[off]:lean==1?&preferred[off]:nullptr;''')
start=p.index('        if(preferred.empty())return check_using')
end=p.index('    bool verify_cell(',start)
p=p[:start]+'''        std::vector<int> missing=adopted;
        std::vector<std::vector<std::size_t>> prior(data.types);
        for(int tier:{2,1}){
            if(tier==2?verified_preferred.empty():preferred.empty())continue;
            std::ostringstream discarded;
            CellResult tmp;
            bool ok=check_using(geometry,k,missing,discarded,tmp,tier);
            for(auto t:missing)if(!tmp.per_atom[t].empty())prior[t]=std::move(tmp.per_atom[t]);
            if(ok){result=std::move(tmp);result.per_atom=std::move(prior);return true;}
            missing=std::move(tmp.failed_atoms);
        }
        bool ok=check_using(geometry,k,missing,errors,result,0);
        for(auto t:adopted)if(!prior[t].empty())result.per_atom[t]=std::move(prior[t]);
        return ok;
    }
'''+p[end:]
anchor='  v.parents.assign(N,0);'
assert p.count(anchor)==1
p=p.replace(anchor,'''  const bool verified_first=std::getenv("PREFERENCE_VERIFIED")!=nullptr;
  if(verified_first)v.verified_preferred.resize(N/T,0);
  auto solved_prefer=[&](size_t a,bool yes){
    if(!verified_first)return;
    auto change=[&](size_t z){
      if(z>=N)return;
      auto x=uint64_t(1)<<(z%T);
      if(yes)v.verified_preferred[z/T]|=x;else v.verified_preferred[z/T]&=~x;
    };
    change(a);change(mirror(a));
  };
'''+anchor)
anchor='  auto save=[&]()'
p=p.replace(anchor,'''  if(verified_first)for(size_t a=0;a<N;++a)if(done[a])solved_prefer(a,true);
'''+anchor)
assert 'done[p]=0;children.erase(j)' in p
p=p.replace('done[p]=0;children.erase(j)','done[p]=0;solved_prefer(p,false);children.erase(j)')
assert 'done[a]=1;' in p
p=p.replace('done[a]=1;','done[a]=1;solved_prefer(a,true);')
Path(sys.argv[2]).write_text(p)
