from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s=s.replace('    std::vector<unsigned char> parents;', '''    std::vector<unsigned char> parents;
    std::vector<std::size_t> deps;
    bool tighten=true;
    int failed_type=-1;''',1)
a=s.index('            errors<<"{')
b=s.index('          }\n          return true;',a)
s=s[:a]+'''            std::vector<int> path;
            for(int i=finish;i>=0;i=prev[i])path.push_back(i);
            std::reverse(path.begin(),path.end());
            std::vector<std::pair<int,int>> kept;
            for(int i:path){
                const auto& v=vertices[i];
                auto l=std::lower_bound(knots.begin(),knots.end(),v.lower)-knots.begin();
                auto h=std::lower_bound(knots.begin(),knots.end(),v.upper)-knots.begin();
                kept.push_back({int(l),int(h)});
            }
            // Greedy shrinking; retain the original exact attachments and
            // both inequalities for each adjacent overlap.
            for(size_t j=0;tighten&&j<path.size();j++){
                const auto& v=vertices[path[j]];
                auto& p=kept[j];
                auto valid=[&](int lo,int hi){
                    if(lo>=hi)return false;
                    if(!j&&!greater_equal(0,0,knots[band_knots[t].first],v.left_extension,v.right_extension,knots[lo]))return false;
                    if(j+1==path.size()&&!greater_equal(v.left_extension,v.right_extension,knots[hi],0,0,knots[band_knots[t].second]))return false;
                    if(j){
                        const auto& w=vertices[path[j-1]];
                        const auto& c=kept[j-1];
                        if(!greater_equal(w.left_extension,w.right_extension,knots[c.second],v.left_extension,v.right_extension,knots[lo])||
                           !greater_equal(v.left_extension,v.right_extension,knots[hi],w.left_extension,w.right_extension,knots[c.first]))return false;
                    }
                    if(j+1<path.size()){
                        const auto& w=vertices[path[j+1]];
                        const auto& c=kept[j+1];
                        if(!greater_equal(w.left_extension,w.right_extension,knots[c.second],v.left_extension,v.right_extension,knots[lo])||
                           !greater_equal(v.left_extension,v.right_extension,knots[hi],w.left_extension,w.right_extension,knots[c.first]))return false;
                    }
                    return true;
                };
                while(valid(p.first+1,p.second))p.first++;
                while(valid(p.first,p.second-1))p.second--;
            }
            for(size_t j=0;j<path.size();j++){
                const auto& v=vertices[path[j]];
                for(int k=v.first;k<=v.last;k++)for(int a=kept[j].first;a<kept[j].second;a++){
                    auto id=index(v.child,k,a);require(alive[id],"unseeded child dependency");
                    deps.push_back(id);
                }
            }
'''+s[b:]
s=s.replace("if(!ok)errors<<type<<',';", "if(!ok){errors<<type<<','; if(failed_type<0)failed_type=type;}")
i=s.index('int main(')
s=s[:i]+'''int main(int argc,char **argv){
   try {
      audit::require(argc==7,"usage: demand input.dat candidate.bin parents.bin max_cells max_repairs output.bin");
      audit::Verifier v(argv[1],argv[2]);
      auto size=v.alive.size();
      v.tighten=std::getenv("NO_TRIM")==nullptr;
      audit::require(v.data.types==32&&v.knots.size()==33,"need exact atomic ordering");
      for(int i=0;i<32;i++)audit::require(v.band_knots[i]==std::pair<int,int>{i,i+1},"need exact atomic ordering");
      std::ifstream f(argv[3],std::ios::binary);audit::require(bool(f),"no roots");
      std::vector<unsigned char> root(size),adopt(size),done(size);
      f.read(reinterpret_cast<char*>(root.data()),static_cast<std::streamsize>(size));
      char extra;audit::require(f.gcount()==static_cast<std::streamsize>(size)&&!f.get(extra),"bad root bitmap");
      std::vector<std::size_t> seeds;for(size_t i=0;i<size;i++){audit::require(root[i]<=1,"bad seed");if(root[i])seeds.push_back(i);}
      audit::require(!seeds.empty(),"empty roots");
      v.parents.assign(size,0);
      const int max_cells=std::stoi(argv[4]),max_repair=std::stoi(argv[5]);
      const int stride=v.data.bins();
      std::vector<std::size_t> parent_of(size,0);
      for(int rep=0;rep<=max_repair;rep++){
         std::fill(adopt.begin(),adopt.end(),0);
         std::fill(done.begin(),done.end(),0);
         std::vector<std::size_t> q;
         for(auto off:seeds){
             if(!v.alive[off]){std::cout<<"{\\"root_eliminated\\":"<<off<<"}"<<std::endl;return 1;}
             if(!adopt[off]){adopt[off]=1;q.push_back(off);}
         }
         bool failed=false;
         int checked=0;size_t j=0;
         for(;j<q.size()&&checked<max_cells;j++){
             auto off=q[j];if(done[off])continue;
             auto cell=off/32,g=cell/stride,k=cell%stride;
             const size_t l=cell*32;
             for(size_t o=l;o<l+32;o++)v.parents[o]=adopt[o]&&!done[o];
             v.deps.clear();v.failed_type=-1;
             bool ok=v.verify_cell(g,k,std::cerr);++checked;
             for(size_t o=l;o<l+32;o++){done[o]|=v.parents[o];v.parents[o]=0;}
             if(!ok){
                audit::require(v.failed_type>=0,"missing bad row");
                auto bad=l+v.failed_type;
                std::cout<<"{\\"rep\\":"<<rep<<",\\"failed_row\\":"<<bad<<",\\"checked_cells\\":"<<checked<<",\\"discovered_rows\\":"<<q.size()<<",\\"g\\":"<<g<<",\\"bin\\":"<<int(k)+v.data.first<<",\\"t\\":"<<v.failed_type<<",\\"parent\\":"<<parent_of[bad]<<"}"<<std::endl;
                v.alive[bad]=0;v.elementary[cell]&=~(uint64_t(1)<<v.failed_type);failed=true;break;
             }
             for(auto id:v.deps)if(!adopt[id]){parent_of[id]=off;adopt[id]=1;q.push_back(id);}
             if(checked%250==0)std::cout<<"{\\"rep\\":"<<rep<<",\\"checked_cells\\":"<<checked<<",\\"discovered_rows\\":"<<q.size()<<"}"<<std::endl;
         }
         if(!failed){
             const bool closed=j==q.size();
             std::cout<<"{\\"closed_relative_to_replay\\":"<<(closed?"true":"false")<<",\\"rep\\":"<<rep<<",\\"checked_cells\\":"<<checked<<",\\"discovered_rows\\":"<<q.size()<<",\\"todo_rows\\":"<<q.size()-j<<"}"<<std::endl;
             std::ofstream out(argv[6],std::ios::binary);out.write(reinterpret_cast<const char*>(adopt.data()),size);
             audit::require(bool(out),"write failed");return closed?0:3;
         }
      }
      return 1;
   }catch(const std::exception& e){std::cerr<<e.what()<<std::endl;return 2;}
}
'''
Path(sys.argv[2]).write_text(s)
