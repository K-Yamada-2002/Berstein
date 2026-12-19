// Optimistic elimination for ungrouped integer masks. Do not use this
// direction of rounding to certify a positive interval.
#define WIDTH_AS_LIBRARY
#include "verify.cpp"

struct Exclusion {
    int i,j,g,xidx,yidx;
    Int ratio;
    Pieces need;
    Int project(Int a,Int b,bool high) const {
        Wide value=Wide(Q)*a+Wide(ratio)*b;
        return high?ceil_q(value,Q+ratio):floor_q(value,Q+ratio);
    }
    void visit(int u,int v) {
        if (need.empty()) return;
        const Axis& x=tree[i][u];
        const Axis& y=tree[j][v];
        const Segment& a=x.segments[xidx];
        Segment b=y.segments[yidx];
        if (g) b=b.reflect();
        Int l=project(a.left.lo*D,b.left.lo*D,false);
        Int h=project(a.right.hi*D,b.right.hi*D,true);
        if (none_of(need.begin(),need.end(),[&](Range p){return p.hi>l && p.lo<h;}))
            return;
        tested++;
        if (u || v) {
            Range w=a.width(),t=b.width();
            // Include both incident bins even at equality.
            int first=max(-W,locate(ratio,w.hi,t.lo,true));
            int last=min(W-1,locate(ratio,w.lo,t.hi,false));
            int parity=g^((x.length+y.length)&1);
            for (int k=first;k<=last;k++) {
                int pair=k<0?x.state*N+y.state:y.state*N+x.state;
                const Row& row=table[(2*pair+parity+1)*W+(k<0?k:-1-k)];
                for (auto [m,n]:row) {
                    if ((x.length&1)^(k>=0 && parity)) {
                        int s=m; m=D-n; n=D-s;
                    }
                    Int lo=project(Query::knot(a,m,false),Query::knot(b,m,false),false);
                    Int hi=project(Query::knot(a,n,true),Query::knot(b,n,true),true);
                    erase_part(need,lo,hi);
                    offered++;
                    if (need.empty()) return;
                }
            }
        }
        if (x.length+y.length>=depth) return;
        // Append the whole left word, then the whole right word.
        if (!v) for (int z=x.first;z<x.end;z++) visit(z,v);
        for (int z=y.first;z<y.end;z++) visit(u,z);
    }
    Row filter(const Row& row) {
        for (auto [a,b]:row) need.push_back({a*Q,b*Q});
        visit(0,0);
        if (need.empty()) return row;
        Row keep;
        for (auto [a,b]:row) {
            for (int z=a;z<b;z++) {
                bool lost=any_of(need.begin(),need.end(),[&](Range p){
                    return max(p.lo,z*Q)<min(p.hi,(z+1)*Q);
                });
                if (lost) continue;
                if (!keep.empty() && keep.back().b==z) keep.back().b++;
                else keep.push_back({z,z+1});
            }
        }
        return keep;
    }
};

int main(int argc,char** argv) try {
    check(argc==4,"usage: eliminate chart all-atoms depth");
    S=1; depth=stoi(argv[3]);
    check(1<=depth && depth<=8,"bad depth");
    load(argv[1],argv[2]);
    check(T>=3,"insufficient test points");
    for (const auto& r:table)
        check(r.size()==1 && r[0].a==0 && r[0].b==D,"mask not full");
    tree.resize(N);
    for (int i=0;i<N;i++) {
        check(sides[i].partial<0,"ungrouped chart required");
        make_tree(i);
    }
    cout<<"[";
    for (int r=0;r<128;r++) {
        Int live=0;
        int offset=(r&4)?T-1:1;
        for (int u=0;u<2*N*N;u++) for (int k=-W;k<0;k++) {
            auto& row=table[(u+1)*W+k];
            if (row.empty()) continue;
            Exclusion q{u/2/N,u/2%N,u%2,r&1,(r>>1)&1,cut(k*T+offset),{}};
            row=q.filter(row);
            for (auto [a,b]:row) live+=b-a;
        }
        if (r) cout<<", ";
        cout<<live<<flush;
        if (!live) {cout<<"]"<<endl;return 0;}
    }
    throw runtime_error("not eliminated");
} catch (const exception& e) {
    cerr<<e.what()<<"\n";return 1;
}
