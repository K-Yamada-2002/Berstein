// A bounded strategy forcing a departure from an active subgraph.
#define WIDTH_AS_LIBRARY
#define WIDTH_ESCAPE
#include "../../2026-12-20-width/verify.cpp"
#include <ctime>


// Both physical arms are monitored. Every continued active run
// loses at least its own number of appended digits in rank.

int pass_number;
int isrc,jsrc;
struct Progress { int follow, charge; };
vector<vector<Progress>> P;

vector<int> index_of;
vector<int> complete;
vector<vector<Row>> earned(1);
int digit(int i) {
    static constexpr int M[42]={0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 10, 0, 10, 8, 0, 2, 12, 2, 4, 2, 2, 4, 2, 2, 4, 2, 0, 8, 4, 0, 0, 8, 0, 0, 8, 12, 8};
    return M[i];
}

void inittrack() {
    P.resize(N);
    for(int i=0;i<N;i++) {
        P[i].resize(tree[i].size());
        if(!digit(i)) continue;
        for(size_t u=0;u<tree[i].size();u++) {
            auto& x=tree[i][u];
            // Decode word from matrix by using parent labels.
            int v=u,k=x.length;
            string w(k,0);
            for(int a=k-1;a>=0;--a) {
                int p=tree[i][v].prev;
                const auto &f=tree[i][v].f, &g=tree[i][p].f;
                int d=(f.d-g.c)/g.d;
                check(1<=d&&d<=3&&g.d*d+g.c==f.d,"matrix digit");
                w[a]=char('0'+d);
                v=p;
            }
            int j=i,l=0;
            for(;l<k&&(digit(j)&(1<<(w[l]-'0')));++l) {
                j=sides[j].next[w[l]-'1'];
                check(j>=0&&digit(j),"bad monitor");
            }
            bool follow=false;
            if(l==k){
                for(int d=1;d<=3;d++) if((digit(j)&(1<<d)) && sides[x.state].next[d-1]>=0){
                    follow=true;
                    check(digit(x.state)&(1<<d),"inconsistent partial");
                }
            }
            P[i][u]={l,follow?max(1,l):0};
        }
    }
}
const Row& escape_row(int id,int bin,const Axis& x,const Axis& y) {
    const auto &a=P[isrc][&x-tree[isrc].data()], &b=P[jsrc][&y-tree[jsrc].data()];
    static const Row no;
    if(max(a.follow,b.follow)>=pass_number) return no;
    int cost=max(a.charge,b.charge);
    if(!cost) return table[id];
    int level=pass_number-cost;
    int position=index_of[id];
    check(position>=0 || table[id].empty(),"untracked continuation");
    static const Row empty;
    if (level<=0 || position<0) return empty;
    if (complete[position]<=level) return table[id];
    return earned.at(level).at(position);
}

struct Escape {
    int budget,visited=0;
    Pieces excluded;
    void cover(Query q) {
        ++visited;
        q.low=cut(q.box.k.a);
        q.high=cut(q.box.k.b);
        q.visit(0,0);
        if(q.need.empty()) return;
        // A failed branch costs entire atoms. This only weakens the test.
        auto left=q.box,right=q.box;
        auto extent=[](int i,Param p) {
            return p.can_split()?shape(sides[i],p.b)-shape(sides[i],p.a):0;
        };
        Wide dx=Wide(Q)*extent(q.i,q.box.x);
        Wide dy=Wide(q.low)*extent(q.j,q.box.y);
        Wide dk=q.box.k.can_split()?Wide(Q)*4*(q.high-q.low):0;
        auto split=[](Param& a,Param& b){a.b=b.a=a.a+(a.b-a.a)/2;};
        if(visited>=budget || !(dx||dy||dk)) {
            for(auto [l,h]:q.need)
                excluded.push_back({l/Q*Q,(h+Q-1)/Q*Q});
            return;
        }
        if(dk>=max(dx,dy)) split(left.k,right.k);
        else if(dx>=dy) split(left.x,right.x);
        else split(left.y,right.y);
        q.box=left;
        cover(q);
        for(auto [l,h]:excluded) erase_part(q.need,l,h);
        if(!q.need.empty()) {
            q.box=right;
            cover(std::move(q));
        }
    }
};

struct Task {
    int id;
    Row left;
};

