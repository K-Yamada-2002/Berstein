// Read all histories in parallel, including when one history is a suffix
// of another. Compare each inverse check with a forward reading of the hand.
#define SHIFT_AS_LIBRARY
#include "main.cpp"

int main(int argc,char **argv) try {
    check(argc==11,"expected six histories");
    prepare(argv);
    using Bits=__uint128_t;
    const array<set<int>,6> origins={set<int>{6},{5,6},{4},{18,19,20},{2,3},{1}};
    const array<string,6> prefix={"13","1213","1213","213","213","213"};
    array<Bits,34> start{};
    array<Bits,3> read{};
    int total=0;
    for(int j=0;j<6;j++) {
        ifstream file(argv[5+j]);
        string from,w;
        check(bool(file>>from>>w)&&w==prefix[j],"history file");
        hist.init(j,from,w,rules.at(5).core);
        check(hist.paths[j].starts==origins[j],"origin set");
        string target=w+"21131211231";
        check(total+target.size()<128&&hist.paths[j].base==total,"state length");
        for(int i:origins[j])start[i]|=Bits{1}<<total;
        for(char c:target)read.at(c-'1')|=Bits{1}<<total++;
        ++total; // No edge leaves the last bit in the chain.
    }
    check(total==int(hist.which.size()),"missing condition");
    using State=pair<int,Bits>;
    auto advance=[&](State a,int d) {
        int i=sides.at(a.first).next.at(d);
        check(i>=0&&i<34,"ordinary edge");
        return State{i,((a.second&read[d])<<1)|start[i]};
    };
    set<State> seen;
    vector<State> queue;
    auto enter=[&](State a) {
        if(seen.insert(a).second)queue.push_back(a);
    };
    for(int i:{1,32})enter({i,start[i]});
    for(size_t k=0;k<queue.size();k++){
        auto s=queue[k];
        for(int d=0;d<3;d++)if(sides[s.first].next[d]>=0)enter(advance(s,d));
    }
    Int contexts=0,hands=0,tests=0;
    for(auto a:queue){
        int i=a.first;
        check(sides[i].second<0,"unexpected menu");
        for(int src:{i,sides[i].partial}){
            if(src<0)continue;
            ++contexts;
            for(int u=0;u<int(tree[src].size());u++){
                State end=a;
                for(char c:word[src][u])end=advance(end,c-'1');
                int t=tree[src][u].state;
                check(t==end.first||t==sides[end.first].partial,"menu");
                ++hands;
                for(int n=0;n<total;n++) {
                    int m=hist.before({src,u,0},n);
                    check(m>=-2&&m<=n,"residual index");
                    bool forward=end.second&(Bits{1}<<n);
                    bool inverse=m==-1||(m>=0&&(a.second&(Bits{1}<<m)));
                    check(forward==inverse,"inverse mismatch");
                    ++tests;
                }
                check(hist.before({src,u,0},-1)==-1,"unconditional deletion");
            }
        }
    }
    cout<<"{\"states\":"<<queue.size()<<",\"contexts\":"<<contexts
        <<",\"hands\":"<<hands<<",\"conditions\":"<<total<<",\"tests\":"<<tests<<"}\n";
} catch(const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
