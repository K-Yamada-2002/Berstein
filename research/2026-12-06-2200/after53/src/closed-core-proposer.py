"""Make a monotone demand walk through an independently accepted fixed family."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
t=s.index('int main(')
a=s[:t]+r'''
int main(int argc,char** argv){
 try{
  audit::require(argc==6,"usage: cone graph.dat verified.bin root.bin cell_budget output.bin");
  audit::Verifier v(argv[1],argv[2]); const size_t N=v.alive.size(),T=v.data.types,P=v.data.bins(),Q=N/T;
  size_t bound=std::stoll(argv[4]); audit::require(bound>0,"bad budget");
  audit::require(T<=64 && v.knots.size()==T+1,"expected disjoint atoms");
  std::vector<uint64_t> need(Q,0), done(Q,0);
  std::vector<unsigned char> enqueued(Q,0);
  std::deque<size_t> todo;
  size_t required=0,solved=0,visits=0,tiers=0;
  auto desire=[&](size_t p){
    audit::require(p<N&&v.alive[p],"child outside accepted table");
    const auto c=p/T;const auto z=1ull<<(p%T);
    if(need[c]&z)return;
    need[c]|=z;++required;
    if(!enqueued[c]){todo.push_back(c);enqueued[c]=1;}
  };
  {std::ifstream f(argv[3],std::ios::binary); audit::require(bool(f),"bad root file");
   for(size_t p=0;p<N;++p){char b;f.get(b);audit::require(bool(f)&&(b==0||b==1),"bad root bit");if(b)desire(p);}
   audit::require(f.peek()==std::char_traits<char>::eof()&&!todo.empty(),"malformed root set");}
  bool pref=std::getenv("CONE_PREFER")!=nullptr;
  if(pref)v.verified_preferred.assign(Q,0);
  auto t0=std::chrono::steady_clock::now();
  for(;!todo.empty()&&visits<bound;++visits){
   const auto c=todo.front();todo.pop_front();enqueued[c]=0;
   uint64_t pending=need[c]&~done[c]; if(!pending)continue;
   std::vector<int> atoms;
   for(size_t k=0;k<T;k++)if(pending>>k&1)atoms.push_back(k);
   std::ostringstream e;
   if(pref)v.verified_preferred=need;
   audit::Verifier::CellResult r;
   if(!v.check(c/P,c%P,atoms,e,r)){
     std::cerr<<e.str();throw std::runtime_error("failed to recover an admitted local witness");
   }
   for(int k:atoms){
    audit::require(!r.per_atom[k].empty(),"empty successful witness");
    for(auto p:r.per_atom[k])desire(p);
    done[c]|=1ull<<k;++solved;
   }
   if((visits+1)%1000==0)std::cout<<"{\"cells\":"<<visits+1<<",\"solved\":"<<solved
        <<",\"required\":"<<required<<",\"pending_cells\":"<<todo.size()
        <<",\"seconds\":"<<std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count()<<"}\n"<<std::flush;
  }
  bool closed=todo.empty()&&required==solved;
  std::cout<<"{\"closed\":"<<(closed?"true":"false")<<",\"cells\":"<<visits<<",\"solved\":"<<solved
      <<",\"required\":"<<required<<",\"pending_cells\":"<<todo.size()
      <<",\"seconds\":"<<std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count()<<"}\n";
  if(!closed)return 3;
  std::ofstream f(argv[5],std::ios::binary);
  std::vector<char> z(N);
  for(size_t c=0;c<Q;c++)for(size_t k=0;k<T;k++)if(done[c]>>k&1)z[c*T+k]=1;
  f.write(z.data(),z.size());f.close();audit::require(bool(f),"cannot write output");
  return 0;
 } catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 2;}
}
'''
# Sharing the exposed reference to "need" as a preferred mask would otherwise
# move Q words at every cell. Update the member precisely at every addition.
a=a.replace('size_t required=0,solved=0,visits=0,tiers=0;', 'bool pref=std::getenv("CONE_PREFER")!=nullptr; if(pref)v.verified_preferred.assign(Q,0);\n  size_t required=0,solved=0,visits=0;')
a=a.replace('need[c]|=z;++required;', 'need[c]|=z;if(pref)v.verified_preferred[c]|=z;++required;')
a=a.replace('  bool pref=std::getenv("CONE_PREFER")!=nullptr;\n  if(pref)v.verified_preferred.assign(Q,0);\n','')
a=a.replace('   if(pref)v.verified_preferred=need;\n','')
Path(sys.argv[2]).write_text(a)
