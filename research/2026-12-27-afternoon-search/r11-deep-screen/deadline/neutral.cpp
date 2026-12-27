// Fixed wanted-set local saturation for shape-product rows. No new donor
// atom is permitted, so successful captures reduce the existing deficit.
#define WIDTH_AS_LIBRARY
#include "shape_product.cpp"
#include "run-mask.hpp"
#include <chrono>
#include <functional>
#include <map>
unordered_map<int,Row> P,Wanted;
int main(int argc,char**argv)try{
 check(argc==8,"chart base-mask seed out maxrows seconds order");ifstream f(argv[3],ios::binary);
 auto get=[&](){uint32_t v;f.read((char*)&v,4);check(bool(f),"short");return int(v);};
 check(get()==0x48535031,"magic");int nn=get(),ww=get(),dd=get();G=get();S=get();depth=get();int root=get(),ra=get(),n=get();
 check(G>0&&G<=16&&S>0&&S<=128&&S%G==0&&depth>0&&depth<=8,"grids");
 load(argv[1],argv[2]);check(F==1&&int64_t(table.size())*G*G<=INT32_MAX&&N==nn&&W==ww&&D==dd,"binding");load_shape_mask();
 if(const char*p=getenv("SHAPE_PARTITION")){subdivision.assign(table.size(),1);ifstream ff(p);int r;while(ff>>r){check(0<=r&&r<int(table.size()),"partition");subdivision[r]=G;}check(ff.eof(),"partition");}
 if(const char*p=getenv("SHAPE_AXIS_MODE"))axis_mode=stoi(p);check(0<=axis_mode&&axis_mode<=2,"axis");
 auto validid=[&](int id){return 0<=id&&id<int(table.size())*G*G&&id/G%G<partL(id/(G*G))&&id%G<partR(id/(G*G));};
 unordered_map<int,int>consumers;
 for(int k=0;k<n;k++){int r=get(),nt=get(),nd=get();check(validid(r)&&nt>0&&nt<=D&&nd>=0,"block");
  for(int t=0;t<nt;t++){int a=get(),b=get();check(0<=a&&a<b&&b<=D&&!row_overlaps(P[r],a,b)&&row_contains(raw_virtual_rows(r),a,b),"target");row_add(P[r],a,b);row_add(Wanted[r],a,b);}
  int last=-1;for(int t=0;t<nd;t++){int j=get(),a=get(),b=get();check(validid(j)&&0<=a&&a<b&&b<=D&&row_contains(raw_virtual_rows(j),a,b),"donor");row_add(Wanted[j],a,b);if(j!=last)consumers[j]++;last=j;}
 }
 check(f.peek()==EOF&&validid(root)&&0<=ra&&ra<D,"trailing/root");row_add(Wanted[root],ra,ra+1);
 vector<pair<long long,int>> tasks;long long missing=0;
 for(auto&[r,v]:Wanted){Row m=row_difference(v,P[r]);long long a=0;for(auto [l,h]:m)a+=h-l;if(a){tasks.push_back({a*max(1,consumers[r]),r});missing+=a;}}
 sort(tasks.rbegin(),tasks.rend());cout<<"seed blocks "<<n<<" missing "<<missing<<" rows "<<tasks.size()<<endl;
 virtual_table=Wanted;
 if(const char* path=getenv("NEUTRAL_ALLOWED")){virtual_table.clear();ifstream ff(path);int r,a,b;while(ff>>r>>a>>b){check(validid(r)&&0<=a&&a<b&&b<=D,"allowed");row_add(virtual_table[r],a,b);}check(ff.eof(),"allowed parse");
 for(auto &[r,v]:Wanted)for(auto[a,b]:v)check(row_contains(virtual_table[r],a,b),"allowed wanted");}
 fixed_virtual=true;int declared_depth=depth;if(const char*p=getenv("NEUTRAL_DEPTH"))depth=stoi(p);check(0<depth&&depth<=declared_depth,"local depth");tree.resize(N);for(int i=0;i<N;i++)make_tree(i);capture=true;
 ofstream out(argv[4],ios::binary);auto put=[&](uint32_t v){out.write((char*)&v,4);};for(uint32_t v:{0x48535031u,uint32_t(N),uint32_t(W),uint32_t(D),uint32_t(G),uint32_t(S),uint32_t(declared_depth),uint32_t(root),uint32_t(ra),0u})put(v);
 int maxrows=stoi(argv[5]),ord=stoi(argv[7]);double seconds=stod(argv[6]);check(maxrows>0&&seconds>0&&0<=ord&&ord<=3,"params");int done=0,blocks=0,checks=0;long long gain=0,donors=0;
 auto start=chrono::steady_clock::now();auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
 auto try_query=[&](int r,int a,int b){
  int base=r/(G*G),sx=r/G%G,sy=r%G,g=base/W,k=base%W-W,gx=partL(base),gy=partR(base);
  Query q{g/2/N,g/2%N,g%2,{{sx*S/gx,(sx+1)*S/gx},{sy*S/gy,(sy+1)*S/gy},{k*T,(k+1)*T}},0,0,{{a*Q,b*Q}}};
  checks++;used_rows.clear();failure_need.clear();move_order=ord;
 local_remaining=getenv("PRODUCT_QUERY_CAP")?stoll(getenv("PRODUCT_QUERY_CAP")):-1;
 local_deadline_active=true;int ms=getenv("PRODUCT_QUERY_MS")?stoi(getenv("PRODUCT_QUERY_MS")):10;local_deadline=LocalClock::now()+std::chrono::milliseconds(ms);
 try{bool ok=q.proof(0);local_remaining=-1;local_deadline_active=false;if(!ok)return false;}catch(LocalBudget&){local_remaining=-1;local_deadline_active=false;used_rows.clear();failure_need.clear();donor_mode=0;return false;}
  map<int,Row>dep;for(auto z:used_rows){check(row_contains(raw_virtual_rows(z.row),z.lo,z.hi),"new demand");row_add(dep[z.row],z.lo,z.hi);}
  int nd=0;for(auto &[i,v]:dep)nd+=v.size();put(r);put(1);put(nd);put(a);put(b);for(auto&[i,v]:dep)for(auto[l,h]:v){put(i);put(l);put(h);donors+=h-l;}
  blocks++;gain+=b-a;return true;
 };
 function<void(int,int,int)>visit=[&](int r,int a,int b){if(elapsed()>=seconds)return;if(try_query(r,a,b))return;if(b-a<=(getenv("NEUTRAL_MIN_RUN")?stoi(getenv("NEUTRAL_MIN_RUN")):4))return;int m=(a+b)/2;visit(r,a,m);visit(r,m,b);};
 int shard=getenv("HSP_SHARD")?stoi(getenv("HSP_SHARD")):0,shards=getenv("HSP_SHARDS")?stoi(getenv("HSP_SHARDS")):1;check(0<=shard&&shard<shards,"shards");
 for(int k=shard;k<int(tasks.size());k+=shards){if(done>=maxrows||elapsed()>=seconds)break;int r=tasks[k].second;for(auto [a,b]:row_difference(Wanted[r],P[r]))visit(r,a,b);done++;if(done%128==0)cout<<"rows "<<done<<" checks "<<checks<<" gain "<<gain<<" elapsed "<<elapsed()<<endl;}
 out.seekp(36);put(blocks);out.close();check(bool(out),"write");
 cout<<"FINAL rows "<<done<<" checks "<<checks<<" blocks "<<blocks<<" gain "<<gain<<" donors "<<donors<<" seconds "<<elapsed()<<endl;return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
