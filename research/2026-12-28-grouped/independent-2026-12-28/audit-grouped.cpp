// Independent grouped-history audit: track the two long origins with
// distinct tagged prefix sets, then compare their OR with the
// implementation's coalesced labels. No cover search.
#define SHIFT_AS_LIBRARY
#include "main.cpp"
#include <cstdint>
using Bits=uint64_t;
Range step_shape2(Range a,int d){
 return {floor_q(Wide(Q)*Q,d*Q+a.hi),ceil_q(Wide(Q)*Q,d*Q+a.lo)};
}
bool inside2(Range a,Range b){return b.lo<=a.lo&&a.hi<=b.hi;}
int main(int argc,char**argv)try{
 check(argc==7,"chart rows bres lowres short long <alarms");
 int count=prepare(argv);check(rules.size()==6,"rules");
 int bans=0;
 for(int j=0;j<2;j++){
  ifstream f(argv[5+j]);int from;string pre;check(bool(f>>from>>pre),"history");
  hist.init(j,from,pre,rules[5].core);
  int i,z,d,k;
  while(!(f>>ws).eof()){check(bool(f>>i>>z>>d>>k),"ban");hist.add(j,i,z,d,k);bans++;}
 }
 check(bans==146,"ban count");
 const array<string,3> patterns={"1321131211231","121321131211231","121321131211231"};
 const array<int,3> origins={6,6,5};
 const array<int,3> bases={0,16,32};
 array<Bits,3> read{};array<Bits,34> fresh{};
 // Distinct status bits even after the paths coalesce.
 int shape_tests=0;
 for(int p=0;p<3;p++){
  int i=origins[p];fresh[i]|=1ULL<<bases[p];
  auto r=sides[i].shape;
  for(int k=0;k<=int(patterns[p].size());k++){
   const int target=p==0?k:16+k;
   check(inside2(r,hist.reach[target]),"grouped shape hull misses literal origin");
   ++shape_tests;
   if(k==int(patterns[p].size()))break;
   int d=patterns[p][k]-'1';
   read[d]|=1ULL<<(bases[p]+k);
   i=sides[i].next[d];check(0<=i&&i<34,"ordinary");
   r=step_shape2(r,d+1);
  }
 }
 using State=pair<int,Bits>;
 vector<State> queue;set<State> seen;
 auto add=[&](State s){if(seen.insert(s).second)queue.push_back(s);};
 auto advance=[&](State s,int d){
  int i=sides[s.first].next[d];check(0<=i&&i<34,"edge");
  return State{i,((s.second&read[d])<<1)|fresh[i]};
 };
 for(int i:{1,32})add({i,0});
 for(size_t k=0;k<queue.size();k++)for(int d=0;d<3;d++)
  if(sides[queue[k].first].next[d]>=0)add(advance(queue[k],d));
 auto label=[](Bits bits,int n)->bool{
   if(n<16)return bool(bits&(1ULL<<n));
   return bool(bits&((1ULL<<n)|(1ULL<<(n+16))));
 };
 uint64_t hands=0,contexts=0,tests=0,tagged5_only=0,tagged6_only=0,tagged_both=0,uncond=0;
 for(auto s:queue){
  int i=s.first;
  for(int source:{i,sides[i].partial}){
   if(source<0)continue;
   ++contexts;
   for(int u=0;u<int(tree[source].size());u++){
    ++hands;State dest=s;
    for(char d:word[source][u])dest=advance(dest,d-'1');
    check(tree[source][u].state==dest.first||tree[source][u].state==sides[dest.first].partial,"menu");
    for(int j=0;j<2;j++)for(int k=0;k<=int(patterns[j].size());k++){
     int n=bases[j]+k;
     int v=hist.before({source,u,0},n);
     check(v==-1||v==-2||(bases[j]<=v&&v<=n),"inverse index");
     bool inverse=v==-1||(v>=0&&label(s.second,v));
     check(inverse==label(dest.second,n),"tagged grouped disagreement");
     if(v==-1)++uncond;
     if(j){
       bool b6=dest.second&(1ULL<<n),b5=dest.second&(1ULL<<(n+16));
       if(b6&&b5)++tagged_both;
       else if(b6)++tagged6_only;
       else if(b5)++tagged5_only;
     }
     ++tests;
    }
   }
  }
 }
 check(tagged5_only&&tagged6_only,"both changed origin paths exercised");
 cout<<"{\"flags\":"<<count<<",\"bans\":"<<bans<<",\"tagged_states\":"<<queue.size()
     <<",\"tagged_contexts\":"<<contexts<<",\"hands\":"<<hands
     <<",\"tests\":"<<tests<<",\"tagged5_only\":"<<tagged5_only
     <<",\"tagged6_only\":"<<tagged6_only<<",\"tagged_both\":"<<tagged_both
     <<",\"unconditional_preimages\":"<<uncond<<",\"literal_origin_shape_bounds\":"<<shape_tests<<"}\n";
 return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
