#define WIDTH_AS_LIBRARY
#include "verify_variant_capture.cpp"
#include <queue>
#include <tuple>
#include <bitset>
#ifndef MAXD
#define MAXD 256
#endif
#include <chrono>
using Bits=bitset<MAXD>;
Bits lowbits(int h){check(0<=h&&h<=MAXD,"mask endpoint");Bits z;z.set();return z>>(MAXD-h);}
Bits mask(int l,int h){return lowbits(h)^lowbits(l);}
template<class F>void runs(const Bits& b,F f){
 for(int i=0;i<D;){if(!b.test(i)){i++;continue;}int j=i+1;while(j<D&&b.test(j))j++;f(i,j);i=j;}
}
int firstbit(const Bits& b){for(int i=0;i<D;i++)if(b.test(i))return i;throw runtime_error("empty bitset");}
struct Block { Bits mask; vector<Capture> deps; };
void normalize_deps(vector<Capture>& deps) {
 sort(deps.begin(),deps.end(),[](Capture a,Capture b){return std::tie(a.row,a.lo,a.hi)<std::tie(b.row,b.lo,b.hi);});
 size_t out=0;
 for(auto x:deps) {
   if(out && deps[out-1].row==x.row && x.lo<=deps[out-1].hi)
      deps[out-1].hi=max(deps[out-1].hi,x.hi);
   else deps[out++]=x;
 }
 deps.resize(out);
}
int main(int argc,char**argv) try {
 check(argc==8,"repair_batch chart rows S depth seconds max_rows_per_bad_epoch out < id a b");
 S=stoi(argv[3]);depth=stoi(argv[4]);int seconds=stoi(argv[5]),cap=stoi(argv[6]);F=1;
 check(1<=S&&S<=128&&1<=depth&&depth<=16,"bad refinement");
 load(argv[1],argv[2]);load_shape_mask();load_variant_map();check(D<=MAXD,"batch mask too small");
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 int size=table.size();
 vector<Bits> avail(size),want(size),done(size),seed(size);
 vector<vector<Block>> cache(size);
 for(int id=0;id<size;id++)for(auto [a,b]:table[id])avail[id]|=mask(a,b);
 int id,a,b;while(cin>>id>>a>>b){
  check(0<=id&&id<size&&0<=a&&a<b&&b<=D,"bad seed");
  seed[id]|=mask(a,b);check((seed[id]&avail[id])==seed[id],"absent seed");
 }
 auto dump_candidate=[&](){
  const char* path=getenv("WAVE_CHECKPOINT");if(!path)return;
  string dest(path),tmp=dest+".tmp";
  ofstream out(tmp);check(bool(out),"checkpoint open");
  for(const auto& row:table){for(auto [a,b]:row)out<<a<<" "<<b<<" ";out<<"\n";}
  out.close();check(bool(out),"checkpoint write");
  check(rename(tmp.c_str(),dest.c_str())==0,"checkpoint rename");
 };
 auto start=chrono::steady_clock::now();
 auto expired=[&](){return chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-start).count()>=seconds;};
 capture=true;int removed=0,tests=0,hits=0;
 auto erase=[&](int id,Bits bad){
  avail[id]&=~bad;table[id].clear();runs(avail[id],[&](int a,int b){table[id].push_back({a,b});});
  removed+=bad.count();
 };
 auto prove=[&](int id,Bits z){
  Pieces need;runs(z,[&](int a,int b){need.push_back({a*Q,b*Q});});
  int g=id/W,k=id%W-W;Query test{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,need};
  used_rows.clear();tests++;return test.proof(0);
 };
 for(int epoch=0;!expired();epoch++){
  fill(want.begin(),want.end(),Bits{});fill(done.begin(),done.end(),Bits{});
  vector<bool> queued(size);queue<int> q;
  auto request=[&](int id,Bits z){
    check((avail[id]&z)==z,"unavailable dependency");
    want[id]|=z;if(!queued[id]&&(want[id]&~done[id]).any())q.push(id),queued[id]=true;
  };
  for(int i=0;i<size;i++)if(seed[i].any()){
   if((seed[i]&avail[i])!=seed[i]){cout<<"seed lost "<<i<<" removed "<<removed<<" tests "<<tests<<endl;return 2;}
   request(i,seed[i]);
  }
  int n=0,bad=0,atoms=0,base_removed=removed,first_bad=-1;
  while(!q.empty()&&!expired()&&(first_bad<0||n-first_bad<cap)){
   id=q.front();q.pop();queued[id]=false;want[id]&=avail[id];done[id]&=avail[id];
   Bits z=want[id]&~done[id];if(z.none())continue;
   n++;atoms+=z.count();
   // Valid exact proofs cached from earlier epochs.
   auto &saved=cache[id];
   for(size_t k=0;k<saved.size()&&z.any();){
    auto &v=saved[k];
    bool valid=all_of(v.deps.begin(),v.deps.end(),[&](Capture c){return (avail[c.row]&mask(c.lo,c.hi))==mask(c.lo,c.hi);});
    if(!valid){saved[k]=move(saved.back());saved.pop_back();continue;}
    Bits reuse=z&v.mask;if(reuse.any()){
     hits++;done[id]|=reuse;z&=~reuse;
     for(auto c:v.deps)request(c.row,mask(c.lo,c.hi));
    }k++;
   }
   auto verify=[&](auto&&self,Bits part)->void{
    if(part.none())return;
    if(prove(id,part)){
      Block v{part,used_rows};normalize_deps(v.deps);done[id]|=part;
      for(auto c:v.deps)request(c.row,mask(c.lo,c.hi));
      if(saved.size()<128)saved.push_back(move(v));
      return;
    }
    if(part.count()==1){
      ++bad;if(first_bad<0)first_bad=n;erase(id,part);if(bad<=5)cout<<"failed "<<id<<":"<<firstbit(part)<<endl;return;
    }
    int n=part.count()/2;Bits left,rest=part;
    for(int i=0;n&&i<D;i++)if(rest.test(i)){left.set(i);rest.reset(i);--n;}
    self(self,left);self(self,rest);
   };
   verify(verify,z);
   if(n%1000==0)cout<<"progress epoch "<<epoch<<" rows "<<n<<" atoms "<<atoms<<" pending "<<q.size()<<" bad "<<bad<<" tests "<<tests<<" cache "<<hits<<endl;
  }
  cout<<"epoch "<<epoch<<" rows "<<n<<" atoms "<<atoms<<" pending "<<q.size()<<" bad "<<bad<<" removed "<<removed<<" tests "<<tests<<" cache "<<hits<<endl;
  dump_candidate();
  if(!bad&&q.empty()){
    ofstream out(argv[7]);int rows=0,total=0;
    for(int i=0;i<size;i++){
     check(want[i]==done[i],"unfinished row");
     if(want[i].any())rows++,total+=want[i].count();
     runs(want[i],[&](int a,int b){out<<a<<" "<<b<<" ";});out<<"\n";
    }
    check(bool(out),"write");cout<<"closed candidate "<<rows<<" rows "<<total<<" atoms"<<endl;return 0;
  }
  if(removed==base_removed&&expired())break;
 }
 dump_candidate();
 cout<<"time limit removed "<<removed<<" tests "<<tests<<" cache "<<hits<<endl;
 return 3;
} catch(exception&e){cerr<<e.what()<<endl;return 1;}
