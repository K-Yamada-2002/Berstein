#define WIDTH_AS_LIBRARY
#include "project-source/partial_reroute_verify.cpp"
#include <tuple>
struct Answer{bool ok;vector<Capture> deps;long long size,calls,skipped;};
Answer one(int id,int a,int b,int order){
 move_order=order;used_rows.clear();failure_need.clear();calls=0;skipped_shape_boxes=0;
 int g=id/W,k=id%W-W;Query q{g/2/N,g/2%N,g%2,{{0,parts(g/2/N)},{0,parts(g/2%N)},{k*T,(k+1)*T}},0,0,{{a*Q,b*Q}}};
 bool ok=q.proof(0);
 sort(used_rows.begin(),used_rows.end(),[](Capture a,Capture b){return a.row!=b.row?a.row<b.row:a.lo!=b.lo?a.lo<b.lo:a.hi<b.hi;});
 vector<Capture> out;
 if(ok)for(auto z:used_rows){if(!out.empty()&&out.back().row==z.row&&z.lo<=out.back().hi)out.back().hi=max(out.back().hi,z.hi);else out.push_back(z);}
 long long size=0;for(auto z:out)size+=z.hi-z.lo;
 return {ok,move(out),size,calls,skipped_shape_boxes};
}
int main(int argc,char**argv)try{
 check(argc==5,"chart rows S depth");S=stoi(argv[3]);depth=stoi(argv[4]);load(argv[1],argv[2]);load_shape_mask();tree.resize(N);for(int i=0;i<N;i++)make_tree(i);capture=true;
 if(const char* p=getenv("ORDER_ALLOWED_ROWS")){
  ifstream f(p);check(bool(f),"allowed rows open");int r;
  while(f>>r){check(0<=r&&r<int(table.size())&&allowed_rows.insert(r).second,"allowed row");}
  check(f.eof(),"allowed row format");enforce_projection=true;
 }
 int id,a,b;while(cin>>id>>a>>b){
  check(0<=id&&id<int(table.size())&&0<=a&&a<b&&b<=D,"target");
  array<Answer,4> z;
  for(int o=0;o<4;o++)z[o]=one(id,a,b,o);
  int best=-1;for(int o=0;o<4;o++)if(z[o].ok&&(best<0||z[o].size<z[best].size))best=o;
  cout<<id<<" "<<a<<" "<<b<<" "<<best;
  for(auto& r:z)cout<<" "<<r.ok<<" "<<r.size<<" "<<r.deps.size()<<" "<<r.calls<<" "<<r.skipped;
  cout<<endl;
  // Actual immutable donor arrays for baseline and chosen alternative,
  // independently consumed by the original verifier's projected-mask test.
  for(int o:{0,best})if(o>=0&&z[o].ok){
   cout<<"D "<<o<<" "<<id<<" "<<a<<" "<<b<<" "<<z[o].deps.size()<<endl;
   for(auto q:z[o].deps)cout<<q.row<<" "<<q.lo<<" "<<q.hi<<endl;
  }
 }
 if(enforce_projection)check(observed_rows==allowed_rows,"unused projected donor row");
 if(const char* p=getenv("ORDER_QUERY_OUT")){ofstream f(p);for(int r:observed_rows)f<<r<<endl;check(bool(f),"query output");}
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
