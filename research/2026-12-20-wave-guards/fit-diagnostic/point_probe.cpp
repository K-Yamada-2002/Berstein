// Exhaustive word-pair outer test at one specified abstract shape/ratio point.
// All uncertain child bins are allowed (optimistic union). No proof search
// pruning, and neither a failure of spectra nor witness reachability is claimed.
#define WIDTH_AS_LIBRARY
#include "research/2026-12-20-width/verify.cpp"
int main(int argc,char** argv) try {
  check(argc==10,"point_probe chart rows S row x y ratio_index height max_digits");
  S=stoi(argv[3]); int id=stoi(argv[4]), sx=stoi(argv[5]), sy=stoi(argv[6]), sk=stoi(argv[7]);
  Int height=stoll(argv[8]); depth=stoi(argv[9]);
  F=1; load(argv[1],argv[2]);check(0<=id&&id<int(table.size())&&0<=sx&&sx<=S&&
    0<=sy&&sy<=S&&-W*T<=sk&&sk<=0&&0<=height&&height<=D*Q&&1<=depth&&depth<=10,"inputs");
  const int geom=id/W, bin=id%W-W;
  check(bin*T<=sk&&sk<=(bin+1)*T,"ratio outside row");
  const int i=geom/2/N,j=geom/2%N,sign=geom%2;
  tree.resize(N); make_tree(i); if(i!=j)make_tree(j);
  Int lambda=cut(sk);
  Query q{i,j,sign,{{sx,sx},{sy,sy},{sk,sk}},lambda,lambda,{}};
  array<int,11> words{},eligible{},full{},candidate{},sufficient{};
  std::array<std::vector<const Axis*>,11> byLength;
  for(const auto &y:tree[j])byLength[y.length].push_back(&y);
  for(const Axis& x:tree[i])for(int n=0;n<=depth-x.length;n++)for(auto yp:byLength[n]){
    const auto &y=*yp;
    int d=x.length+y.length;
    if(d>depth || (!d && x.state==i && y.state==j))continue;
    ++words[d];
    Segment L=x.segments[sx],R=y.segments[sy];
    Range w=L.width(),t=R.width();
    if(w.lo<=0 || t.lo<=0)throw runtime_error("nonpositive width");
    if(sign)R=R.reflect();
    int first=locate(lambda,w.hi,t.lo,false),last=locate(lambda,w.lo,t.hi,true);
    // Enlarge by one bin to include both assignments at exact rational cuts.
    first=max(first-1,-W);last=min(last+1,W-1);
    if(first>last)continue;
    const bool fits = !below(lambda,w.lo,t.hi,-W,false) &&
                      below(lambda,w.hi,t.lo,W,true);
    if(!fits)continue;
    ++eligible[d];
    auto outer=[&](int a,int b){
      Int l=q.project(Query::knot(L,a,false),Query::knot(R,a,false),false);
      Int h=q.project(Query::knot(L,b,true),Query::knot(R,b,true),true);
      return l<=height&&height<=h;
    };
    if(!outer(0,D))continue;
    ++full[d];
    int parity=sign^((x.length+y.length)&1);
    bool maybe=false, guaranteed=false;
    for(int k=first;k<=last;k++){
      if (below(lambda,w.lo,t.hi,k,false) ||
          !below(lambda,w.hi,t.lo,k+1,true)) continue;
      int ab=k<0 ? x.state*N+y.state : y.state*N+x.state;
      int cell=(2*ab+parity+1)*W+(k<0?k:-1-k);
      bool rev=(x.length%2)^(parity&&k>=0);
      for(auto [a,b]:table[cell]) {
        if(rev){int z=a;a=D-b;b=D-z;}
        if(!outer(a,b)) continue;
        maybe=true;
        if(!below(lambda,w.hi,t.lo,k,false) &&
           below(lambda,w.lo,t.hi,k+1,true)) {
          Int l=q.project(Query::knot(L,a,true),Query::knot(R,a,true),true);
          Int h=q.project(Query::knot(L,b,false),Query::knot(R,b,false),false);
          if(l<=height&&height<=h)guaranteed=true;
        }
      }
    }
    candidate[d]+=maybe;
    sufficient[d]+=guaranteed;
  }
  std::cout<<"depth,words,ratio_eligible,full_hull,candidate_mask,guaranteed\n";
  for(int d=0;d<=depth;d++)cout<<d<<","<<words[d]<<","<<eligible[d]<<","<<full[d]<<","<<candidate[d]<<","<<sufficient[d]<<"\n";
  return 0;
} catch (const std::exception &e){std::cerr<<e.what()<<"\n";return 1;}
