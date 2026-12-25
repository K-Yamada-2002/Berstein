#define WIDTH_AS_LIBRARY
#include "verify-atlas.cpp"
int main(int argc,char**argv)try{
 check(argc==5,"chart EMPTY atlas depth");S=1;depth=stoi(argv[4]);load(argv[1],argv[2]);load_atlas(argv[3]);tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 char mark;int mode,id,a,b,n;
 while(cin>>mark>>mode>>id>>a>>b>>n){
  check(mark=='D'&&0<=id&&id<int(table.size())&&0<=a&&a<b&&b<=D&&n>=0,"target or mode");
  vector<int> seen;int prev=-1;long long atoms=0;
  for(int k=0;k<n;k++){
   int r,l,h;cin>>r>>l>>h;check(bool(cin)&&0<=r&&r<int(table.size())&&r>=prev&&0<=l&&l<h&&h<=D,"capture");
   check(table[r].empty()||table[r].back().b<l,"capture canonical disjoint");
   if(prev!=r){seen.push_back(r);prev=r;}table[r].push_back({l,h});atoms+=h-l;
  }
  int g=id/W,k=id%W-W;int i=g/2/N,j=g/2%N;calls=skipped=0;
  Query q{i,j,g%2,{{0,parts(i)},{0,parts(j)},{k*T,(k+1)*T}},0,0,{{a*Q,b*Q}}};
  bool ok=q.proof(0);cout<<mode<<" "<<id<<" "<<a<<" "<<b<<" "<<ok<<" "<<atoms<<" "<<n<<" "<<calls<<endl;
  for(int r:seen)table[r].clear();
 }
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
