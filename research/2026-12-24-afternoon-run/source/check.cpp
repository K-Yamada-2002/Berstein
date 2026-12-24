#define WIDTH_AS_LIBRARY
#include "reroute_verify.cpp"
#include <chrono>
int main(int argc,char**argv)try{
 S=stoi(argv[3]);depth=stoi(argv[4]); load(argv[1],argv[2]);load_shape_mask();
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 int row,a;while(cin>>row>>a){int g=row/W,k=row%W-W;Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{{a*Q,(a+1)*Q}}};
 auto t=chrono::steady_clock::now();bool ok=q.proof(0);cout<<row<<" "<<a<<" "<<ok<<" "<<chrono::duration<double>(chrono::steady_clock::now()-t).count()<<endl;}
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
