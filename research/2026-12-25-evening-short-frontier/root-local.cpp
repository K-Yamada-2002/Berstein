#define WIDTH_AS_LIBRARY
#include "../../guard22/research/2026-12-20-width/verify.cpp"
int main(int argc,char**argv) try {
    check(argc==8,"chart rows S depth id lo hi");
    S=stoi(argv[3]);depth=stoi(argv[4]);load(argv[1],argv[2]);
    tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
    int id=stoi(argv[5]),a=stoi(argv[6]),b=stoi(argv[7]);check(0<=id&&id<int(table.size()),"id");
    int g=id/W,k=id%W-W;Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{{a*Q,b*Q}}};
    bool ok=q.proof(0);
    cout<<"{\"checked\":"<<(ok?"true":"false")<<",\"calls\":"<<calls<<",\"tested\":"<<tested<<",\"offered\":"<<offered<<"}"<<endl;
    return ok?0:2;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
