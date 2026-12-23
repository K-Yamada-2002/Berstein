// Sparse reverse-dependency fixed point. Each deletion rechecks only
// rows with a current subscription to the deleted obligation.
#define WIDTH_AS_LIBRARY
#include "mutable.hpp"
#include <chrono>
#include <deque>
#include <unordered_map>

struct Cell {int id,x,y,r,a;};
U encode(Cell a){return cellid(a.id,a.x,a.y,a.r)*D+a.a;}
Cell decode(U p){
    int a=p%D;p/=D;int r=p%R;p/=R;int y=p%G;p/=G;int x=p%G;p/=G;
    return {int(p),x,y,r,a};
}
void loc(ostream& f,U p){auto [i,x,y,r,a]=decode(p);f<<i<<':'<<x<<':'<<y<<':'<<r<<':'<<a;}
struct Node {U key;int first=-1, generation=0;bool pending=false,failed=false;};
struct Edge {int parent,next,gen;};
int main(int argc,char** argv) try {
    check(argc==12||argc==13,"watched chart rows S depth G R min_digits max_keys max_edges seconds out [deletions]");
    S=stoi(argv[3]);depth=stoi(argv[4]);G=stoi(argv[5]);R=stoi(argv[6]);min_digits=stoi(argv[7]);
    check(1<=S&&S<=128&&1<=depth&&depth<=8&&1<=G&&G<=S&&S%G==0&&0<=min_digits&&min_digits<=depth,"controls");
    load(argv[1],argv[2]);
    check(1<=R&&T%R==0,"ratio slots");
    int maxkeys=stoi(argv[8]),maxedges=stoi(argv[9]),sec=stoi(argv[10]);
    check(maxkeys>0&&maxedges>0&&sec>0,"limits");
    tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
    auto present=[&](Cell a){
        const auto& r=available(a.id,a.x,a.y,a.r);
        return any_of(r.begin(),r.end(),[&](Band z){return z.a<=a.a&&a.a<z.b;});
    };
    auto valid=[&](int id,int x,int y,int r,int a){
        return 0<=id&&id<int(table.size())&&0<=x&&x<G&&0<=y&&y<G&&0<=r&&r<R&&0<=a&&a<D;
    };
    vector<U> dead;
    if(argc==13) {
        ifstream f(argv[12]);check(bool(f),"deletion file");
        int i,x,y,r,a;char c1,c2,c3,c4;
        while(f>>i>>c1>>x>>c2>>y>>c3>>r>>c4>>a){
            check(c1==':'&&c2==':'&&c3==':'&&c4==':'&&valid(i,x,y,r,a),"deletion syntax");
            check(erase_atom(i,x,y,r,a),"bad prior deletion");
            dead.push_back(encode({i,x,y,r,a}));
        }
        check(f.eof(),"deletion end");
    }
    unordered_map<U,int> ids;
    vector<Node> nodes;
    vector<Edge> edges;
    deque<int> todo;
    auto queue=[&](int i,bool urgent){
        auto& n=nodes[i];
        if(n.pending||n.failed)return;
        n.pending=true;
        if(urgent)todo.push_front(i);else todo.push_back(i);
    };
    auto discover=[&](U p){
        auto [it,isnew]=ids.emplace(p,nodes.size());
        if(isnew){
            nodes.push_back({p});
            queue(it->second,false);
        }
        return it->second;
    };
    vector<int> roots;
    int i,x,y,r,a,b;
    while(cin>>i>>x>>y>>r>>a>>b) {
        check(a<b&&valid(i,x,y,r,a)&&valid(i,x,y,r,b-1),"bad seed");
        for(int k=a;k<b;k++){
            Cell c{i,x,y,r,k};
            if(present(c))roots.push_back(discover(encode(c)));
        }
    }
    check(!roots.empty(),"no live roots");
    auto live_roots=[&]{return count_if(roots.begin(),roots.end(),[&](int i){return !nodes[i].failed;});};
    capture=true;
    Int visited=0,revisited=0,erased=0;
    const auto start=chrono::steady_clock::now();
    auto elapsed=[&]{return chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-start).count();};
    while(!todo.empty() && int(nodes.size())<maxkeys && int(edges.size())<maxedges){
        if(visited%256==0&&elapsed()>=sec)break;
        if(visited && visited%250000==0)
            cout<<"checked "<<visited<<" rechecked "<<revisited<<" keys "<<nodes.size()<<" watchers "<<edges.size()
                <<" pending "<<todo.size()<<" removed "<<erased<<" live roots "<<live_roots()<<endl;
        int u=todo.front();todo.pop_front();nodes[u].pending=false;
        if(nodes[u].failed)continue;
        int generation=++nodes[u].generation;
        if(generation>1)revisited++;
        visited++;
        auto c=decode(nodes[u].key);
        auto [id,x,y,r,a]=c;
        int g=id/W,k=id%W-W;
        Query q{g/2/N,g/2%N,g%2,{{x*S/G,(x+1)*S/G},{y*S/G,(y+1)*S/G},{k*T+r*T/R,k*T+(r+1)*T/R}},0,0,{{a*Q,(a+1)*Q}}};
        used_rows.clear();
        if(!q.proof(0)){
            check(erase_atom(id,x,y,r,a),"failed atom already removed");
            nodes[u].failed=true;erased++;dead.push_back(nodes[u].key);
            for(int j=nodes[u].first;j>=0;j=edges[j].next){
                auto e=edges[j];
                if(nodes[e.parent].generation==e.gen)queue(e.parent,true);
            }
            nodes[u].first=-1;
            if(!live_roots())break;
            continue;
        }
        vector<U> deps;
        for(auto z:used_rows)for(int a=z.lo;a<z.hi;a++)deps.push_back(encode({z.row,z.xs,z.ys,z.rr,a}));
        sort(deps.begin(),deps.end());
        deps.erase(unique(deps.begin(),deps.end()),deps.end());
        for(U v:deps){
            int j=discover(v);
            check(!nodes[j].failed,"captured deleted donor");
            edges.push_back({u,nodes[j].first,generation});
            nodes[j].first=edges.size()-1;
        }
    }
    cout<<"checked "<<visited<<" rechecked "<<revisited<<" keys "<<nodes.size()<<" watchers "<<edges.size()
        <<" pending "<<todo.size()<<" removed "<<erased<<" live roots "<<live_roots()
        <<" elapsed "<<elapsed()<<" boxes "<<calls<<" nodes "<<tested<<" donors "<<offered<<endl;
    if(todo.empty()&&live_roots()){
        vector<U> kept;
        for(auto n:nodes) if(!n.failed&&n.generation>0)kept.push_back(n.key);
        sort(kept.begin(),kept.end());
        ofstream f(argv[11]);check(bool(f),"cannot write certificate");
        for(U p:kept){loc(f,p);f<<'\n';}
        cout<<"observed closure "<<kept.size()<<" atoms; frozen replay required\n";
        return 0;
    }
    ofstream f(string(argv[11])+".deleted");check(bool(f),"cannot write deletions");
    for(U p:dead){loc(f,p);f<<'\n';}
    cout<<"no observed closure\n";
    return 2;
} catch(const std::exception& e){cerr<<e.what()<<endl;return 1;}
