#define WIDTH_AS_LIBRARY
#include "../independent_conditioned.cpp"
int main(int argc,char**argv)try{
 check(argc==5,"chart rows S depth");S=stoi(argv[3]);depth=stoi(argv[4]);
 load(argv[1],argv[2]);tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 // Only each block's listed dependencies are admitted during its replay.
 auto original=move(table);table.resize(original.size());
 int n;cin>>n;check(bool(cin),"number of blocks");
 long long atoms=0,deps=0;int failures=0;
 for(int k=0;k<n;k++){
   int r,z;cin>>r>>z;check(bool(cin)&&0<=r&&r<int(table.size())&&z>0,"target");
   int g=r/W,b=r%W-W;Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{b*T,(b+1)*T}},0,0,{}};
   for(int i=0;i<z;i++){int a,h;cin>>a>>h;check(bool(cin)&&0<=a&&a<h&&h<=D,"target band");q.need.push_back({a*Q,h*Q});atoms+=h-a;}
   int nd;cin>>nd;check(bool(cin)&&nd>0,"dependency count");
   vector<int> touched;
   for(int i=0;i<nd;i++){
     int row,a,h;cin>>row>>a>>h;check(bool(cin)&&0<=row&&row<int(table.size())&&0<=a&&a<h&&h<=D,"dependency band");
     check(any_of(original[row].begin(),original[row].end(),[&](Band x){return x.a<=a&&h<=x.b;}),"dependency not in input");
     table[row].push_back({a,h});touched.push_back(row);deps+=h-a;
   }
   bool passed=q.proof(0);
   if(!passed){cerr<<"FAILED block "<<k<<" row "<<r<<endl;failures++;}
   for(int row:touched)table[row].clear();
 }
 cout<<"{\"blocks\":"<<n<<",\"target_atoms\":"<<atoms<<",\"dependency_atoms_sum\":"<<deps<<",\"failures\":"<<failures<<"}"<<endl;return failures?2:0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
