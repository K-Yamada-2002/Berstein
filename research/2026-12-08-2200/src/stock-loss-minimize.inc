#include <unordered_map>
#include <unordered_set>
int main(int argc,char** argv) {
 try {
  audit::require(argc==7,"usage: graph seed demand requests proof max-checks");
  audit::Verifier v(argv[1],argv[2]);
  const auto T=static_cast<size_t>(v.data.types),B=static_cast<size_t>(v.data.bins());
  const size_t budget=std::stoul(argv[6]);size_t tests=0;
  std::ifstream rf(argv[3],std::ios::binary);
  std::vector<unsigned char> roots((std::istreambuf_iterator<char>(rf)),{});
  audit::require(roots.size()==v.alive.size(),"demand shape");
  std::ifstream f(argv[4]);std::vector<size_t> req,todo;
  std::unordered_map<size_t,std::vector<size_t>> bycell;
  std::unordered_set<size_t> seen;
  for(size_t a;f>>a;){
   audit::require(a<v.alive.size()&&v.alive[a],"loss cannot occur in this seed");
   if(!seen.insert(a).second)continue;
   bycell[a/T].push_back(req.size());if(roots[a])todo.push_back(req.size());req.push_back(a);
  }
  audit::require(!todo.empty(),"no demanded loss in request sequence");
  auto roots_count=todo.size();
  std::vector<bool> keep(req.size(),false);for(auto i:todo)keep[i]=true;
  std::unordered_map<size_t,std::vector<size_t>> edges;
  std::vector<uint64_t> flags;
  for(const auto& b:v.band_knots){uint64_t u=0;for(int t=b.first;t<b.second;t++)u|=uint64_t(1)<<t;flags.push_back(u);}
  auto set=[&](size_t id,bool yes){
   v.alive[id]=yes;size_t c=id/T;uint64_t e=0;
   for(size_t i=0;i<T;i++)if(v.alive[c*T+i])e|=flags[i];
   v.elementary[c]=e;
  };
  v.parents.assign(roots.size(),0);
  size_t before=0,after=0;
  auto fails=[&](size_t a){
   if(++tests>budget)throw std::runtime_error("reached exact-call budget before verified extraction");
   v.parents[a]=1;std::ostringstream message;
   const bool ok=v.verify_cell((a/T)/B,(a/T)%B,message);
   v.parents[a]=0;
   return !ok;
  };
  for(size_t m=0;m<todo.size();m++){
   size_t row=todo[m], atom=req[row], pc=atom/T,g=pc/B,k=pc%B;
   auto [ei,isnew]=edges.try_emplace(pc);auto& children=ei->second;
   if(isnew){
    auto& left=v.data.sides[g/v.data.states];auto& right=v.data.sides[g%v.data.states];
    for(auto p:v.data.pairs){
     const auto& x=left.transitions[p.left];const auto& y=right.transitions[p.right];
     if(x.state<0||y.state<0||(p.spine&&(!x.spine||!y.spine)))continue;
     int a,b;if(!v.mapped_bins(k,x,y,a,b))continue;
     auto q=(size_t(x.state)*v.data.states+y.state)*B;
     for(int h=a;h<=b;h++)if(bycell.count(q+h))children.push_back(q+h);
    }
    std::sort(children.begin(),children.end());
    children.erase(std::unique(children.begin(),children.end()),children.end());
   }
   std::vector<size_t> E;
   for(auto c:children)for(auto i:bycell.at(c)){if(i>=row)break;E.push_back(i);}
   before+=E.size();
   for(auto i:E)set(req[i],false);
   audit::require(fails(atom),"conservative full predecessor set does not reject its target");
   // Relax each half recursively, but only if the stock checker still rejects.
   std::vector<bool> wanted(E.size(),true);
   auto shrink=[&](auto&& self,size_t l,size_t h)->void{
    if(l>=h)return;
    for(size_t j=l;j<h;j++)set(req[E[j]],true);
    if(fails(atom)){for(size_t j=l;j<h;j++)wanted[j]=false;return;}
    for(size_t j=l;j<h;j++)set(req[E[j]],false);
    if(l+1<h){auto m=l+(h-l)/2;self(self,l,m);self(self,m,h);}
   };
   shrink(shrink,0,E.size());
   for(size_t j=0;j<E.size();j++)if(wanted[j]){
    auto i=E[j];++after;set(req[i],true);
    if(!keep[i]){keep[i]=true;todo.push_back(i);}
   }
   if(m<2 || (m+1)%100==0)
    std::cerr<<"selected "<<todo.size()<<" rows after "<<m+1<<" processed, "<<tests<<" calls, "<<before<<" full vs "<<after<<" retained prerequisite edges\n";
  }
  std::ofstream out(argv[5]);size_t count=0;
  for(size_t i=0;i<req.size();i++)if(keep[i]){out<<req[i]<<'\n';++count;}
  audit::require(out.good(),"cannot write proof");
  std::cout<<"{\"original_requests\":"<<req.size()<<",\"selected_requests\":"<<count<<",\"root_requests\":"<<roots_count
   <<",\"exact_calls\":"<<tests<<",\"full_prerequisite_edges\":"<<before<<",\"retained_prerequisite_edges\":"<<after<<"}"<<std::endl;
  return 0;
 }catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 2;}
}
