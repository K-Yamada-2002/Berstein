#define WIDTH_AS_LIBRARY
#include "ordered/partial_reroute_verify.cpp"
#include "ordered/run-mask.hpp"
#include <map>
using namespace std;
int main(int argc,char **argv)try{
 check(argc==4,"chart rows deletions");S=16;depth=8;load(argv[1],argv[2]);load_shape_mask();
 ifstream f(argv[3]);int id,z;while(f>>id>>z)row_subtract(table[id],z,z+1);check(f.eof(),"deletions");
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 int row,a,b;
 while(cin>>row>>a>>b){
   check(0<=row&&row<int(table.size())&&0<=a&&a<b&&b<=D,"query interval");
   for(int size:{208,32,8}){
     map<int,Row> dep;Row covered;long long captures=0,queries=0,ok=0;
     for(int l=a;l<b;l+=size){int h=min(l+size,b);int g=row/W,k=row%W-W;
       Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{{l*Q,h*Q}}};
       used_rows.clear();failure_need.clear();capture=true;queries++;
       if(!q.proof(0))continue;
       ok+=h-l;row_add(covered,l,h);captures+=used_rows.size();
       for(auto x:used_rows)row_add(dep[x.row],x.lo,x.hi);
     }
     long long atoms=0;for(auto &[r,v]:dep)for(auto [l,h]:v)atoms+=h-l;
     cout<<"{\"row\":"<<row<<",\"lo\":"<<a<<",\"hi\":"<<b<<",\"batch\":"<<size<<",\"queries\":"<<queries<<",\"accepted_atoms\":"<<ok<<",\"donor_atoms\":"<<atoms<<",\"donor_rows\":"<<dep.size()<<",\"captures\":"<<captures<<",\"accepted_runs\":[";
     bool first=true;for(auto [l,h]:covered){if(!first)cout<<",";first=false;cout<<"["<<l<<","<<h<<"]";}cout<<"]}"<<endl;
   }
 }
}catch(const exception&e){cerr<<e.what()<<endl;return 1;}
