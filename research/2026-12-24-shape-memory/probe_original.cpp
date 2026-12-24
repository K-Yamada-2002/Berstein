#define WIDTH_AS_LIBRARY
#include "verify.cpp"
int main(int argc,char**argv)try{
 check(argc==5,"graph rows S depth");
 S=stoi(argv[3]);depth=stoi(argv[4]);load(argv[1],argv[2]);
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 int id,a,b;
 while(cin>>id>>a>>b){
  check(0<=id&&id<int(table.size())&&0<=a&&a<b&&b<=D,"target");
  int g=id/W,k=id%W-W;Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{{a*Q,b*Q}}};
  cout<<id<<" "<<a<<" "<<b<<" "<<q.proof(0)<<"\n";
 }
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
