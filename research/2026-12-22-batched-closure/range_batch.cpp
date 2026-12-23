// Range-indexed dependency worklist. Candidate masks are not evidence;
// only a complete exported closed subtable and independent replay count.
#define WIDTH_AS_LIBRARY
#include "worklist_verify.hpp"
#include <chrono>
#include <deque>
#include <unordered_set>
#include <set>
using U=uint32_t;
struct Dep{int row,lo,hi;bool operator<(const Dep& d)const{return tie(row,lo,hi)<tie(d.row,d.lo,d.hi);}};
struct Watch{int id,lo,hi;};
struct Batch{int row;Row bands;vector<Dep> deps;bool active=true;};
vector<Batch> batches;
vector<vector<Watch>> watchers;
vector<vector<int>> owners;
vector<uint64_t> wanted,proven;
vector<unsigned char> queued;
unordered_set<U> roots;
deque<int> pending;
int stride;
long long checks=0,verified=0,removed=0,invalidated=0,preferred=0,rootdead=0,stored_deps=0;
int cap,seconds;bool use_certified=true;
chrono::steady_clock::time_point t0;
bool bit(const vector<uint64_t>& v,int row,int a){return (v[size_t(row)*stride+a/64]>>(a%64))&1;}
void bitset(vector<uint64_t>& v,int row,int a,bool x){auto& k=v[size_t(row)*stride+a/64];uint64_t m=uint64_t(1)<<(a%64);if(x)k|=m;else k&=~m;}
bool present(const Row& r,int a){return any_of(r.begin(),r.end(),[&](Band b){return b.a<=a&&a<b.b;});}
void del_atom(Row& r,int a){
 for(auto it=r.begin();it!=r.end();++it)if(it->a<=a&&a<it->b){
  int l=it->a,h=it->b;
  if(l==a&&h==a+1)r.erase(it);else if(a==l)it->a++;else if(a==h-1)it->b--;
  else{it->b=a;r.insert(it+1,{a+1,h});}return;
 }
}
void enqueue(int id,bool front=false){if(!queued[id]){queued[id]=1;if(front)pending.push_front(id);else pending.push_back(id);}}
void update_certified(int id){
 Row out;for(int a=0;a<D;a++)if(bit(proven,id,a)){
  if(!out.empty()&&out.back().b==a)out.back().b++;else out.push_back({a,a+1});
 }certified[id]=move(out);
}
void invalidate(int b){
 auto& p=batches.at(b);if(!p.active)return;p.active=false;++invalidated;
 for(auto [l,h]:p.bands)for(int a=l;a<h;a++){check(bit(proven,p.row,a),"duplicate invalidation");bitset(proven,p.row,a,false);verified--;}
 update_certified(p.row);enqueue(p.row,true);
}
int own(int row,int atom){
 for(int i:owners[row]){const Batch& b=batches[i];if(b.active&&present(b.bands,atom))return i;}
 return -1;
}
void remove(int id,int a){
 check(present(table[id],a),"duplicate delete");
 if(bit(proven,id,a)){int b=own(id,a);check(b>=0,"missing local proof");invalidate(b);}
 bitset(wanted,id,a,false);del_atom(table[id],a);removed++;
 if(roots.count(U(id*D+a)))rootdead++;
 for(auto w:watchers[id])if(w.lo<=a&&a<w.hi)invalidate(w.id);
}
Row need_row(int id){
 Row out;for(int a=0;a<D;a++)if(bit(wanted,id,a)&&!bit(proven,id,a)){
  check(present(table[id],a),"requested deleted atom");
  if(!out.empty()&&out.back().b==a)out.back().b++;else out.push_back({a,a+1});
 }
 return out;
}
bool expired(){return checks>=cap||chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-t0).count()>=seconds||rootdead;}
void accept(int id,const Row& bands){
 vector<Dep> r,ds;
 for(auto z:used_rows)r.push_back({z.row,z.lo,z.hi});
 sort(r.begin(),r.end());
 for(auto z:r){
  if(!ds.empty()&&ds.back().row==z.row&&z.lo<=ds.back().hi)ds.back().hi=max(ds.back().hi,z.hi);
  else ds.push_back(z);
 }
 check(!ds.empty(),"missing donor capture");
 int b=batches.size();batches.push_back({id,bands,ds,true});owners[id].push_back(b);stored_deps+=ds.size();
 for(auto [l,h]:bands)for(int a=l;a<h;a++){
  check(!bit(proven,id,a)&&bit(wanted,id,a)&&present(table[id],a),"batch overlap");
  bitset(proven,id,a,true);verified++;
 }
 update_certified(id);
 for(auto z:ds){
  watchers[z.row].push_back({b,z.lo,z.hi});bool newneed=false;
  for(int a=z.lo;a<z.hi;a++){
   check(present(table[z.row],a),"stale child");
   if(!bit(wanted,z.row,a)){bitset(wanted,z.row,a,true);newneed=newneed||!bit(proven,z.row,a);}
  }
  if(newneed)enqueue(z.row);
 }
}
bool prove(int id,const Row& bands,bool pref){
 prefer_certified=pref;used_rows.clear();
 int g=id/W,k=id%W-W;Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{}};
 for(auto [a,b]:bands)q.need.push_back({a*Q,b*Q});
 return q.proof(0);
}
void try_batch(int id,Row bands){
 if(expired()||bands.empty())return;
 Row todo;
 for(auto [l,h]:bands)for(int a=l;a<h;a++)if(bit(wanted,id,a)&&!bit(proven,id,a)){
  if(!todo.empty()&&todo.back().b==a)todo.back().b++;else todo.push_back({a,a+1});
 }
 if(todo.empty())return;
 ++checks;
 bool ok=false;
 if(use_certified&&verified>256){ok=prove(id,todo,true);if(ok)preferred++;}
 if(!ok)ok=prove(id,todo,false);
 if(ok){accept(id,todo);return;}
 int n=0;for(auto [l,h]:todo)n+=h-l;
 if(n==1){remove(id,todo[0].a);return;}
 Row left,right;int count=0;
 for(auto [l,h]:todo){int split=min(h,max(l,l+n/2-count));if(l<split)left.push_back({l,split});if(split<h)right.push_back({split,h});count+=h-l;}
 try_batch(id,move(left));try_batch(id,move(right));
}
int main(int argc,char**argv)try{
 check(argc==9,"chart rows S depth max_queries seconds prefer output");
 S=stoi(argv[3]);depth=stoi(argv[4]);cap=stoi(argv[5]);seconds=stoi(argv[6]);use_certified=stoi(argv[7])!=0;
 check(1<=S&&S<=128&&1<=depth&&depth<=8,"params");load(argv[1],argv[2]);
 check(Int(table.size())*D<0xffffffffLL,"index");
 stride=(D+63)/64;
 certified.resize(table.size());wanted.resize(table.size()*stride);proven.resize(wanted.size());queued.resize(table.size());
 watchers.resize(table.size());owners.resize(table.size());
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 int id,a,b;
 while(cin>>id>>a>>b){
  check(0<=id&&id<int(table.size())&&0<=a&&a<b&&b<=D,"seed");
  for(int x=a;x<b;x++){check(present(table[id],x),"seed absent");roots.insert(U(id*D+x));bitset(wanted,id,x,true);}enqueue(id);
 }
 check(!roots.empty(),"missing roots");capture=true;t0=chrono::steady_clock::now();int steps=0;
 while(!pending.empty()&&!expired()){
   int id=pending.front();pending.pop_front();queued[id]=0;
   auto r=need_row(id);if(r.empty())continue;
   try_batch(id,move(r));steps++;
   if(!need_row(id).empty())enqueue(id);
   if(steps%512==0)cout<<"steps "<<steps<<" checks "<<checks<<" pending "<<pending.size()<<" verified "<<verified<<" removed "<<removed<<" invalidated "<<invalidated<<" preferred "<<preferred<<" batches "<<batches.size()<<" dep_ranges "<<stored_deps<<" elapsed "<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<endl;
 }
 bool ok=!rootdead&&all_of(roots.begin(),roots.end(),[](U p){return bit(proven,p/D,p%D);});
 if(ok){
    vector<bool> visited(batches.size(),false);deque<int> q;
    for(U p:roots){int i=own(p/D,p%D);check(i>=0,"root owner");q.push_back(i);}
    long long count=0;
    while(!q.empty()&&ok){
       int i=q.front();q.pop_front();if(visited[i])continue;visited[i]=true;const auto& B=batches[i];check(B.active,"inactive proof");count++;
       for(auto z:B.deps)for(int a=z.lo;a<z.hi;a++){int k=own(z.row,a);if(k<0){ok=false;break;}q.push_back(k);}
    }
    if(ok){
      vector<uint64_t> mark(wanted.size());long long atoms=0;
      for(int i=0;i<int(batches.size());i++)if(visited[i])for(auto [l,h]:batches[i].bands)for(int a=l;a<h;a++){
         int id=batches[i].row;if(!bit(mark,id,a)){bitset(mark,id,a,true);atoms++;}
      }
      ofstream f(argv[8]);for(int id=0;id<int(table.size());id++){
         Row out;for(int a=0;a<D;a++)if(bit(mark,id,a)){
            if(!out.empty()&&out.back().b==a)out.back().b++;else out.push_back({a,a+1});
         }for(auto [a,b]:out)f<<a<<" "<<b<<" ";f<<"\n";
      }check(bool(f),"write");cout<<"closed batches "<<count<<" atoms "<<atoms<<endl;
    }
 }
 cout<<"result "<<ok<<" steps "<<steps<<" checks "<<checks<<" pending "<<pending.size()<<" verified "<<verified<<" removed "<<removed<<" invalidated "<<invalidated<<" preferred "<<preferred<<" batches "<<batches.size()<<" dep_ranges "<<stored_deps<<" rootdead "<<rootdead<<" elapsed "<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<endl;
 return ok?0:2;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
