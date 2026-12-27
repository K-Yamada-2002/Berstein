#define WIDTH_AS_LIBRARY
#include "rewire-product.cpp"
#include "run-mask.hpp"
#include <chrono>
#include <map>
#include <deque>
#include <unordered_set>
struct Block{int r;Row target;vector<Capture>deps;};
unordered_map<int,Row>P,Wanted;
vector<Block> blocks;
int main(int argc,char**argv)try {
 check(argc==10,"chart rows seed out drop-mode shape-parts depth order seconds");
 G=1;S=stoi(argv[6]);depth=stoi(argv[7]);int ord=stoi(argv[8]),mode=stoi(argv[5]);
 check(mode>=0&&mode<=6&&ord>=0&&ord<=3,"mode");
 ifstream f(argv[3],ios::binary);auto get=[&](){uint32_t x;f.read((char*)&x,4);check(bool(f),"truncated");return int(x);};
 check(get()==0x48535031,"magic");int nn=get(),ww=get(),dd=get(),gg=get(),ss=get(),dp=get(),root=get(),ra=get(),n=get();
 load(argv[1],argv[2]);check(N==nn&&W==ww&&D==dd&&gg==G&&F==1,"binding");
 load_shape_mask();tree.resize(N);for(int i=0;i<N;i++)make_tree(i);capture=true;
 for(int z=0;z<n;z++){
  int r=get(),nt=get(),nd=get();Block b{r,{},{}};
  for(int k=0;k<nt;k++){int a=get(),h=get();check(!row_overlaps(P[r],a,h),"ownership");row_add(P[r],a,h);row_add(Wanted[r],a,h);b.target.push_back({a,h});}
  for(int k=0;k<nd;k++){int j=get(),a=get(),h=get();row_add(Wanted[j],a,h);b.deps.push_back({j,a,h});}
  blocks.push_back(move(b));
 }
 check(f.peek()==EOF,"trailing");row_add(Wanted[root],ra,ra+1);
 virtual_table=mode==0?P:Wanted;fixed_virtual=true;
 if(mode==3||mode==4||mode==6){
   virtual_table.clear();fixed_virtual=false;tiered=true;virtual_proved=&P;virtual_wanted=&Wanted;demanded_view=&table;
   for(int r=0;r<(int)table.size();r++){
      int g=r/W,i=g/2/N,j=g/2%N,sign=g%2;
      if((mode==3||mode==4)&&i==64&&j==63&&sign==1)virtual_table[r]=mode==3?P[r]:Row{};
   }
 }
 if(mode==5||mode==6){
   if(mode==5){virtual_table=Wanted;fixed_virtual=true;}
   auto r=852659;Row row=raw_virtual_rows(r);row_subtract(row,42,43);virtual_table[r]=row;
 }
 if(mode==1)for(auto&[r,row]:virtual_table){
  int g=r/W,i=g/2/N,j=g/2%N,sign=g%2;
  if(i==64&&j==63&&sign==1)row=P[r];
 }
 if(mode==2)for(auto&[r,row]:virtual_table){
  int g=r/W,i=g/2/N,j=g/2%N,sign=g%2;
  if(i==64&&j==63&&sign==1)row.clear();
 }
 int successes=0,failures=0,queries=0;long long biggest=0;
 auto start=chrono::steady_clock::now();double secs=stod(argv[9]);auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
 auto try_block=[&](Block&b){
  map<int,Row> dep;
  for(auto [a,h]:b.target){
   if(elapsed()>=secs)return false;
   int g=b.r/W,k=b.r%W-W;Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{{a*Q,h*Q}}};
   used_rows.clear();failure_need.clear();move_order=ord;queries++;local_remaining=100000;
   try{if(!q.proof(0)){local_remaining=-1;return false;}}catch(LocalBudget&){local_remaining=-1;used_rows.clear();return false;}
   local_remaining=-1;for(auto z:used_rows){check(row_contains(raw_virtual_rows(z.row),z.lo,z.hi),"unavailable donor");row_add(dep[z.row],z.lo,z.hi);}
  }
  vector<Capture> out;for(auto&[r,v]:dep)for(auto[a,h]:v)out.push_back({r,a,h});
  b.deps=move(out);return true;
 };
 for(auto&b:blocks){
    if(mode>=3){
      bool hit=false;for(auto z:b.deps){int g=z.row/W;if(mode<5){if(g/2/N==64&&g/2%N==63&&g%2==1&&!row_contains(P[z.row],z.lo,z.hi))hit=true;}else if(z.row==852659&&z.lo<=42&&42<z.hi)hit=true;}
      if(!hit)continue;
    }
    if(try_block(b))successes++;else failures++;
 }
 // Reach only targets whose established donor dependencies intersect the
 // current wanted root. Keep whole accepted target bands as in focus GC.
 unordered_map<int,Row> need;unordered_map<int,vector<int>> own;deque<int>todo;unordered_set<int>queued;vector<bool>take(blocks.size());
 auto add=[&](int r,int a,int b){if(row_add(need[r],a,b)&&queued.insert(r).second)todo.push_back(r);};
 for(size_t k=0;k<blocks.size();k++)own[blocks[k].r].push_back(k);
 add(root,ra,ra+1);
 while(!todo.empty()){int r=todo.front();todo.pop_front();queued.erase(r);for(auto k:own[r]){if(take[k])continue;auto&b=blocks[k];bool hit=false;for(auto[a,h]:b.target)hit|=row_overlaps(need[r],a,h);if(!hit)continue;take[k]=true;for(auto[a,h]:b.target)add(r,a,h);for(auto z:b.deps)add(z.row,z.lo,z.hi);}}
 ofstream o(argv[4],ios::binary);auto put=[&](uint32_t x){o.write((char*)&x,4);};
 int live=count(take.begin(),take.end(),true);for(uint32_t x:{0x48535031u,uint32_t(N),uint32_t(W),uint32_t(D),uint32_t(G),uint32_t(S),uint32_t(depth),uint32_t(root),uint32_t(ra),uint32_t(live)})put(x);
 unordered_map<int,Row> covered;
 for(size_t k=0;k<blocks.size();k++)if(take[k]){auto&b=blocks[k];put(b.r);put(b.target.size());put(b.deps.size());for(auto[a,h]:b.target){put(a);put(h);row_add(covered[b.r],a,h);}for(auto z:b.deps){put(z.row);put(z.lo);put(z.hi);}}
 long long deficit=0,atoms=0;for(auto&[r,v]:need){for(auto[a,h]:row_difference(v,covered[r]))deficit+=h-a;}for(auto&[r,v]:covered)for(auto[a,h]:v)atoms+=h-a;
 cout<<"mode "<<mode<<" successes "<<successes<<" failures "<<failures<<" queries "<<queries<<" retained "<<live<<" atoms "<<atoms<<" missing "<<deficit<<" seconds "<<elapsed()<<endl;
 return 0;
} catch(exception&e){cerr<<e.what()<<endl;return 1;}
