// Diagnostic: test specified parent atoms against a candidate child table.
// No closure of the rest of the candidate table is asserted.
#define WIDTH_AS_LIBRARY
#include "research/2026-12-20-width/verify.cpp"
int main(int argc, char **argv) try {
    check(argc==5,"root_probe chart rows shape_parts max_digits < row-ids");
    F=1; S=stoi(argv[3]); depth=stoi(argv[4]);
    check(1<=S && S<=128 && 1<=depth && depth<=8,"bad refinement");
    load(argv[1],argv[2]);
    tree.resize(N);
    for(int i=0;i<N;i++) make_tree(i);
    int id;
    std::cout<<"row,left,right,accepted,boxes,nodes,donors,max_depth\n";
    while(std::cin>>id) {
        check(0<=id && id<int(table.size()),"bad row");
        int g=id/W,k=id%W-W;
        for(auto [a,b]: table[id]) for(auto q=a;q<b;q++) {
            calls=tested=offered=peak=0;
            Query check{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{{q*Q,(q+1)*Q}}};
            auto ok=check.proof(0);
            std::cout<<id<<","<<q<<","<<q+1<<","<<ok<<","<<calls<<","<<tested<<","<<offered<<","<<peak<<"\n";
        }
        std::cout<<std::flush;
    }
    return 0;
} catch(const std::exception &e){std::cerr<<e.what()<<"\n";return 1;}
