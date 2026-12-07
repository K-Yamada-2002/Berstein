#include <atomic>
#include <thread>
#include <exception>
/* Strict unmodified stock data model above. This new pass only identifies which
   parent vertices are not byte-for-byte equivalent to those of the accepted old
   row under the checked state projection. It does not claim near-cover success. */
namespace transfer {
using namespace audit;
bool same(Range a,Range b){return a.lower==b.lower&&a.upper==b.upper;}
bool same(const std::vector<Range>&a,const std::vector<Range>&b){
 return a.size()==b.size()&&std::equal(a.begin(),a.end(),b.begin(),[](Range x,Range y){return same(x,y);});
}
int run(int argc,char**argv){
 require(argc==8,"usage: transfer old.dat old.bin new.dat final.bin projection.txt marked-parents.bin threads");
 const Input O=read_input(argv[1]);Verifier V(argv[3],argv[4]);const Input& N=V.data;
 const int kN=N.states,B=N.bins(),T=N.types, g0=O.states,ng=kN*kN,E=N.extensions,J=std::stoi(argv[7]);
 require(T==32&&V.knots.size()==33&&J>=1&&J<=4,"unexpected band or worker shape");
 require(O.root==N.root&&O.first==N.first&&O.last==N.last&&O.types==T&&O.extensions==E&&same(O.bands,N.bands)&&same(O.grid,N.grid),"header changed");
 require(O.pairs.size()==N.pairs.size(),"pair table size changed");
 for(size_t j=0;j<O.pairs.size();++j){
  auto a=O.pairs[j],b=N.pairs[j];require(a.left==b.left&&a.right==b.right&&a.spine==b.spine,"move ordering or labels changed");
 }
 for(int t=0;t<T;++t)require(V.band_knots[t].first==t&&V.band_knots[t].second==t+1,"expected monotone atomic bands");
 std::vector<int>M;std::ifstream p(argv[5]);for(int i;p>>i;){require(i>=0&&i<g0,"bad side map");M.push_back(i);}
 require(p.eof()&&M.size()==kN,"malformed state projection");
 for(int i=0;i<kN;++i){
  const auto&a=O.sides[M[i]];const auto&b=N.sides[i];
  require(same(a.shape,b.shape)&&a.parity==b.parity&&a.anchor==b.anchor&&same(a.tails,b.tails),"coordinate data changed");
  for(int e=0;e<E;++e){
   const auto&x=a.transitions[e];const auto&y=b.transitions[e];
   if(y.state<0)continue;
   require(x.state>=0&&x.state==M[y.state]&&x.constant==y.constant&&x.spine==y.spine&&x.endpoint==y.endpoint&&same(x.derivative,y.derivative),"invalid transition transfer");
  }
 }
 std::vector<uint32_t> old(size_t(g0)*g0*B,0);
 std::ifstream f(argv[2],std::ios::binary);require(bool(f),"missing previous adopted mask");
 std::array<unsigned char,32> row{};
 for(auto&z:old){
  f.read(reinterpret_cast<char*>(row.data()),32);require(bool(f),"old adopted mask truncated");
  for(int t=0;t<T;++t){require(row[t]<=1,"bad previous mask bit");z|=uint32_t(row[t])<<t;}
 }
 require(f.peek()==EOF,"old adopted mask has trailing bytes");
 std::vector<uint16_t> pref(size_t(ng)*(B+1),0);
 for(int g=0;g<ng;++g){
  const auto o=M[g/kN]*g0+M[g%kN];
  for(int k=0;k<B;++k){
   const uint32_t a=old[size_t(o)*B+k],b=V.elementary[size_t(g)*B+k];
   require((a&b)==b,"new adopted parent was absent in verified old mask");
   pref[size_t(g)*(B+1)+k+1]=pref[size_t(g)*(B+1)+k]+(a!=b);
  }
 }
 auto met=[](const Transition&a,const Transition&b,Pair p){return a.state>=0&&b.state>=0&&(!p.spine||(a.spine&&b.spine));};
 struct Change { const Transition* x;const Transition* y; int old_child,new_child; };
 std::vector<unsigned char> changed(V.alive.size(),0);
 std::atomic<int> done=0;
 std::atomic<uint64_t> moved=0, kept=0, flat=0;
 std::vector<std::exception_ptr> errors(J);
 auto task=[&](int j){
  try{
   for(int g; (g=done.fetch_add(1))<ng;){
    const auto ol=O.sides[M[g/kN]].transitions.data(),orr=O.sides[M[g%kN]].transitions.data();
    const auto nl=N.sides[g/kN].transitions.data(),nr=N.sides[g%kN].transitions.data();
    std::vector<Change> candidates;
    for(auto p:O.pairs){
     const auto &l=ol[p.left], &r=orr[p.right], &a=nl[p.left], &b=nr[p.right];
     if(!met(l,r,p))continue;
     const int oc=l.state*g0+r.state;
     const int nc=met(a,b,p)?a.state*kN+b.state:-1;
     if(nc>=0 && pref[size_t(nc)*(B+1)+B]==0)continue;
     candidates.push_back({&l,&r,oc,nc});
    }
    for(int k=0;k<B;++k){
     uint32_t pieces=V.elementary[size_t(g)*B+k];if(!pieces)continue;
     bool check=false;
     for(const auto&m:candidates){
      int a,b; if(!V.mapped_bins(k,*m.x,*m.y,a,b))continue;
      if(m.new_child>=0&&pref[size_t(m.new_child)*(B+1)+b+1]==pref[size_t(m.new_child)*(B+1)+a])continue;
      uint32_t oldband=UINT32_MAX,newband=m.new_child>=0?UINT32_MAX:0;
      for(int q=a;q<=b&&oldband;++q)oldband&=old[size_t(m.old_child)*B+q];
      if(!oldband)continue;
      if(m.new_child>=0)for(int q=a;q<=b&&newband;++q)newband&=V.elementary[size_t(m.new_child)*B+q];
      require((oldband&newband)==newband,"unexpected new child bits");
      if(oldband!=newband){check=true;break;}
     }
     const uint64_t rows=__builtin_popcount(pieces);
     if(check){
      ++flat;moved+=rows;
      const auto a=V.index(g,k,0);
      std::copy(V.alive.begin()+a,V.alive.begin()+a+T,changed.begin()+a);
     }else kept+=rows;
    }
   }
  }catch(...){errors[j]=std::current_exception();}
 };
 std::vector<std::thread> pool;for(int j=0;j<J;++j)pool.emplace_back(task,j);
 for(auto& x:pool)x.join();for(auto& e:errors)if(e)std::rethrow_exception(e);
 require(moved+kept==std::count(V.alive.begin(),V.alive.end(),1),"partition count mismatch");
 std::ofstream out(argv[6],std::ios::binary);
 out.write(reinterpret_cast<const char*>(changed.data()),changed.size());out.close();
 require(bool(out),"cannot write marked parent mask");
 std::cout<<"{\"unchanged_parent_rows\":"<<kept<<",\"changed_parent_rows\":"<<moved
          <<",\"changed_parent_cells\":"<<flat<<",\"verified_old_states\":"<<g0
          <<",\"new_states\":"<<kN<<",\"all_candidate_rows\":"<<(moved+kept)
          <<",\"exact_partition\":true}\n";
 return 0;
}
}
int main(int argc,char**argv){
 try{return transfer::run(argc,argv);}
 catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 2;}
}
