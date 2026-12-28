// Forward audit of the inverse history tests, including optional menus.
// Reuse the same tabulated hands. Reconstruct all history matches by
// advancing a prefix automaton from the physical entry.
#define SHIFT_AS_LIBRARY
#include "check.cpp"

int main(int argc,char **argv) try {
    check(argc==6,"usage: history_audit chart rows bres lowres histories < plan");
    prepare(argv);
    int start;
    string prefix;
    ifstream in(argv[5]);
    check(bool(in>>start>>prefix),"read history");
    hist.init(start,prefix,rules.at(5).core);
    string pattern=prefix+"2"+rules.at(5).core;
    int n=int(pattern.size());
    check(n<30,"pattern size");

    // Bit j means that the j-letter prefix of pattern is a suffix of
    // the ordinary path and that this suffix starts in state start.
    array<int,3> begins{};
    for(int k=0;k<n;k++)begins[pattern[k]-'1']|=1<<k;
    auto advance=[&](int i,int bits,int d){
        int j=sides.at(i).next.at(d);
        check(j>=0&&j<34,"ordinary edge");
        int next=((bits&begins[d])<<1)|(j==start);
        return make_pair(j,next);
    };
    set<pair<int,int>> seen;
    vector<pair<int,int>> states;
    auto enter=[&](pair<int,int> u) {
        if(seen.insert(u).second)states.push_back(u);
    };
    for(int i:{1,32})enter({i,i==start});
    for(size_t k=0;k<states.size();++k){
        auto [i,bits]=states[k];
        for(int d=0;d<3;d++)if(sides[i].next[d]>=0)enter(advance(i,bits,d));
    }

    Int contexts=0,hands=0,tests=0;
    for(auto [i,bits]:states){
        check(sides[i].second<0,"unexpected menu");
        for(int s:{i,sides[i].partial}){
            if(s<0)continue;
            ++contexts;
            vector<pair<int,int>> reached;
            for(int u=0;u<int(tree[s].size());u++){
                auto &v=tree[s][u];
                auto end=make_pair(i,bits);
                if(v.length){
                    auto [j,old]=reached.at(v.prev);
                    end=advance(j,old,word[s][u].back()-'1');
                }
                reached.push_back(end);
                check(v.state==end.first||v.state==sides[end.first].partial,"menu");
                ++hands;
                for(int k=0;k<=n;k++){
                    int m=hist.before({s,u,0},k);
                    check(m>=-2&&m<=k,"past index");
                    bool forward=end.second&(1<<k);
                    bool inverse=m==-1||(m>=0&&(bits&(1<<m)));
                    check(forward==inverse,"history disagreement");
                    ++tests;
                }
            }
        }
    }
    cout<<"{\"states\":"<<states.size()<<",\"contexts\":"<<contexts
        <<",\"hands\":"<<hands<<",\"tests\":"<<tests<<"}\n";
    return 0;
} catch(const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
