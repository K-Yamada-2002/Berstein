"""Specialize the pinned integer verifier to dependencies of a marked root."""
from pathlib import Path
import sys

source=Path(sys.argv[1]).read_text()
assert source.count("int main(int argc,char **argv)") == 1
source=source[:source.index("int main(int argc,char **argv)")]
source=source.replace("n <= 100","n <= 180")
needle="struct Box {"
source=source.replace(needle, """void adopt(const Chart& c, int g, int k, int l, int r);
struct Box {""")
needle="""        require(ge(front,{0,0,b}), "missed final target");
        return span_mask(a,b);"""
assert source.count(needle)==1
source=source.replace(needle,'''        require(ge(front,{0,0,b}), "missed final target");
        vector<Hop> tight=path;
        front={0,0,a};
        for (size_t i=0; i<tight.size(); ++i) {
            Hop& h=tight[i];
            Pair p=c.data.pairs.at(h.pair_id);
            Point until{0,0,b};
            if (i+1<tight.size()) {
                auto next=tight[i+1];
                auto q=c.data.pairs.at(next.pair_id);
                until={q.left,q.right,next.begin};
            }
            int l=h.begin, r=h.end-1;
            while (l<r) {
                int m=(l+r+1)/2;
                if (ge(front,{p.left,p.right,m})) l=m; else r=m-1;
            }
            h.begin=l;
            l=h.begin+1; r=h.end;
            while(l<r) {
                int m=(l+r)/2;
                if (ge({p.left,p.right,m},until)) r=m; else l=m+1;
            }
            h.end=l;
            check_hop(h,p);
            require(ge(front,{p.left,p.right,h.begin}),"new gap");
            front={p.left,p.right,h.end};
            require(ge(front,until),"bad trim");
            const auto& x=left.transitions[p.left];
            const auto& y=right.transitions[p.right];
            for (int q=h.first_bin;q<=h.last_bin;++q)
                adopt(c,x.state*c.n+y.state,q,h.begin,h.end);
        }
        return span_mask(a,b);''')
print(source)
print(r'''
#include <map>
vector<Mask> seen;
map<int, map<int,Mask>> pending;
long long rows=0,queued=0;
void adopt(const Chart& c, int g, int k, int l, int r) {
    if(k>=0) { g=(g%c.n)*c.n+g/c.n; k=-1-k; }
    const auto bits=span_mask(l,r);
    auto& mark=seen.at(g*c.width+c.width+k);
    auto todo=bits&~mark;
    if(!todo)return;
    mark|=todo;
    queued+=__builtin_popcountll(todo);
    pending[g][k]|=todo;
}

int main(int argc,char**argv){
    require(argc==9||argc==10,"graph cuts seed root-geom root-bin atom limit out [extra-total-length]");
    Chart c(argv[1],argv[2],argv[3]);
    if(argc==10){
        int len=stoi(argv[9]);
        require(c.data.extensions>=121,"need all words through length four");
        auto depth=[](int i){return i==0?0:i<4?1:i<13?2:i<40?3:4;};
        bool old[121][121]{};
        for(auto p:c.data.pairs)if(!p.spine&&p.left<121&&p.right<121)old[p.left][p.right]=true;
        size_t n=c.data.pairs.size();
        for(int i=1;i<121;i++) for(int j=1;j<121;j++)
            if(!old[i][j]&&depth(i)+depth(j)<=len)c.data.pairs.push_back({i,j,false});
        cerr<<"extra "<<c.data.pairs.size()-n<<endl;
    }
    seen.resize(c.bits.size());
    int g=stoi(argv[4]),k=stoi(argv[5]),a=stoi(argv[6]);
    const long long limit=stoll(argv[7]);
    require(0<=g&&g<c.n*c.n&&-c.width<=k&&k<0&&0<=a&&a<atoms,"bad root");
    require(c.row(g,k)>>a&1,"root absent");
    adopt(c,g,k,a,a+1);
    long long split=0, retries=0, batches=0, nextreport=100000;
    while(!pending.empty()){
        auto goal=pending.begin();
        auto g=goal->first;
        auto todo=move(goal->second);
        pending.erase(goal);
        ++batches;
        auto offers=menu(c,g);
        for(const auto entry:todo){
            int k=entry.first;
            Mask want=entry.second;
            rows+=__builtin_popcountll(want);
            Mask rest=want&~cover(Box(c,g,k,0,c.parts),offers,want);
            split+=__builtin_popcountll(rest);
            for (int i=0; i<c.parts && rest; i++) {
                Box piece(c,g,k,i,i+1);
                Mask part=cover(piece,offers,rest);
                for(Mask m=rest&~part;m;m&=m-1){
                    ++retries;
                    part|=retry(piece,offers,__builtin_ctzll(m));
                }
                if(rest&~part){
                    cout<<"uncovered "<<g<<' '<<k<<' '<<i<<' '<<(rest&~part)
                        <<" rows "<<rows<<" queued "<<queued<<endl;
                    return 2;
                }
            }
        }
        if(rows>=nextreport){
            cout<<"running "<<rows<<' '<<queued<<' '<<split<<' '<<retries<<' '<<batches<<endl;
            nextreport=rows+100000;
        }
        if(limit && rows>=limit && !pending.empty()){
            cout<<"capped "<<rows<<' '<<queued<<' '<<split<<' '<<retries<<' '<<batches<<endl;
            return 3;
        }
    }
    require(rows==queued,"lost rows");
    ofstream out(argv[8],ios::binary);
    for(auto bits:seen){for(int i=0;i<8;i++)out.put(char((bits>>(8*i))&255u));}
    out.close(); require(bool(out),"could not save closed mask");
    cout<<"closed "<<rows<<' '<<queued<<' '<<split<<' '<<retries<<' '<<batches<<endl;
}
''')
