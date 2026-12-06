from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text().split("int main(",1)[0]
for q in ('<unordered_set>','<unordered_map>','<deque>','<ctime>'):
 if ('#include '+q) not in s:s='#include '+q+'\n'+s
s+=r'''
int main(int argc,char **argv){
 try {
  audit::require(argc==7,"usage: demand-inc graph seed root-atoms max-checks max-deletions output");
  audit::Verifier v(argv[1],argv[2]);
  const size_t n=v.alive.size();
  const int stride=v.data.bins();
  audit::require(v.data.types==32&&v.knots.size()==33,"requires atomic 32");
  for(int i=0;i<32;i++)audit::require(v.band_knots[i]==std::pair<int,int>{i,i+1},"requires native atom indexing");
  std::ifstream f(argv[3],std::ios::binary);audit::require(bool(f),"root mask missing");
  std::vector<unsigned char> seed(n),pending(n),done(n);
  f.read(reinterpret_cast<char*>(seed.data()),static_cast<std::streamsize>(n));
  char z;
  audit::require(f.gcount()==static_cast<std::streamsize>(n)&&!f.get(z),"wrong root mask length");
  std::vector<size_t> roots;
  for(size_t i=0;i<n;i++){audit::require(seed[i]<=1,"nonboolean demand");if(seed[i])roots.push_back(i);}
  audit::require(!roots.empty(),"no root atoms");
  v.parents.assign(n,0);
  const int cap=std::stoi(argv[4]),dcap=std::stoi(argv[5]);
  using N=std::vector<size_t>;
  std::unordered_map<size_t,N> children;
  std::unordered_map<size_t,N> dependents;
  std::deque<size_t> q;
  auto add=[&](size_t a){if(v.alive[a]&&!pending[a]&&!done[a]){q.push_back(a);pending[a]=1;}};
  for(auto a:roots){audit::require(v.alive[a],"root unavailable");add(a);}
  int checks=0, failures=0,reopened=0;
  std::vector<unsigned char> mark(n);
  while(!q.empty()&&checks<cap&&failures<dcap){
   const size_t t=q.front();q.pop_front();pending[t]=0;
   if(!v.alive[t]||done[t])continue;
   size_t c=t/32,g=c/stride,k=c%stride;
   v.parents[t]=1;v.deps.clear();v.failed_type=-1;
   bool ok=v.verify_cell(g,k,std::cerr);checks++;
   v.parents[t]=0;
   if(!ok){
    audit::require(v.failed_type==int(t%32),"wrong failed atom");
    failures++;v.alive[t]=0;v.elementary[c]&=~(uint64_t(1)<<(t%32));
    if(seed[t]){
      std::cout<<"{\"root_eliminated\":"<<t<<",\"checks\":"<<checks<<",\"failed\":"<<failures<<",\"reopened\":"<<reopened<<"}"<<std::endl;
      return 1;
    }
    auto it=dependents.find(t);
    if(it!=dependents.end()){
     for(auto p:it->second)if(done[p]){
      auto jt=children.find(p);
      audit::require(jt!=children.end(),"missing witness");
      if(std::binary_search(jt->second.begin(),jt->second.end(),t)){
       done[p]=0;children.erase(jt);++reopened;
       add(p);
      }
     }
     dependents.erase(it);
    }
   }else{
    auto &a=v.deps;std::sort(a.begin(),a.end());a.erase(std::unique(a.begin(),a.end()),a.end());
    for(auto child:a){audit::require(v.alive[child],"witness uses absent child");dependents[child].push_back(t);add(child);}
    children.emplace(t,a);done[t]=1;
   }
   if(checks%250==0)std::cout<<"{\"checks\":"<<checks<<",\"failed\":"<<failures<<",\"reopened\":"<<reopened<<",\"witnesses\":"<<children.size()<<",\"queue\":"<<q.size()<<"}"<<std::endl;
  }
  N reach=roots;
  for(auto a:roots)mark[a]=1;
  size_t holes=0;
  for(size_t i=0;i<reach.size();++i){
   size_t a=reach[i];
   if(!v.alive[a]||!done[a]){++holes;continue;}
   for(auto child:children.at(a))if(!mark[child]){mark[child]=1;reach.push_back(child);}
  }
  bool closed=holes==0;
  std::cout<<"{\"closed_relative_to_replay\":"<<(closed?"true":"false")<<",\"checks\":"<<checks<<",\"failed\":"<<failures<<",\"reopened\":"<<reopened<<",\"reachable\":"<<reach.size()<<",\"unset\":"<<holes<<"}"<<std::endl;
  if(closed){
   std::ofstream out(argv[6],std::ios::binary);
   out.write(reinterpret_cast<const char*>(mark.data()),n);audit::require(bool(out),"write failed");
   return 0;
  }
  return 3;
 } catch(const std::exception& e){std::cerr<<e.what()<<std::endl;return 2;}
}
'''
Path(sys.argv[2]).write_text(s)
