// Regression test only. Expose bounds for every prefix up to three digits.
#define main check_table
#include "verify.cpp"
#undef main

int main(int argc, char**argv) {
    S=8; T=8; depth=3;
    load(argv[1],argv[2]);
    shapes();
    pitch=log(double(Q)/cuts[0])/W;
    tree.resize(N);
    for(int i=0;i<N;i++) {
        make_tree(i);
        for(const Axis& a:tree[i]) {
            int id=&a-tree[i].data();
            for(int j:{0,3,8}){
                int k=(117*i+719*id+23*j)%(1+D);
                const Map& p=a.points[j];
                cout<<i<<" "<<id<<" "<<a.prev<<" "<<a.state<<" "<<k<<" "
                    <<parameter(sides[i],j)<<" "<<p.at(k,false)<<" "<<p.at(k,true)<<"\n";
            }
        }
    }
}
