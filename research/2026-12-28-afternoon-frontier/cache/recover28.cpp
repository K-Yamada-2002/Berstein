// Recheck only proposed deleted singleton atoms on exactly the same frozen
// donor table. Successful atoms may be unioned with the original accepted
// retained mask, and their proof dependencies must also be unioned.
#define main trim_main
#include "trim-cache.cpp"
#undef main
int main(int argc,char**argv)try{
 check(argc==6,"chart frozen-rows deletion-list S depth");
 S=stoi(argv[4]);depth=stoi(argv[5]);if(const char* order=getenv("RECOVER_ORDER"))move_order=stoi(order);check(1<=S&&S<=64&&8<=depth&&depth<=16,"params");
 load(argv[1],argv[2]);check(F==1&&G==1,"chart");load_shape_mask();tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 ifstream in(argv[3]);check(bool(in),"deletions");int r,n;long long tested=0,passed=0,rows=0;ofstream deps;
 if(auto p=getenv("RECOVER_DEPS"))deps.open(p,ios::binary);
 while(in>>r>>n){check(0<=r&&r<int(table.size())&&0<=n&&n<=D,"deletion row");int g=r/W,k=r%W-W,i=g/2/N,j=g/2%N;
  vector<int> good;used_rows.clear();int prev=-1;
  for(int x=0;x<n;x++){int z;check(bool(in>>z)&&prev<z&&z<D,"atom order");prev=z;check(any_of(table[r].begin(),table[r].end(),[&](auto p){return p.a<=z&&z<p.b;}),"absent atom");
    Query q{i,j,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{{z*Q,(z+1)*Q}}};
    size_t old=used_rows.size();bool ok=q.proof(0);if(ok)good.push_back(z);else used_rows.resize(old);tested++;passed+=ok;
  }
  if(!good.empty()){
   cout<<r<<" "<<good.size();for(int z:good)cout<<" "<<z;cout<<"\n";
   if(deps.is_open()){
    sort(used_rows.begin(),used_rows.end(),[](auto a,auto b){return tie(a.row,a.lo,a.hi)<tie(b.row,b.lo,b.hi);});vector<Capture> merged;
    for(auto c:used_rows)if(!merged.empty()&&merged.back().row==c.row&&c.lo<=merged.back().hi)merged.back().hi=max(merged.back().hi,c.hi);else merged.push_back(c);
    int m=merged.size();deps.write((char*)&r,4);deps.write((char*)&m,4);for(auto c:merged){deps.write((char*)&c.row,4);deps.write((char*)&c.lo,4);deps.write((char*)&c.hi,4);}
   }
  }
  rows++;if(rows%100==0)cerr<<"rows "<<rows<<" tested "<<tested<<" rescued "<<passed<<"\n";
 }
 check(in.eof(),"parse");cerr<<"FINAL rows "<<rows<<" tested "<<tested<<" rescued "<<passed<<"\n";return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
