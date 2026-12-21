#define WIDTH_AS_LIBRARY
#include "kernel.hpp"
int main(int argc,char** argv) try {
    check(argc==3,"unit chart table");
    load(argv[1],argv[2]);
    int cases=0;
    for(int r=1;r<=T;r++)if(T%r==0){
        R=r;
        for(int k=-W*R;k<W*R;k++){
            int flip=-1-k;
            int expected=(k<0 ? k:flip);
            check(canonical_slot(k)==canonical_slot(flip),"reciprocal slot mismatch");
            for(int j=0;j<W;j++) if(-W*R+j*R<=expected&&expected<-W*R+(j+1)*R) {
                check(canonical_slot(k)/R==j,"parent bin mismatch");
                check(canonical_slot(k)%R==expected-(-W*R+j*R),"within-bin slot mismatch");
            }
            cases++;
        }
    }
    // All legal one-digit shape transports in the source chart must be
    // covered. Compare the Möbius transport with direct endpoint inversion.
    S=16;
    int arcs=0, restrictions=0;
    for(int i=0;i<N;i++){
        const auto& s=sides[i];
        for(int d=1;d<=3;d++)if(s.next[d-1]>=0){
            Axis a{};a.f={0,1,1,d};
            int j=s.next[d-1];
            const auto w=transport(a,s,{0,S});
            check(w.lo==floor_q(Wide(Q)*Q,d*Q+s.shape.hi) &&
                  w.hi==ceil_q(Wide(Q)*Q,d*Q+s.shape.lo),"Möbius mismatch");
            check(sides[j].shape.lo<=w.lo&&w.hi<=sides[j].shape.hi,"shape not closed");
            arcs++;
        }
        for(int j:{s.partial,s.second})if(j>=0){
            Axis a{};a.f={1,0,0,1};
            const auto w=transport(a,s,{0,S});
            check(w.lo==s.shape.lo&&w.hi==s.shape.hi&&sides[j].shape.lo<=w.lo&&w.hi<=sides[j].shape.hi,
                  "restriction shape mismatch");
            restrictions++;
        }
    }
    cout<<"ratio slots "<<cases<<" ordinary arcs "<<arcs<<" two-choice restrictions "<<restrictions<<endl;
    return 0;
} catch(const std::exception& e){cerr<<e.what()<<endl;return 1;}
