#define WIDTH_AS_LIBRARY
#include "verify-atlas.cpp"
int main(int argc,char**argv)try{
 check(argc==5,"chart rows atlas depth");
 S=1;depth=stoi(argv[4]);load(argv[1],argv[2]);load_atlas(argv[3]);tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 int id,a,b;
 while(cin>>id>>a>>b){
  check(0<=id&&id<int(table.size())&&0<=a&&a<b&&b<=D,"target");
  calls=skipped=0;int g=id/W,k=id%W-W;int i=g/2/N,j=g/2%N;Query q{i,j,g%2,{{0,parts(i)},{0,parts(j)},{k*T,(k+1)*T}},0,0,{{a*Q,b*Q}}};
  bool res=q.proof(0);cout<<id<<" "<<a<<" "<<b<<" "<<res<<" "<<calls<<" "<<skipped<<endl;
 }
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
