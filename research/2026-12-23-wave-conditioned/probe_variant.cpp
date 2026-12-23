#define WIDTH_AS_LIBRARY
#ifdef CONDITIONED
#include "verify_variant_capture.cpp"
#else
#include "verify.cpp"
#endif
int main(int argc,char** argv) {
    check(argc==5,"probe chart rows S depth < id a b");
    F=1;S=stoi(argv[3]);depth=stoi(argv[4]);
    load(argv[1],argv[2]);load_shape_mask();load_variant_map();tree.resize(N);
    for(int i=0;i<N;i++) make_tree(i);
    int id,a,b;
    while(cin>>id>>a>>b) {
        check(0<=id && id<int(table.size()) && ((a<0 && b<0)||(0<=a && a<b && b<=D)),"bad row");
        int g=id/W,k=id%W-W;
        calls=tested=offered=peak=skipped_shape_boxes=0;
#ifdef CONDITIONED
        conditioned_calls=conditioned_bands=conditioned_nontrivial=0;
#endif
        Pieces need; if(a<0){for(auto run:table[id])need.push_back({run.a*Q,run.b*Q});}else need={{a*Q,b*Q}};
        Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,need};
        bool ok=q.proof(0);
        cout<<id<<" "<<a<<" "<<b<<" "<<ok<<" "<<calls<<" "<<tested<<" "<<offered<<" "<<peak;
#ifdef CONDITIONED
        cout<<" "<<conditioned_calls<<" "<<conditioned_bands<<" "<<conditioned_nontrivial;
#endif
        cout<<" "<<skipped_shape_boxes<<endl;
    }
}
