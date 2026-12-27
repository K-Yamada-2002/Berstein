// Bounded discovery. Only the returned words are used in the proof.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <map>
#include <unordered_map>
#include <cstdint>
#include <numeric>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using State = array<int,6>; // matrix of the reflection in tail coordinates, two suffixes
using Words = pair<string,string>;
struct StateHash {size_t operator()(const State&s) const {uint64_t h=14695981039346656037ULL; for (int x:s) {h^=uint32_t(x);h*=1099511628211ULL;} return h;}};
struct Edge { int to; char x, y; };

struct Rules {
    vector<string> keys = {""};
    vector<array<int,4>> next;
    Rules(const vector<string>& bans) {
        for (auto& w:bans) {
            for (size_t i=1;i<w.size();++i) keys.push_back(w.substr(0,i));
        }
        sort(keys.begin(),keys.end());
        keys.erase(unique(keys.begin(),keys.end()),keys.end());
        auto ends=[](string s, string t) {
            return t.size()<=s.size() && s.substr(s.size()-t.size())==t;
        };
        for (int i=0;i<int(keys.size());++i) {
            array<int,4> row{i,0,0,0};
            for (int d=1;d<=3;++d) {
                auto z=keys[i]+char('0'+d);
                for (int j=0;j<int(keys.size());++j) {
                    if (ends(z,keys[j]) && keys[j].size()>keys[row[d]].size()) row[d]=j;
                }
                for (auto& b:bans) if (ends(z,b)) row[d]=-1;
            }
            next.push_back(row);
        }
    }

    State step(State s,int i,int j) const {
        auto [a,b,c,d,l,r]=s;
        if (i) {
            int u=b,v=d;
            b=a+i*b; d=c+i*d;
            a=u; c=v;
        }
        if (j) {
            int u=a,v=b;
            a=c-j*a; b=d-j*b;
            c=u; d=v;
        }
        if (a<0 || (a==0 && b<0)) {a=-a;b=-b;c=-c;d=-d;}
        return {a,b,c,d,next[l][i],next[r][j]};
    }
};

bool candidate(State s) {
    auto [a,b,c,d,l,r]=s;
    if (l<0 || r<0 || max({abs(a),abs(b),abs(c),abs(d)})>100000) return false;
    // The bilinear equation must change sign in the ternary tail square.
    bool pos=false,neg=false;
    const pair<int,int> ends[]={{5,19},{19,24}};
    for (auto [x,u]:ends) for (auto [y,v]:ends) {
        int z=(c*x+d*u)*y-(a*x+b*u)*v;
        pos |= z>=0;
        neg |= z<=0;
    }
    return pos && neg;
}

