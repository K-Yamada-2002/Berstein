// Optimistic elimination for integer masks. Do not use this
// direction of rounding to certify a positive interval.
#define WIDTH_AS_LIBRARY
#include "verify_large.cpp"

struct Exclusion {
    int i,j,g,xidx,yidx;
    Int ratio;
    Pieces need;
    Int project(Int a,Int b,bool high) const {
        Wide value=Wide(Q)*a+Wide(ratio)*b;
        return high?ceil_q(value,Q+ratio):floor_q(value,Q+ratio);
    }
    void visit(int u,int v,bool landing=false) {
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
        if (landing) return;
        for (int r:{x.partial,x.second}) if (r>=0) {
            visit(r,v,true);
            for (int s:{y.partial,y.second}) if (s>=0) visit(r,s,true);
        }
        for (int s:{y.partial,y.second}) if (s>=0) visit(u,s,true);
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
    bool middle=argc==5 && string(argv[4])=="middle";
    check(argc==4 || middle,"usage: eliminate chart all-atoms depth [middle]");
    S=middle?2:1;
    depth=stoi(argv[3]);
    check(1<=depth && depth<=8,"bad depth");
    load(argv[1],argv[2]);
    check(T>=3 && (!middle || T%8==0),"insufficient test points");
    int split = atoi(getenv("PAIR_SPLIT")?getenv("PAIR_SPLIT"):"0");
    check(0<split && split<N,"mixed graph split required");
    for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int k=0;k<2*W;k++) {
        const auto& r=table[(i*N+j)*2*W+k];
        bool cross=(i<split)!=(j<split);
        check(cross?(r.size()==1 && r[0].a==0 && r[0].b==D):r.empty(),"invalid mixed initial mask");
    }
    for(int i=0;i<N;i++){
        for(int j:sides[i].next)check(j<0||(i<split)==(j<split),"cross-language edge");
        for(int j:{sides[i].partial,sides[i].second})check(j<0||(i<split)==(j<split),"cross-language partial");
    }
    tree.resize(N);
    for (int i=0;i<N;i++) make_tree(i);
    const int xs[9]={0,2,0,2,1,0,2,1,1};
    const int ys[9]={0,0,2,2,1,1,1,0,2};
    const int offsets[9]={1,T-1,T/2,T/4,3*T/4,T/8,7*T/8,3*T/8,5*T/8};
    cout<<"[";
    for (int r=0;r<128;r++) {
        Int live=0;
        int x=middle?xs[r%9]:r&1, y=middle?ys[r%9]:(r>>1)&1;
        int offset=middle?offsets[(4*(r%9)+r/9)%9]:((r&4)?T-1:1);
        for (int u=0;u<2*N*N;u++) for (int k=-W;k<0;k++) {
            auto& row=table[(u+1)*W+k];
            if (row.empty()) continue;
            Exclusion q{u/2/N,u/2%N,u%2,x,y,cut(k*T+offset),{}};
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
