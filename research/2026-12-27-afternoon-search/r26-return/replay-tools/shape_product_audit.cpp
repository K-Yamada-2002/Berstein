#define WIDTH_AS_LIBRARY
#include "shape_audit_verify.cpp"
int main(int argc,char**argv)try{
 check(argc==5||argc==6,"chart empty-row-mask checkpoint shard-index [shards]");ifstream f(argv[3],ios::binary);
 auto get=[&](){uint32_t v;f.read((char*)&v,4);check(bool(f),"short");return int(v);};
 check(get()==0x48535031,"magic");int nn=get(),ww=get(),dd=get();G=get();S=get();depth=get();int root=get(),roota=get(),n=get();
 check(G>0&&G<=16&&S>0&&S<=128&&S%G==0&&depth>0&&depth<=8,"grid");load(argv[1],argv[2]);check(F==1&&int64_t(table.size())*G*G<=INT32_MAX&&nn==N&&ww==W&&dd==D,"dimensions");load_shape_mask();
 if(const char*p=getenv("SHAPE_PARTITION")){subdivision.assign(table.size(),1);ifstream ff(p);int r;while(ff>>r){check(0<=r&&r<int(table.size()),"partition row");subdivision[r]=G;}check(ff.eof(),"partition parse");}
 if(const char*p=getenv("SHAPE_AXIS_MODE"))axis_mode=stoi(p);check(0<=axis_mode&&axis_mode<=2,"axis mode");
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 int shard=stoi(argv[4]),shards=argc==6?stoi(argv[5]):1;check(0<=shard&&shard<shards,"shard");
 int checked=0,passed=0;long long atoms=0,accepted=0;
 for(int k=0;k<n;k++){
   int r=get(),nt=get(),nd=get();check(0<=r&&r<int(table.size())*G*G&&nt>0&&nt<=D&&nd>=0,"block");
   if(k%shards!=shard){f.seekg(8LL*nt+12LL*nd,ios::cur);check(bool(f),"seek");continue;}
   int base=r/(G*G),sx=r/G%G,sy=r%G,g=base/W,b=base%W-W,gx=partL(base),gy=partR(base);check(sx<gx&&sy<gy,"virtual target key");
   Query q{g/2/N,g/2%N,g%2,{{sx*S/gx,(sx+1)*S/gx},{sy*S/gy,(sy+1)*S/gy},{b*T,(b+1)*T}},0,0,{}};
   int weight=0;for(int t=0;t<nt;t++){int a=get(),h=get();check(0<=a&&a<h&&h<=D,"target");q.need.push_back({a*Q,h*Q});weight+=h-a;}
   for(int t=0;t<nd;t++){int id=get(),a=get(),h=get();check(0<=id&&id<int(table.size())*G*G&&0<=a&&a<h&&h<=D,"donor");
     check(id/G%G<partL(id/(G*G))&&id%G<partR(id/(G*G)),"virtual donor key");auto&v=fixed_rows[id];check(v.empty()||v.back().b<a,"canonical donor");v.push_back({a,h});}
   bool ok=q.proof(0);checked++;passed+=ok;atoms+=weight;if(ok)accepted+=weight;
   cout<<k<<' '<<r<<' '<<ok<<' '<<nt<<' '<<nd<<' '<<weight<<'\n';fixed_rows.clear();
 }
 check(f.peek()==EOF,"trailing");cerr<<"checked "<<checked<<" passed "<<passed<<" atoms "<<atoms<<" accepted "<<accepted<<" root "<<root<<":"<<roota<<endl;return checked==passed?0:3;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
