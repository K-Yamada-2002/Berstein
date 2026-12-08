#include <unordered_map>
int main(int argc,char** argv) {
 try {
  audit::require(argc==6,"usage: graph seed demand requests cone");
  audit::Verifier v(argv[1],argv[2]);
  std::ifstream rf(argv[3],std::ios::binary);
  std::vector<unsigned char> roots((std::istreambuf_iterator<char>(rf)),{});
  audit::require(roots.size()==v.alive.size(),"demand shape");
  const auto T=static_cast<size_t>(v.data.types),B=static_cast<size_t>(v.data.bins());
  std::ifstream f(argv[4]);std::vector<size_t> req,todo;
  std::unordered_map<size_t,std::vector<size_t>> bycell;
  for(size_t a;f>>a;){
   audit::require(a<v.alive.size()&&v.alive[a],"loss cannot occur in this seed");
   bycell[a/T].push_back(req.size());if(roots[a])todo.push_back(req.size());req.push_back(a);
  }
  audit::require(!todo.empty(),"no demanded loss in request sequence");
  const size_t root_requests=todo.size();
  std::vector<bool> keep(req.size(),false);for(auto i:todo)keep[i]=true;
  // Parent requests that share a cell share the same potential child-cell list.
  std::unordered_map<size_t,std::vector<size_t>> edges;
  size_t mapped_pairs=0;
  for(size_t j=0;j<todo.size();j++){
   auto req_idx=todo[j],pc=req[req_idx]/T,g=pc/B,k=pc%B;
   auto [z,isnew]=edges.try_emplace(pc);
   auto& children=z->second;
   if(isnew) {
    auto& l=v.data.sides[g/v.data.states];auto& r=v.data.sides[g%v.data.states];
    for(const auto& p:v.data.pairs){
     const auto& x=l.transitions[p.left];const auto& y=r.transitions[p.right];
     if(x.state<0||y.state<0||(p.spine&&(!x.spine||!y.spine)))continue;
     int a,b;if(!v.mapped_bins(k,x,y,a,b))continue;
     ++mapped_pairs;
     size_t nc=(size_t(x.state)*v.data.states+y.state)*B;
     for(int h=a;h<=b;h++)if(bycell.count(nc+h))children.push_back(nc+h);
    }
    std::sort(children.begin(),children.end());
    children.erase(std::unique(children.begin(),children.end()),children.end());
   }
   for(auto c:children){
    for(size_t i:bycell.at(c)){
     if(i>=req_idx)break;
     if(!keep[i]){keep[i]=true;todo.push_back(i);}
    }
   }
  }
  std::ofstream out(argv[5]);size_t count=0;
  for(size_t i=0;i<req.size();i++)if(keep[i]){out<<req[i]<<'\n';++count;}
  audit::require(out.good(),"cannot write selected requests");
  std::cout<<"{\"original_requests\":"<<req.size()<<",\"selected_requests\":"<<count
   <<",\"root_requests\":"<<root_requests<<",\"visited_parent_cells\":"<<edges.size()
   <<",\"mapped_pairs\":"<<mapped_pairs<<"}"<<std::endl;
  return 0;
 }catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 2;}
}
