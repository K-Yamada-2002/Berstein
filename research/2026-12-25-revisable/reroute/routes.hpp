// Same costs as ../branch/branch.cpp, with an additional scan of the
// interior of each hand.  All height, width and ratio tests are integer.
#define WIDTH_AS_LIBRARY
#define WIDTH_ESCAPE
#include "../../2026-12-20-width/verify.cpp"
#include <map>

using Atom = unsigned char;
vector<array<Atom,208>> R;
vector<int> complete;
struct Progress { int follow, charge; };
struct Path {
    int src,u,tail;
    const Axis &x() const {return tree[src][u];}
    int length() const {return x().length;}
    Progress start() const;
    Range width() const;
};
vector<int> mask;
int digit(int i) { return mask.at(i); }
vector<vector<string>> word;
vector<vector<int>> tails;
vector<vector<Range>> widths;
vector<vector<Progress>> P;
vector<vector<vector<Path>>> into;
Progress Path::start() const {return P[src][u];}
Range Path::width() const {return widths[src][u];}

// Unmonitored rows never have a positive charge. On monitored rows,
// R=0 means absent. With the early layers all positive ranks are exact.
// Otherwise R=5 means an unknown rank in [1,5], R>5 is exact.
void prep(const char *g,const char *b,const char *r,const char *early=nullptr) {
    S=16; depth=8; load(g,b);
    check(N==42 && D==208 && W==419 && T==64 && F==1,"need hazel");
    mask.resize(N);
    for(auto &v:mask) check(bool(cin>>v) && v>=0 && (v&14)==v,"mask");
    tree.resize(N); word.resize(N); P.resize(N); tails.resize(N);
    widths.resize(N); into.resize(N,vector<vector<Path>>(9));
    for(int i=0;i<N;i++) {
        make_tree(i);
        for(int u=0;u<int(tree[i].size());u++) {
            const auto &x=tree[i][u];
            string w;
            if(x.length) {
                const auto &h=tree[i][x.prev].f;
                int d=(x.f.d-h.c)/h.d;
                check(1<=d && d<=3 && h.d*d+h.c==x.f.d,"matrix digit");
                w=word[i][x.prev]+char('0'+d);
            }
            check(int(w.size())==x.length,"word length");
            int l=0,t=i,a=0;
            for(int j=0;j<x.length;j++) {
                int d=w[j]-'0';
                if(digit(t)&(1<<d)) {
                    if(j==l) ++l;
                    ++a;
                } else a=0;
                t=sides[t].next[d-1];
                check(t>=0,"bad path");
            }
            check(x.state==t || x.state==sides[t].partial,"landing");
            bool follow=false;
            if(l==x.length) {
                for(int d=1;d<=3;d++) if((digit(t)&(1<<d)) && sides[x.state].next[d-1]>=0) {
                    check(digit(x.state)&(1<<d),"partial");
                    follow=true;
                }
            }
            int p=max(0,min(x.length-1,a));
            P[i].push_back({l,follow?max(1,l):0});
            tails[i].push_back(p);
            into[x.state][x.length].push_back({i,u,p});
            word[i].push_back(w);
            widths[i].push_back(span(x.segments[0],x.segments[S],sides[i].shape.hi-sides[i].shape.lo));
        }
    }
    R.resize(table.size());
    for(int i=0;i<int(table.size());++i)
        for(auto [a,b]:table[i]) fill(R[i].begin()+a,R[i].begin()+b,early?1:5);
    for(auto file:{early,r}) {
        if(!file) continue;
        ifstream f(file);
        check(bool(f),"missing residuals");
        string line;
        while(getline(f,line)) {
            int p,id,l,h; istringstream a(line);
            check(bool(a>>p>>id) && 0<=id && id<int(table.size()),"residual");
            check(file==early ? 1<=p && p<5 : 5<=p && p<19,"phase");
            while(!(a>>ws).eof()) {
                check(bool(a>>l>>h) && 0<=l && l<h && h<=D,"residual band");
                for(int z=l;z<h;z++) {
                    check(R[id][z]==p,"missing level");
                    R[id][z]=p+1;
                }
            }
        }
        check(f.eof(),"reading residuals");
    }
    complete.resize(table.size());
    for(int id=0;id<int(table.size());id++)
        complete[id]=*max_element(R[id].begin(),R[id].end());
}
