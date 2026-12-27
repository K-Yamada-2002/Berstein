// Discovery-only rooted search with the shape-dependent donor keys.
// Failed sufficient rows are deleted only from this candidate. Termination
// with a live rooted closure still requires independent exact replay.
#define WIDTH_AS_LIBRARY
#include "shape_product.cpp"
#include "run-mask.hpp"
#include <chrono>
#include <deque>
#include <map>
#include <unordered_set>
#include <functional>
struct Block{int r;Row target;vector<Capture>deps;bool live=true;};
unordered_map<int,Row> want,proved;
unordered_map<int,vector<int>> rev,owned;
vector<Block>blocks;
deque<int> todo;unordered_set<int>queued;
long long checks=0,removes=0,invalid=0,provedatoms=0;
void push(int r){if(queued.insert(r).second)todo.push_back(r);}
void need(int r,int a,int b){if(row_add(want[r],a,b))push(r);}
void record(int r,int a,int b){
 check(row_contains(want[r],a,b)&&row_contains(virtual_rows(r),a,b)&&!row_overlaps(proved[r],a,b),"target ownership");
 map<int,Row> dd;for(auto z:used_rows){check(row_contains(virtual_rows(z.row),z.lo,z.hi),"bad donor");row_add(dd[z.row],z.lo,z.hi);}
 vector<Capture> ds;int k=blocks.size();owned[r].push_back(k);rev[r].push_back(k);
 for(auto &[j,v]:dd){if(j!=r)rev[j].push_back(k);for(auto [l,h]:v){ds.push_back({j,l,h});need(j,l,h);}}
 blocks.push_back({r,{{a,b}},move(ds),true});row_add(proved[r],a,b);provedatoms+=b-a;
}
void fail_atom(int r,int a){
 check(row_contains(virtual_rows(r),a,a+1),"delete");
 auto it=virtual_table.find(r);if(it==virtual_table.end())it=virtual_table.emplace(r,raw_virtual_rows(r)).first;
 row_subtract(it->second,a,a+1);removes++;
 for(int k:rev[r]){auto&b=blocks[k];if(!b.live)continue;
   bool hit=b.r==r&&row_contains(b.target,a,a+1);if(!hit)for(auto z:b.deps)if(z.row==r&&z.lo<=a&&a<z.hi){hit=true;break;}
   if(hit){b.live=false;invalid++;for(auto [l,h]:b.target){check(row_contains(proved[b.r],l,h),"remove proof");row_subtract(proved[b.r],l,h);provedatoms-=h-l;}push(b.r);}
 }
}
long long timeouts=0,deferrals=0; bool budget_hit=false;
bool prove(int r,int a,int b){
 int base=r/(G*G),sx=r/G%G,sy=r%G,g=base/W,k=base%W-W;
 int gx=partL(base),gy=partR(base);check(sx<gx&&sy<gy,"parent shape grid");
 Query q{g/2/N,g/2%N,g%2,{{sx*S/gx,(sx+1)*S/gx},{sy*S/gy,(sy+1)*S/gy},{k*T,(k+1)*T}},0,0,{{a*Q,b*Q}}};
 checks++;used_rows.clear();failure_need.clear();move_order=getenv("PRODUCT_ORDER")?stoi(getenv("PRODUCT_ORDER")):0;check(0<=move_order&&move_order<=3,"order");budget_hit=false;local_remaining=getenv("PRODUCT_QUERY_CAP")?stoll(getenv("PRODUCT_QUERY_CAP")):-1;
 try{bool ok=q.proof(0);local_remaining=-1;return ok;}catch(LocalBudget&){timeouts++;budget_hit=true;local_remaining=-1;donor_mode=0;used_rows.clear();failure_need.clear();return false;}
}
void load_seed(const char*path,int root,int aa){
 ifstream in(path,ios::binary); auto get=[&](){uint32_t z;in.read((char*)&z,4);check(bool(in),"seed truncated");return int(z);};
 check(get()==0x48535031&&get()==N&&get()==W&&get()==D&&get()==G&&get()==S&&get()==depth&&get()==root&&get()==aa,"seed binding");
 int n=get();check(n>=0&&n<10000000,"seed count");
 auto allow=[&](int r,int a,int b){check(r>=0&&r<int(table.size())*G*G&&r/G%G<partL(r/(G*G))&&r%G<partR(r/(G*G))&&a>=0&&a<b&&b<=D&&row_contains(table[r/(G*G)],a,b),"seed row");
   if(!row_contains(raw_virtual_rows(r),a,b)){auto it=virtual_table.find(r);if(it==virtual_table.end())it=virtual_table.emplace(r,raw_virtual_rows(r)).first;row_add(it->second,a,b);}
 };
 for(int k=0;k<n;k++){int r=get(),nt=get(),nd=get();check(nt>0&&nt<=D&&nd>=0&&nd<1000000,"seed block");
  Block b; b.r=r;
  for(int t=0;t<nt;t++){int a=get(),h=get();allow(r,a,h);check(!row_overlaps(proved[r],a,h),"seed ownership");row_add(b.target,a,h);row_add(proved[r],a,h);provedatoms+=h-a;need(r,a,h);}
  owned[r].push_back(k);rev[r].push_back(k);
  int last=-1;for(int t=0;t<nd;t++){int j=get(),a=get(),h=get();allow(j,a,h);b.deps.push_back({j,a,h});need(j,a,h);if(j!=r&&j!=last)rev[j].push_back(k);last=j;}
  blocks.push_back(move(b));
 }
 check(in.peek()==EOF,"seed trailing");
 cout<<"LOADED "<<n<<" blocks "<<provedatoms<<" target atoms"<<endl;
}
void collect(int root,int aa){
 unordered_map<int,Row> reach;deque<int>q;unordered_set<int>in;
 auto add=[&](int r,int a,int b){if(row_add(reach[r],a,b)&&in.insert(r).second)q.push_back(r);};
 add(root,aa,aa+1);vector<unsigned char>keep(blocks.size());long long pruned=0;
 while(!q.empty()){int r=q.front();q.pop_front();in.erase(r);auto it=owned.find(r);if(it==owned.end())continue;
   for(int k:it->second){auto&x=blocks[k];if(!x.live||keep[k])continue;bool hit=false;for(auto [a,b]:x.target)if(row_overlaps(reach[r],a,b)){hit=true;break;}
   if(!hit)continue;keep[k]=1;for(auto [a,b]:x.target)add(r,a,b);
   for(auto d:x.deps){check(row_contains(virtual_rows(d.row),d.lo,d.hi),"live donor missing");add(d.row,d.lo,d.hi);}
   }
 }
 for(size_t k=0;k<blocks.size();k++){auto&b=blocks[k];if(b.live&&!keep[k]){b.live=false;pruned++;for(auto [a,h]:b.target){check(row_contains(proved[b.r],a,h),"gc proof");row_subtract(proved[b.r],a,h);provedatoms-=h-a;}}}
 want.swap(reach);todo.clear();queued.clear();long long missing=0;
 for(auto&[r,v]:want){Row m=row_difference(v,proved[r]);for(auto [a,b]:m)missing+=b-a;if(!m.empty())push(r);}
 if(getenv("PRODUCT_PRIORITIZE")){
  vector<pair<long long,int>> order;for(int r:todo){long long a=0;for(auto [l,h]:row_difference(want[r],proved[r]))a+=h-l;long long consumers=0;for(int k:rev[r])if(blocks[k].live)consumers++;order.push_back({a*max(1LL,consumers),r});}
  sort(order.rbegin(),order.rend());todo.clear();for(auto [score,r]:order)todo.push_back(r);
 }
 cout<<"GC pruned "<<pruned<<" proved "<<provedatoms<<" wanted_rows "<<want.size()<<" pending_rows "<<todo.size()<<" missing "<<missing<<endl;
}
void save(const string&name,int root,int a){
 ofstream out(name,ios::binary);auto put=[&](uint32_t u){out.write((char*)&u,4);};int n=count_if(blocks.begin(),blocks.end(),[](auto&b){return b.live;});
 for(uint32_t x:{0x48535031u,uint32_t(N),uint32_t(W),uint32_t(D),uint32_t(G),uint32_t(S),uint32_t(depth),uint32_t(root),uint32_t(a),uint32_t(n)})put(x);
 for(auto&b:blocks)if(b.live){put(b.r);put(b.target.size());put(b.deps.size());for(auto [a,h]:b.target){put(a);put(h);}for(auto z:b.deps){put(z.row);put(z.lo);put(z.hi);}}
 check(bool(out),"save");ofstream del(name+".deletions");for(auto&[r,v]:virtual_table){Row lost=row_difference(table[r/(G*G)],v);for(auto [a,h]:lost)del<<r<<' '<<a<<' '<<h<<'\n';}
 if(midpoint_prune&&midpoint_samples==1){
   vector<int> keys;for(auto&[r,v]:midpoint_cache)if(!row_difference(table[r/(G*G)],v).empty())keys.push_back(r);
   sort(keys.begin(),keys.end());ofstream audit(name+".midpoint-sample");int n=0;
   for(int r:keys){auto lost=row_difference(table[r/(G*G)],midpoint_cache.at(r));for(auto [a,b]:lost){
       audit<<r<<' '<<a<<' '<<b<<'\n';
       if(++n>=128)break;
     }if(n>=128)break;}
 }
}
int main(int argc,char**argv)try{
 check(argc==13,"chart base-mask G S depth base-row sx sy atom pops sec checkpoint");
 G=stoi(argv[3]);S=stoi(argv[4]);depth=stoi(argv[5]);check(0<G&&G<=16&&S>0&&S<=128&&S%G==0&&depth>0&&depth<=8,"grids");load(argv[1],argv[2]);check(F==1&&int64_t(table.size())*G*G<=INT32_MAX,"virtual chart size");load_shape_mask();
 if(const char*p=getenv("SHAPE_PARTITION")){subdivision.assign(table.size(),1);ifstream ff(p);int r;while(ff>>r){check(0<=r&&r<int(table.size()),"partition row");subdivision[r]=G;}check(ff.eof(),"partition parse");}
 if(const char*p=getenv("SHAPE_AXIS_MODE"))axis_mode=stoi(p);check(0<=axis_mode&&axis_mode<=2,"axis mode");
 if(getenv("PRODUCT_TIER")){tiered=true;virtual_proved=&proved;virtual_wanted=&want;demanded_view=&table;}

 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);capture=true;
 if(getenv("PRODUCT_MIDPOINT")){midpoint_prune=true;if(const char*p=getenv("PRODUCT_SAMPLES"))midpoint_samples=stoi(p);check(depth>=3&&(midpoint_samples==1||midpoint_samples==9),"midpoint depth/samples");prepare_midpoint();}
 int base=stoi(argv[6]),sx=stoi(argv[7]),sy=stoi(argv[8]),a=stoi(argv[9]);int root=virtual_id(base,sx,sy);
 check(row_contains(virtual_rows(root),a,a+1),"root unavailable");need(root,a,a+1);
 if(const char*p=getenv("PRODUCT_SEED")){load_seed(p,root,a);collect(root,a);}
 long limit=stol(argv[10]);double seconds=stod(argv[11]);string path=argv[12];
 auto start=chrono::steady_clock::now();auto used=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
 long pops=0;bool failed=false;
 function<void(int,int,int)>tryband=[&](int r,int a0,int h){
   if(used()>=seconds||failed)return;
   if(prove(r,a0,h)){record(r,a0,h);return;}
   if(h-a0>1){int m=(a0+h)/2;tryband(r,a0,m);tryband(r,m,h);return;}
   if(budget_hit){deferrals++;return;}fail_atom(r,a0);if(r==root&&a0==a)failed=true;
 };
 while(!todo.empty()&&pops<limit&&used()<seconds&&!failed){
   int r=todo.front();todo.pop_front();queued.erase(r);
   Row m=row_intersect(row_difference(want[r],proved[r]),virtual_rows(r));if(m.empty())continue;
   pops++;for(auto [l,h]:m){if(failed)break;tryband(r,l,h);}
   if(pops%128==0)cout<<"pops "<<pops<<" checks "<<checks<<" deletes "<<removes<<" invalid "<<invalid<<" active "<<provedatoms<<" pending "<<todo.size()<<" elapsed "<<used()<<endl;
   if(pops%1024==0){collect(root,a);save(path,root,a);}
 }
 collect(root,a);save(path,root,a);
 cout<<"FINAL pops "<<pops<<" checks "<<checks<<" deletes "<<removes<<" invalidations "<<invalid<<" proved "<<provedatoms<<" pending "<<todo.size()<<" root_deleted "<<failed<<" midpoint_rows "<<midpoint_rows<<" midpoint_lost "<<midpoint_lost<<" seconds "<<used()<<endl;
 cout<<"budget timeouts "<<timeouts<<" deferrals "<<deferrals<<endl;return !failed&&todo.empty()?0:2;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
