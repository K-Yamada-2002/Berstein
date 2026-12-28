// Derived from ../2026-12-28-shift/history_audit.cpp.
// Audit the two encoded inverse tests against a joint forward automaton.
#define SHIFT_AS_LIBRARY
#include "main.cpp"

int main(int argc,char **argv) try {
    check(argc==7,"usage: forward chart rows bres lowres short long < plan");
    prepare(argv);
    using Bits=unsigned long long;
    const array<string,2> target={"1321131211231","121321131211231"};
    const array<int,2> base={0,16};
    array<Bits,3> read{};
    Bits start=0;
    for(int j=0;j<2;j++) {
        ifstream in(argv[5+j]);
        int from;
        string pre;
        check(bool(in>>from>>pre),"missing history");
        hist.init(j,from,pre,rules.at(5).core);
        check(from==6 && pre+"2"+rules.at(5).core==target[j],"pattern");
        start|=1ULL<<base[j];
        for(int k=0;k<int(target[j].size());k++)
            read.at(target[j][k]-'1') |= 1ULL<<(base[j]+k);
    }
    using State=pair<int,Bits>;
    auto advance=[&](State a,int d){
        int j=sides.at(a.first).next.at(d);
        check(j>=0&&j<34,"ordinary edge");
        return State{j,((a.second&read[d])<<1)|(j==6?start:0)};
    };
    set<State> seen;
    vector<State> queue;
    auto enter=[&](State u) {
        if(seen.insert(u).second)queue.push_back(u);
    };
    for(int i:{1,32})enter({i,0});
    for(size_t k=0;k<queue.size();++k){
        State a=queue[k];
        for(int d=0;d<3;d++)if(sides[a.first].next[d]>=0)enter(advance(a,d));
    }

    Int contexts=0,hands=0,tests=0;
    for(auto a:queue){
        int i=a.first;
        check(sides[i].second<0,"unexpected menu");
        for(int s:{i,sides[i].partial}){
            if(s<0)continue;
            ++contexts;
            for(int u=0;u<int(tree[s].size());u++){
                State end=a;
                for(char c:word[s][u])end=advance(end,c-'1');
                int t=tree[s][u].state;
                check(t==end.first||t==sides[end.first].partial,"menu");
                ++hands;
                for(int j=0;j<2;j++)for(int k=0;k<=int(target[j].size());k++){
                    int at=base[j]+k;
                    int m=hist.before({s,u,0},at);
                    check(m==-1||m==-2||(base[j]<=m&&m<=at),"past index");
                    bool forward=end.second&(1ULL<<at);
                    bool inverse=m==-1||(m>=0&&(a.second&(1ULL<<m)));
                    check(forward==inverse,"history disagreement");
                    ++tests;
                }
            }
        }
    }
    cout<<"{\"states\":"<<queue.size()<<",\"contexts\":"<<contexts
        <<",\"hands\":"<<hands<<",\"tests\":"<<tests<<"}\n";
    return 0;
} catch(const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