long long visits=0;
bool propose(int p,int n,const Rules& rules,char kind,Words initial,int cap) {
    State root{-n,p-3*n,0,n,0,0};
    // X has exceptional stems ending in 1 or 2. Start the suffix
    // automaton at the last digit of each such stem.
    for (char c:initial.first) {
        if (kind=='X' || kind=='Y') root[4]=0;
        root=rules.step(root,c-'0',0);
    }
    for (char c:initial.second) {
        if (kind=='X' || kind=='Y') root[5]=0;
        root=rules.step(root,0,c-'0');
    }
    if (kind=='Y' || kind=='X') {
        auto ctx=[&](const string&w) {int j=0; for(int k=0;k<int(rules.keys.size());++k) if (rules.keys[k].size()>rules.keys[j].size() && w.size()>=rules.keys[k].size() && w.substr(w.size()-rules.keys[k].size())==rules.keys[k]) j=k; return j;};
        root[4]=ctx(initial.first); root[5]=ctx(initial.second);
    }
    if (!candidate(root)) return false;
    vector<State> states{root};
    unordered_map<State,int,StateHash> id{{root,0}};
    id.reserve(min(cap,24000));
    vector<Edge> parent{{-1,0,0}};
    vector<vector<Edge>> out(1),in(1);
    for (int k=0;k<int(states.size()) && int(states.size())<cap;++k) {
        auto s=states[k];
        ++visits;
        bool left=abs(s[2]+2*s[3])<2*n;
        for (int digit=1;digit<=3;++digit) {
            int i=left?digit:0,j=left?0:digit;
            State t=rules.step(s,i,j);
            if (!candidate(t)) continue;
            auto [it,fresh]=id.emplace(t,int(states.size()));
            int l=it->second;
            char x=i?char('0'+i):0,y=j?char('0'+j):0;
            if (fresh) {
                states.push_back(t);
                out.emplace_back(); in.emplace_back();
                parent.push_back({k,x,y});
            }
            out[k].push_back({l,x,y});
            in[l].push_back({k,x,y});
        }
    }

    // A branching vertex inside a strongly connected component gives two loops.
    int m=states.size();
    vector<int> order, label(m,-1);
    vector<bool> seen(m,false);
    vector<pair<int,int>> todo{{0,0}};
    seen[0]=true;
    while (!todo.empty()) {
        auto& [i,j]=todo.back();
        if (j==int(out[i].size())) {order.push_back(i);todo.pop_back();continue;}
        int v=out[i][j++].to;
        if (!seen[v]) {seen[v]=true;todo.emplace_back(v,0);}
    }
    reverse(order.begin(),order.end());
    for (int a:order) if (label[a]<0) {
        vector<int> q{a}; label[a]=a;
        for (size_t i=0;i<q.size();++i) for (auto e:in[q[i]]) if (label[e.to]<0) {
            label[e.to]=a;
            q.push_back(e.to);
        }
    }
    auto append=[](Words& w, Edge e) {
        if (e.x) w.first+=e.x;
        if (e.y) w.second+=e.y;
    };
    int tried=0;
    long double best=1e200L;
    string line;
    auto size=[](string w) {
        long double c=0,d=1;
        for (char k:w) {
            long double u=d;
            d=c+(k-'0')*d;
            c=u;
        }
        return c+d;
    };
    for (int a=0;a<m;++a) {
        vector<Edge> choices;
        for (auto e:out[a]) if (label[e.to]==label[a]) choices.push_back(e);
        if (choices.size()<2) continue;
        vector<Edge> back(m,{-1,0,0});
        back[a]={a,0,0};
        vector<int> q{a};
        for (size_t i=0;i<q.size();++i) {
            if (all_of(choices.begin(),choices.end(),[&](Edge e){return back[e.to].to>=0;})) break;
            int u=q[i];
            for (auto e:in[u]) if (label[e.to]==label[a] && back[e.to].to<0) {
                back[e.to]={u,e.x,e.y};
                q.push_back(e.to);
            }
        }
        vector<Words> cycles;
        for (auto e:choices) {
            Words w;
            append(w,e);
            for (int v=e.to;v!=a;v=back[v].to) append(w,back[v]);
            if (!w.first.empty() && !w.second.empty()) cycles.push_back(w);
        }
        if (cycles.size()<2) continue;
        Words stem;
        for (int v=a;v!=0;v=parent[v].to) append(stem,parent[v]);
        reverse(stem.first.begin(),stem.first.end());
        reverse(stem.second.begin(),stem.second.end());
        for (auto& [l,r]:cycles) for (auto& [x,y]:cycles) {
            if (l==x) continue;
            auto test=[&](string u,string v,string a,string b,string c,string d) {
                if (a[0]==c[0] || max({u.size(),v.size(),a.size(),b.size(),c.size(),d.size()})>200) return;
                long double cost=size(a)*size(c);
                if (cost>=best) return;
                best=cost;
                line=u+" "+v+" "+a+" "+b+" "+c+" "+d;
            };
            auto u=initial.first+stem.first,v=initial.second+stem.second;
            test(u,v,l,r,x,y);
            test(v,u,r,l,y,x);
        }
        if (best<1e15L || ++tried>=384) break;
    }
    // For the uniform dimension bound, keep only pairs below 2^50.
    if (line.empty() || best>=1125899906842624.L) return false;
    cout<<p<<'/'<<n<<' '<<kind<<' '<<line<<'\n';
    return true;
}

int main(int argc,char** argv) {
    const int cap=120000;
    const Rules small({"131","2132","2312","2313","3132"}),one({"131"});
    if (argc>1 && (string(argv[1])=="--extra" || string(argv[1])=="--extraY")) {
        const bool yy=string(argv[1])=="--extraY";
        int p,n,total=0;
        pair<int,int> done{0,0};
        string a,b;
        while (cin>>p>>n>>a>>b) {
            if (make_pair(p,n)==done) continue;
            for (int limit:{1200,14000,cap}) {
                if (propose(p,n,yy?small:one,yy?'Y':'X',{a,b},limit)) {
                    ++total;
                    done={p,n};
                    break;
                }
            }
        }
        cerr<<total<<" extra, "<<visits<<" states visited\n";
        return 0;
    }
    auto trial=[&](int p,int n) {
        for (int limit:{1200,14000,cap}) {
            for (string a:{"11","12","133","21","22","23"})
                for (string b:{"11","12","133","21","22","23"})
                    if (a<=b && propose(p,n,small,'F',{a,b},limit)) return true;
            if (200*p>=847*n)
                for (string a:{"1","2"}) for (string b:{"1","2"})
                    if (a<=b && propose(p,n,one,'S',{a,b},limit)) return true;
        }
        return false;
    };
    int passed=0;
    if (argc>1 && string(argv[1])=="--goals") {
        int p,n,total=0; while(cin>>p>>n) { ++total; if(trial(p,n)) ++passed; else cerr<<"pending "<<p<<'/'<<n<<'\n'; }
        cerr<<passed<<" found of "<<total<<", "<<visits<<" states visited\n"; return 0;
    }
    for (int n=1;n<=100;++n) for (int p=4*n;p<=5*n;++p) {
        if (10*p<41*n || 25*p>113*n || gcd(n,p)>1) continue;
        if (trial(p,n)) ++passed;
        else cerr<<"pending "<<p<<'/'<<n<<'\n';
    }
    cerr<<passed<<" found, "<<visits<<" states visited\n";
}