int main(int argc,char** argv) try {
    check(argc==6 || argc==7,"branch chart table limit first_depth residual [early]");
    S=16; depth=8;
    load(argv[1],argv[2]);
    check(N==42 && D==208 && W==419 && T==64 && F==1,"need hazel");
    tree.resize(N);
    for(int i=0;i<N;i++) make_tree(i);
    inittrack(); vector<Task> todo;
    {
        index_of.assign(table.size(),-1);
        for(int id=0;id<int(table.size());id++) {
            int g=id/W/2;
            if((digit(g%N)||digit(g/N)) && !table[id].empty()) {
                index_of[id]=int(todo.size());
                todo.push_back({id,table[id]});
            }
        }
    }
    int limit=stoi(argv[3]);
    check(limit>0 && limit<100,"invalid limit");
    ofstream residual(argv[5]), early;
    if(argc==7) early.open(argv[6]);
    int first_depth=stoi(argv[4]);
    check(first_depth>=1 && first_depth<=4,"need 1..4 initial digits");
    complete.assign(todo.size(),100);
    int pass=0;
    Int initial=0;
    for(auto& t:todo) for(auto [l,h]:t.left) initial+=h-l;
    const int start_rows=int(todo.size());
    auto start=clock();
    cout<<"{\"active\":{";
    bool comma=false;
    for(int i=0;i<N;i++) if(digit(i)) {
        if(comma) cout<<",";
        cout<<'\"'<<i<<"\":"<<digit(i);
        comma=true;
    }
    cout<<"},\"weighted\":"<<1<<",\"rows\":"<<start_rows<<",\"atoms\":"<<initial<<",\"layers\":["<<endl;
    while(!todo.empty() && pass<limit) {
        Int outstanding=0,boxes=0;
        ++pass;
        pass_number=pass;
        depth=min(8,first_depth+pass-1);
        int walked=0;
        vector<Task> next;
        // Read only earlier layers, even when rows share a target.
        for(auto& task:todo) {
            if(++walked%100000==0)
                cerr<<"pass "<<pass<<" rows "<<walked<<" CPU "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;

            int id=task.id,g=id/W, i=g/2/N,j=g/2%N,k=id%W-W;
            isrc=i; jsrc=j;
            Query q{i,j,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{}};
            for(auto [a,b]:task.left) q.need.push_back({a*Q,b*Q});
            int cap[]={1,3,11,47,255,8191,64000,64000};
            Escape test{cap[min(7,pass-1)]};
            test.cover(std::move(q));
            boxes+=test.visited;
            if(test.excluded.empty()) {
                task.left.clear();
            } else {
                array<bool,208> bad{};
                for(auto [l,h]:test.excluded) {
                    check(l>=0 && h<=Q*D && l<h,"clipped outside row");
                    for(int a=int(l/Q);a<h/Q;a++) bad[a]=true;
                }
                Row remaining;
                for(auto [a,b]:task.left) {
                    for(int k=a;k<b;k++) if(bad[k]) {
                        if(remaining.empty()||remaining.back().b<k)
                            remaining.push_back({k,k+1});
                        else remaining.back().b=k+1;
                        ++outstanding;
                    }
                }
                task.left=std::move(remaining);
            }
        }
        earned.emplace_back(start_rows);
        for(auto& task:todo) {
            int position=index_of[task.id];
            if(task.left.empty()) {
                complete[position]=pass;
                continue;
            }
            Row& dest=earned.back()[position];
            int pos=0;
            for(auto [a,b]:table[task.id]) {
                while(pos<int(task.left.size())&&task.left[pos].a<b) {
                    auto [l,h]=task.left[pos++];
                    check(a<=l&&h<=b,"bad residual");
                    if(a<l) dest.push_back({a,l});
                    a=h;
                }
                if(a<b) dest.push_back({a,b});
            }
            check(pos==int(task.left.size()),"unaccounted residual");
            next.push_back(std::move(task));
        }
        todo.swap(next);
        if(pass>=5 || argc==7) {
            auto &out=pass>=5?residual:early;
            for(auto& task:todo) {
                out<<pass<<" "<<task.id;
                for(auto [a,b]:task.left) out<<" "<<a<<" "<<b;
                out<<"\n";
            }
            out.flush();
            check(bool(out),"cannot write residual");
        }
        // Costs are at most eight, so the oldest layer is no longer needed.
        if(pass>=9) vector<Row>().swap(earned[pass-8]);
        if(pass>1) cout<<",";
        cout<<"{\"layer\":"<<pass<<",\"digits\":"<<depth<<",\"boxes\":"<<boxes<<",\"missing\":"<<outstanding
            <<",\"incomplete\":"<<todo.size()<<"}"<<endl;
        cerr<<"layer "<<pass<<" CPU seconds "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
    }
    cout<<"]}"<<endl;
    return todo.empty()?0:2;
} catch (const exception& e) {
    cerr << e.what() << "\n";
    return 1;
}
