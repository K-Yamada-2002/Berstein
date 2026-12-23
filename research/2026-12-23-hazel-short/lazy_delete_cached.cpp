// Demand-driven exact inner-cover discovery. Deletions are heuristic
// (failure of a sufficient checker), never a spectral exclusion.
#define WIDTH_AS_LIBRARY
#include "../2026-12-22-batched-closure/worklist_verify.hpp"
#include <chrono>
#include <deque>
#include <unordered_map>
#include <cstdint>
using Mask=vector<uint64_t>;
Mask wanted,proven;
vector<unsigned char> queued;
deque<int> pending;
int stride;
bool bit(const Mask& v,int row,int a){return (v[size_t(row)*stride+a/64]>>(a%64))&1;}
void setbit(Mask& v,int row,int a){v[size_t(row)*stride+a/64]|=uint64_t(1)<<(a%64);}
bool present(const Row& r,int a){return any_of(r.begin(),r.end(),[&](Band b){return b.a<=a&&a<b.b;});}
void enqueue(int id){if(!queued[id]){queued[id]=1;pending.push_back(id);}}
Row demand(int id,bool need){
 Row out;for(int a=0;a<D;a++)if(bit(wanted,id,a)&&(!need||!bit(proven,id,a))){
 if(!out.empty()&&out.back().b==a)out.back().b++;else out.push_back({a,a+1});}
 return out;
}
struct Cached { Row bands; vector<Capture> deps; };
unordered_map<int,vector<Cached>> cache;
long long hits=0,misses=0;
bool same(const Row& x,const Row& y) {
 return x.size()==y.size()&&equal(x.begin(),x.end(),y.begin(),[](Band a,Band b){return a.a==b.a&&a.b==b.b;});
}
bool valid(const vector<Capture>& ds){
 for(auto z:ds){bool found=false;for(auto a:table[z.row])if(a.a<=z.lo&&z.hi<=a.b){found=true;break;}if(!found)return false;}
 return true;
}
bool prove_raw(int id,const Row& bands){
 prefer_certified=false;used_rows.clear();
 int g=id/W,k=id%W-W;Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{}};
 for(auto [a,b]:bands)q.need.push_back({a*Q,b*Q});
 return q.proof(0);
}
bool prove(int id,const Row& bands){
 auto& bucket=cache[id];
 for(auto it=bucket.begin();it!=bucket.end();){
  if(!same(it->bands,bands)){++it;continue;}
  if(valid(it->deps)){used_rows=it->deps;hits++;return true;}
  it=bucket.erase(it);
 }
 misses++;bool ok=prove_raw(id,bands);
 if(ok){if(bucket.size()>=8)bucket.erase(bucket.begin());bucket.push_back({bands,used_rows});}
 return ok;
}
void remove_atom(int row,int a){
 Row out;
 for(auto [l,h]:table[row]) {
  if(a<l||a>=h)out.push_back({l,h});
  else{if(l<a)out.push_back({l,a});if(a+1<h)out.push_back({a+1,h});}}
 table[row]=move(out);
}
void adddeps(){
 for(auto z:used_rows){bool changed=false;for(int a=z.lo;a<z.hi;a++){
  check(present(table[z.row],a),"donor absent");
  if(!bit(wanted,z.row,a)){setbit(wanted,z.row,a);changed=true;}}
  if(changed)enqueue(z.row);}
}
int main(int argc,char**argv)try{
 check(argc==8||argc==9,"chart rows S depth attemptLimit seconds output [previous-deletions]");
 S=stoi(argv[3]);depth=stoi(argv[4]);int cap=stoi(argv[5]),seconds=stoi(argv[6]);
 load(argv[1],argv[2]);
 if(argc==9){ifstream f(argv[8]);check(bool(f),"resume deletions");int r,u;long long n=0;
 while(f>>r>>u){check(0<=r&&r<int(table.size())&&0<=u&&u<D,"resume atom");if(present(table[r],u)){remove_atom(r,u);n++;}}
 check(f.eof(),"resume format");cout<<"resumed "<<n<<" removed atoms"<<endl;}
 stride=(D+63)/64;wanted.resize(table.size()*stride);proven.resize(wanted.size());
 queued.resize(table.size());
 vector<pair<int,int>> roots;int row,a,b;
 while(cin>>row>>a>>b){check(0<=row&&row<int(table.size())&&0<=a&&a<b&&b<=D,"root");
 for(int i=a;i<b;i++){check(present(table[row],i),"root supplied");roots.push_back({row,i});}}
 check(!roots.empty(),"root empty");
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);capture=true;
 auto start=chrono::steady_clock::now();
 auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
 ofstream log(string(argv[7])+".deletions");check(bool(log),"deletion log");
 long long attempts=0,checks=0,deletions=0;
 for(;attempts<cap&&elapsed()<seconds;attempts++){
  // An exact positive result on each demanded row with a finite
  // recursively closed set of recorded dependency rows is sufficient.
  fill(wanted.begin(),wanted.end(),0);fill(proven.begin(),proven.end(),0);
  fill(queued.begin(),queued.end(),0);pending.clear();
  for(auto [r,i]:roots){if(!present(table[r],i)){cout<<"root removed "<<r<<" "<<i<<" after "<<attempts<<" attempts\n";return 2;}
   setbit(wanted,r,i);enqueue(r);}
  bool changed=false;long long local=0,verified=0;
  while(!pending.empty()&&elapsed()<seconds){
   int id=pending.front();pending.pop_front();queued[id]=0;
   Row b=demand(id,true);if(b.empty())continue;checks++;local++;
   bool ok=prove(id,b);
   if(ok){adddeps();for(auto [l,h]:b)for(int i=l;i<h;i++){setbit(proven,id,i);verified++;}continue;}
   // Distinguish failure of a grouped height query from individual
   // atom failure; individual cover may use different choices.
   vector<int> bad;
   for(auto [l,h]:b)for(int i=l;i<h;i++){
     Row one{{i,i+1}};checks++;
     if(prove(id,one)){adddeps();setbit(proven,id,i);verified++;}
     else bad.push_back(i);
   }
   if(bad.empty())continue;
   for(int i:bad){remove_atom(id,i);log<<id<<" "<<i<<"\n";deletions++;}
   log.flush();changed=true;
   cout<<"attempt "<<attempts<<" local "<<local<<" verified "<<verified<<" delete "<<id<<" count "<<bad.size()<<" total "<<deletions<<" checks "<<checks<<" hits "<<hits<<" misses "<<misses<<" sec "<<elapsed()<<endl;
   break;
  }
  if(elapsed()>=seconds)break;
  if(changed)continue;
  check(pending.empty(),"unexpected pending");
  for(size_t i=0;i<wanted.size();i++)check(wanted[i]==proven[i],"incomplete demand closure");
  ofstream out(argv[7]);for(int id=0;id<int(table.size());id++){
   for(auto [a,b]:demand(id,false))out<<a<<" "<<b<<" ";out<<"\n";}
  check(bool(out),"write");
  cout<<"CLOSED "<<verified<<" atoms attempts "<<attempts<<" checks "<<checks<<" deletions "<<deletions<<" hits "<<hits<<" misses "<<misses<<" elapsed "<<elapsed()<<endl;
  return 0;
 }
 cout<<"CAPPED attempts "<<attempts<<" checks "<<checks<<" deletions "<<deletions<<" hits "<<hits<<" misses "<<misses<<" elapsed "<<elapsed()<<endl;
 return 2;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
