#define WIDTH_AS_LIBRARY
#include "conditional.cpp"
int main(int argc,char**argv)try{
 check(argc==5||argc==6,"graph rows S depth [shape support]");
 S=stoi(argv[3]);depth=stoi(argv[4]);load(argv[1],argv[2]);if(argc==6)load_support(argv[5]);tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 int id,a,b;
 while(cin>>id>>a>>b){
  check(0<=id&&id<int(table.size())&&0<=a&&a<b&&b<=D,"target");
  calls=skipped=0;int g=id/W,k=id%W-W;Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{{a*Q,b*Q}}};
  bool res=q.proof(0);cout<<id<<" "<<a<<" "<<b<<" "<<res<<" "<<calls<<" "<<skipped<<endl;
 }
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
