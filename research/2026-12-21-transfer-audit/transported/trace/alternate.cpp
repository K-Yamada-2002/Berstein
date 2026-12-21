#define WIDTH_AS_LIBRARY
#include "alternate.hpp"
int main(int argc,char** argv) try {
    check(argc==6,"alternate chart table S depth tactic");
    S=stoi(argv[3]);depth=stoi(argv[4]);tactic=stoi(argv[5]);
    load(argv[1],argv[2]);
    tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
    int id,a,b;
    while(cin>>id>>a>>b) {
        int g=id/W,k=id%W-W;
        calls=tested=offered=0;
        Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{{a*Q,b*Q}}};
        cout<<id<<':'<<a<<'-'<<b<<' '<<q.proof(0)<<' '<<calls<<' '<<tested<<' '<<offered<<endl;
    }
    return 0;
} catch(const std::exception& e){cerr<<e.what()<<endl;return 1;}
