// Direct exact capture for already demanded donor bands. All new donor
// atoms are forbidden by the fixed demanded mask; no closure is asserted.
#define WIDTH_AS_LIBRARY
#include "ordered/partial_reroute_verify.cpp"
#include "ordered/run-mask.hpp"
#include <chrono>
#include <functional>
#include <numeric>
#include <map>
int main(int argc,char**argv)try{
 check(argc==8,"chart rows deletion seed output maxrows seconds");
 S=16;depth=8;load(argv[1],argv[2]);load_shape_mask();
 ifstream del(argv[3]);int row,z;while(del>>row>>z)row_subtract(table[row],z,z+1);check(del.eof(),"deletions");
 ifstream f(argv[4],ios::binary);auto get=[&](){uint32_t a;f.read((char*)&a,4);check(bool(f),"checkpoint");return int(a);};
 check(get()==0x48475a31&&get()==N&&get()==W&&get()==D&&get()==S&&get()==depth,"binding");int n=get(),R=table.size();
 vector<Row>wanted(R),proved(R);vector<int>consumers(R);
 for(int k=0;k<n;k++){
  int r=get(),nt=get(),nd=get();check(0<=r&&r<R&&nt>0&&nd>=0,"block");
  for(int t=0;t<nt;t++){int l=get(),h=get();check(row_contains(table[r],l,h)&&!row_overlaps(proved[r],l,h),"target");row_add(proved[r],l,h);row_add(wanted[r],l,h);}
  int prev=-1;for(int t=0;t<nd;t++){int j=get(),l=get(),h=get();check(0<=j&&j<R&&row_contains(table[j],l,h),"donor");row_add(wanted[j],l,h);if(j!=prev)consumers[j]++;prev=j;}
 }
 check(f.peek()==EOF,"trailing");f.close();
 vector<pair<long long,int>> tasks;
 for(int i=0;i<R;i++){auto need=row_difference(wanted[i],proved[i]);long long a=0;for(auto [l,h]:need)a+=h-l;if(a)tasks.push_back({a*max(1,consumers[i]),i});}
 sort(tasks.rbegin(),tasks.rend());
 int halo=0;if(const char*v=getenv("POOL_HALO"))halo=stoi(v);check(0<=halo&&halo<=32,"halo");
 int binhalo=0;if(const char*v=getenv("POOL_BIN_HALO"))binhalo=stoi(v);check(0<=binhalo&&binhalo<=4,"bin halo");vector<Row> permitted(R);long long added=0;
 for(int i=0;i<R;i++){Row band;int b=i%W;for(int j=max(0,b-binhalo);j<=min(W-1,b+binhalo);j++)for(auto [l,h]:wanted[i-b+j])row_add(band,max(0,l-halo),min(D,h+halo));permitted[i]=getenv("POOL_FULL")?table[i]:row_intersect(band,table[i]);check(row_subset(wanted[i],permitted[i]),"wanted outside permitted");for(auto [l,h]:permitted[i])added+=row_missing(wanted[i],l,h);}
 cerr<<"HALO "<<halo<<" new allowed atoms "<<added<<endl;table=permitted; if(getenv("POOL_TIERED")){tiered=true;frontier_tier=false;proved_view=proved;demanded_view=&wanted;}
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);capture=true;
 ofstream out(argv[5],ios::binary);auto put=[&](uint32_t x){out.write((char*)&x,4);};
 for(uint32_t v:{uint32_t(0x48475a31),uint32_t(N),uint32_t(W),uint32_t(D),uint32_t(S),uint32_t(depth),uint32_t(0)})put(v);
 int maxrows=stoi(argv[6]);double seconds=stod(argv[7]);
 int blocks=0,checked=0,nrows=0;long long gain=0,donoratoms=0;
 auto start=chrono::steady_clock::now();auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
 auto run=[&](int r,int l,int h){
    checked++;int g=r/W,k=r%W-W;
    Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{{l*Q,h*Q}}};
    move_order=0;if(const char * v=getenv("POOL_ORDER"))move_order=stoi(v);check(0<=move_order&&move_order<=3,"move order");used_rows.clear();failure_need.clear();bool ok=q.proof(0);if(!ok)return false;
    map<int,Row> dep;for(auto a:used_rows){check(row_contains(permitted[a.row],a.lo,a.hi),"new obligation");row_add(dep[a.row],a.lo,a.hi);}
    int nd=0;long long cost=0;for(auto &[i,row]:dep){nd+=row.size();for(auto [l,h]:row)cost+=row_missing(wanted[i],l,h);}
 if(2*cost>h-l)return false; // strict local gain/cost bound; later import computes union again
    put(r);put(1);put(nd);put(l);put(h);for(auto &[i,row]:dep)for(auto [a,b]:row){put(i);put(a);put(b);donoratoms+=b-a;}
    blocks++;gain+=h-l;return true;
 };
 function<void(int,int,int)> visit=[&](int r,int l,int h){
    if(elapsed()>=seconds)return;
    if(run(r,l,h))return;
    if(h-l<=4)return;
    int m=(l+h)/2;visit(r,l,m);visit(r,m,h);
 };
 int start_index=0,shard=0,shards=1;
 if(const char*v=getenv("POOL_BEGIN"))start_index=stoi(v);
 if(const char*v=getenv("POOL_SHARD"))shard=stoi(v);
 if(const char*v=getenv("POOL_SHARDS"))shards=stoi(v);
 check(0<=start_index&&0<=shard&&shard<shards&&shards<=16,"shards");
 for(int k=start_index+shard;k<int(tasks.size());k+=shards){
    int r=tasks[k].second;
    if(nrows>=maxrows||elapsed()>=seconds)break;
    Row need=row_difference(wanted[r],proved[r]);
    for(auto [l,h]:need)visit(r,l,h);nrows++;
    if(nrows%128==0)cout<<"rows "<<nrows<<" queries "<<checked<<" blocks "<<blocks<<" gain "<<gain<<" elapsed "<<elapsed()<<endl;
 }
 out.seekp(24);put(blocks);out.close();check(bool(out),"pool finish");
 cout<<"FINAL rows "<<nrows<<" queries "<<checked<<" blocks "<<blocks<<" gain "<<gain<<" donor atoms "<<donoratoms<<" seconds "<<elapsed()<<endl;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
