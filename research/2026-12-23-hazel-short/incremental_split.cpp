// Exploratory reverse-dependency repair for a fixed physical root.
// A failed sufficient inner-check deletes candidate atoms; this is not
// a necessary exclusion. Only an independently replayed positive closure
// supports the final interval.
#define WIDTH_AS_LIBRARY
#include "../2026-12-22-batched-closure/worklist_verify.hpp"
#include <chrono>
#include <deque>
#include <cstdint>
#include <numeric>
#include <functional>
using Mask=vector<uint64_t>;
Mask wanted,proven;
vector<unsigned char> queued;
deque<int> pending;
int stride;
struct Block {int row; Row target; vector<Capture> deps; bool live;};
vector<Block> blocks;
vector<vector<int>> reverse_deps;
long long checks=0,invalidations=0,removed=0,proved_atoms=0;
bool bit(const Mask& v,int row,int a){return (v[size_t(row)*stride+a/64]>>(a%64))&1;}
void setbit(Mask& v,int row,int a){v[size_t(row)*stride+a/64]|=uint64_t(1)<<(a%64);}
void clearbit(Mask& v,int row,int a){v[size_t(row)*stride+a/64]&=~(uint64_t(1)<<(a%64));}
bool present(const Row& r,int a){return any_of(r.begin(),r.end(),[&](Band b){return b.a<=a&&a<b.b;});}
void enqueue(int id){if(!queued[id]){queued[id]=1;pending.push_back(id);}}
Row bits_row(const Mask& bits,int id,bool need=false){
 Row out;for(int a=0;a<D;a++)if(bit(bits,id,a)&&present(table[id],a)&&(!need||!bit(proven,id,a))){
 if(!out.empty()&&out.back().b==a)out.back().b++;else out.push_back({a,a+1});}
 return out;
}
bool prove(int id,const Row& bands){
 prefer_certified=false;used_rows.clear();checks++;
 int g=id/W,k=id%W-W;Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{}};
 for(auto [a,b]:bands)q.need.push_back({a*Q,b*Q});
 return q.proof(0);
}
void remove_atom(int row,int a){
 Row out;
 for(auto [l,h]:table[row]){
  if(a<l||a>=h)out.push_back({l,h});
  else{if(l<a)out.push_back({l,a});if(a+1<h)out.push_back({a+1,h});}}
 table[row]=move(out);
}
void register_block(int row,const Row& target){
 // Collapse captured donor intervals before building the reverse graph.
 sort(used_rows.begin(),used_rows.end(),[](const Capture& a,const Capture& b){
  if(a.row!=b.row)return a.row<b.row;if(a.lo!=b.lo)return a.lo<b.lo;return a.hi<b.hi;});
 vector<Capture> deps;
 for(auto z:used_rows){
  if(!deps.empty()&&deps.back().row==z.row&&z.lo<=deps.back().hi)deps.back().hi=max(deps.back().hi,z.hi);
  else deps.push_back(z);}
 int index=blocks.size();blocks.push_back({row,target,move(deps),true});
 reverse_deps[row].push_back(index);
 for(auto [l,h]:target)for(int a=l;a<h;a++){
  check(bit(wanted,row,a)&&present(table[row],a)&&!bit(proven,row,a),"target invariant");
  setbit(proven,row,a);proved_atoms++;}
 int last=-1;
 for(auto z:blocks.back().deps){
  if(z.row!=last&&z.row!=row)reverse_deps[z.row].push_back(index);
  last=z.row;
  bool change=false;
  for(int a=z.lo;a<z.hi;a++){
   check(present(table[z.row],a),"donor absent");
   if(!bit(wanted,z.row,a)){setbit(wanted,z.row,a);change=true;}}
  if(change)enqueue(z.row);}
}
void invalidate(int row,int atom){
 for(int bid:reverse_deps[row]){
  auto &b=blocks[bid];if(!b.live)continue;
  bool bad=b.row==row&&present(b.target,atom);
  if(!bad)for(auto z:b.deps)if(z.row==row&&z.lo<=atom&&atom<z.hi){bad=true;break;}
  if(!bad)continue;
  b.live=false;invalidations++;
  for(auto [l,h]:b.target)for(int a=l;a<h;a++){
   check(bit(proven,b.row,a),"live block invariant");
   clearbit(proven,b.row,a);proved_atoms--;}
  enqueue(b.row);
  Row().swap(b.target);vector<Capture>().swap(b.deps);
 }
}
int main(int argc,char**argv)try{
 check(argc==7||argc==8,"chart rows S depth seconds output [previous-deletions]");
 S=stoi(argv[3]);depth=stoi(argv[4]);double seconds=stod(argv[5]);
 load(argv[1],argv[2]);
 if(argc==8){ifstream f(argv[7]);check(bool(f),"resume deletions");int r,u;long long n=0;
  while(f>>r>>u){check(0<=r&&r<int(table.size())&&0<=u&&u<D,"resume atom");if(present(table[r],u)){remove_atom(r,u);n++;}}
  check(f.eof(),"resume format");cout<<"resumed "<<n<<" deleted atoms"<<endl;}
 stride=(D+63)/64;wanted.resize(table.size()*stride);proven.resize(wanted.size());
 queued.resize(table.size());reverse_deps.resize(table.size());
 vector<pair<int,int>> roots;int row,a,b;
 while(cin>>row>>a>>b){check(0<=row&&row<int(table.size())&&0<=a&&a<b&&b<=D,"root");
 for(int i=a;i<b;i++){check(present(table[row],i),"root supplied");roots.push_back({row,i});setbit(wanted,row,i);}enqueue(row);}
 check(!roots.empty(),"root empty");
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);capture=true;
 auto start=chrono::steady_clock::now();auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
 ofstream log(string(argv[6])+".deletions");check(bool(log),"deletion log");
 long long pops=0;
 while(!pending.empty()&&elapsed()<seconds){
  int id=pending.front();pending.pop_front();queued[id]=0;
  Row need=bits_row(wanted,id,true);if(need.empty())continue;pops++;
  bool root_removed=false;
  function<void(Row)> repair=[&](Row ask){
   if(root_removed)return;
   Row current;vector<int> atoms;
   for(auto [l,h]:ask)for(int i=l;i<h;i++)
    if(present(table[id],i)&&!bit(proven,id,i)){
     atoms.push_back(i);
     if(!current.empty()&&current.back().b==i)current.back().b++;
     else current.push_back({i,i+1});}
   if(atoms.empty())return;
   if(prove(id,current)){register_block(id,current);return;}
   if(atoms.size()==1){
    int i=atoms[0];remove_atom(id,i);invalidate(id,i);removed++;log<<id<<" "<<i<<"\n";log.flush();
    for(auto [r,u]:roots)if(r==id&&u==i)root_removed=true;
    return;
   }
   Row halves[2];for(size_t k=0;k<atoms.size();k++){
    auto &v=halves[k>=atoms.size()/2];int i=atoms[k];
    if(!v.empty()&&v.back().b==i)v.back().b++;else v.push_back({i,i+1});}
   repair(halves[0]);repair(halves[1]);
  };
  repair(need);
  if(root_removed){cout<<"root removed "<<id<<" pops "<<pops<<" checks "<<checks<<" elapsed "<<elapsed()<<endl;return 2;}
  if(pops%4096==0)cout<<"pops "<<pops<<" checks "<<checks<<" removed "<<removed<<" active atoms "<<proved_atoms<<" pending "<<pending.size()<<" blocks "<<blocks.size()<<" invalidations "<<invalidations<<" elapsed "<<elapsed()<<endl;
 }
 log.flush();
 if(!pending.empty()){cout<<"CAPPED pops "<<pops<<" checks "<<checks<<" removed "<<removed<<" active atoms "<<proved_atoms<<" pending "<<pending.size()<<" blocks "<<blocks.size()<<" invalidations "<<invalidations<<" elapsed "<<elapsed()<<endl;return 2;}
 for(int i=0;i<int(table.size());i++)for(int a=0;a<D;a++)if(bit(wanted,i,a)&&present(table[i],a))check(bit(proven,i,a),"unproved final atom");
 // Final check of each retained dependency, prior to whole-table replay.
 for(auto &b:blocks)if(b.live)for(auto z:b.deps)for(int a=z.lo;a<z.hi;a++)check(bit(proven,z.row,a)&&present(table[z.row],a),"unproved final donor");
 ofstream out(argv[6]);for(int id=0;id<int(table.size());id++){for(auto [l,h]:bits_row(proven,id))out<<l<<" "<<h<<" ";out<<"\n";}
 check(bool(out),"write");
 cout<<"CLOSED atoms "<<proved_atoms<<" pops "<<pops<<" checks "<<checks<<" removed "<<removed<<" blocks "<<blocks.size()<<" invalidations "<<invalidations<<" elapsed "<<elapsed()<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
