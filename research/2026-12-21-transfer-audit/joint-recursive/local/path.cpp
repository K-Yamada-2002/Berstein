#define WIDTH_AS_LIBRARY
#include "path.hpp"
#include <chrono>
#include <deque>
#include <unordered_map>
#include <set>

struct Cell {int id,x,y,r,a;};
U encode(Cell a){return cellid(a.id,a.x,a.y,a.r)*D+a.a;}
Cell decode(U p){
    int a=p%D;p/=D;int r=p%R;p/=R;int y=p%G;p/=G;int x=p%G;p/=G;
    return {int(p),x,y,r,a};
}
void loc(ostream& f,U p){
    auto [id,x,y,r,a]=decode(p);
    f<<id<<':'<<x<<':'<<y<<':'<<r<<':'<<a;
}
bool present(Cell a) {
    const auto& r=available(a.id,a.x,a.y,a.r);
    return any_of(r.begin(),r.end(),[&](Band z){return z.a<=a.a&&a.a<z.b;});
}
int main(int argc,char** argv) try {
    check(argc==13,"refine chart table S depth shape_parts ratio_parts min_digits cap epochs seconds out layers");
    S=stoi(argv[3]);depth=stoi(argv[4]);G=stoi(argv[5]);R=stoi(argv[6]);min_digits=stoi(argv[7]);
    check(1<=S&&S<=128&&1<=depth&&depth<=8&&1<=G&&G<=S&&S%G==0,"shape slots");
    load(argv[1],argv[2]);
    check(1<=R&&T%R==0,"ratio slots");
    const int cap=stoi(argv[8]),epochs=stoi(argv[9]),sec=stoi(argv[10]);
    tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
    auto query=[&](Cell a){
        int g=a.id/W,k=a.id%W-W;
        return Query{g/2/N,g/2%N,g%2,
            {{a.x*S/G,(a.x+1)*S/G},{a.y*S/G,(a.y+1)*S/G},
                {k*T+a.r*T/R,k*T+(a.r+1)*T/R}},0,0,{{a.a*Q,(a.a+1)*Q}}};
    };
    vector<U> roots,dead;
    int id,x,y,r,a,b;
    while(cin>>id>>x>>y>>r>>a>>b){
        check(0<=id&&id<int(table.size())&&0<=x&&x<G&&0<=y&&y<G&&0<=r&&r<R&&0<=a&&a<b&&b<=D,"bad seeds");
        for(int m=a;m<b;m++) {
            check(present({id,x,y,r,m}),"seed absent");
            roots.push_back(encode({id,x,y,r,m}));
        }
    }
    check(!roots.empty(),"no seeds");
    auto start=std::chrono::steady_clock::now();
    auto expired=[&]{return std::chrono::duration_cast<std::chrono::seconds>(
                 std::chrono::steady_clock::now()-start).count()>=sec;};
    if(const char* file=getenv("PREVIOUS_DEAD")){
        ifstream fin(file);string ln;
        while(getline(fin,ln)){replace(ln.begin(),ln.end(),':',' ');istringstream f(ln);
           Cell c;f>>c.id>>c.x>>c.y>>c.r>>c.a;erase_atom(c.id,c.x,c.y,c.r,c.a);}
    }
    capture=true;
    const int layers=stoi(argv[12]);
    check(1<=layers&&layers<=20,"layers");
    for(int e=1;e<=epochs&&!expired();e++) {
        unordered_map<U,U> pred; unordered_map<U,Capture> edge;
        deque<std::pair<U,int>> todo;
        auto enqueue=[&](U p,U from,int layer,Capture z={}){
            if(pred.emplace(p,from).second){todo.emplace_back(p,layer);edge.emplace(p,z);}
        };
        for(U p:roots)if(present(decode(p)))enqueue(p,UINT64_MAX,0);
        const auto root_count=todo.size();
        if(!root_count){cout<<"all selected roots removed\n";break;}
        int n=0,bad=0;
        while(!todo.empty()&&n<cap&&(n%64!=0||!expired())) {
            auto [p,L]=todo.front();todo.pop_front();
            if(L==layers)continue;
            auto c=decode(p);
            auto q=query(c);
            used_rows.clear();n++;
            if(!q.proof(0)){
                if(!bad) {
                    cerr<<"epoch "<<e<<" bad box ";
                    loc(cerr,p);cerr<<" path";
                    for(U z=pred[p];z!=UINT64_MAX;z=pred[z]){cerr<<' ';loc(cerr,z);}
                    cerr<<"\n";
                    vector<U> path;for(U z=p;pred[z]!=UINT64_MAX;z=pred[z])path.push_back(z);
                    reverse(path.begin(),path.end());
                    for(U z:path){auto e=edge.at(z);cerr<<"EDGE ";loc(cerr,pred[z]);cerr<<" ";loc(cerr,z);
                      for(Matrix m:{e.xf,e.yf})cerr<<" "<<m.a<<" "<<m.b<<" "<<m.c<<" "<<m.d;
                      cerr<<" "<<e.xn<<" "<<e.yn<<" "<<e.k<<" "<<e.lo<<" "<<e.hi<<" "<<e.hLo<<" "<<e.hHi<<"\n";}
                    return 3;
                }
                bad++;
                check(erase_atom(c.id,c.x,c.y,c.r,c.a),"lost visited atom");
                dead.push_back(p);
                continue;
            }
            for(auto z:used_rows)for(int a=z.lo;a<z.hi;a++)enqueue(encode({z.row,z.xs,z.ys,z.rr,a}),p,L+1,z);
        }
        cout<<e<<" roots "<<root_count<<" checked "<<n<<" reached "<<pred.size()<<" pending "<<todo.size()<<" bad "<<bad
            <<" boxes "<<calls<<" nodes "<<tested<<" donors "<<offered<<endl;
        if(!bad&&todo.empty()&&n>0){
            ofstream f(argv[11]);
            check(bool(f),"write");
            set<U> keys;
            for(auto [p,_]:pred)keys.insert(p);
            for(U p:keys){loc(f,p);f<<"\n";}
            cerr<<"finite layers accepted; this is not closure\n";
            return 0;
        }
        if(!bad&&!todo.empty())break;
    }
    ofstream f(string(argv[11])+".deleted");
    for(U z:dead){loc(f,z);f<<"\n";}
    cout<<"no complete finite-layer pass; removed "<<dead.size()<<" atoms in "<<modified.size()<<" subcells\n";
    return 2;
} catch(const std::exception& e){cerr<<e.what()<<endl;return 1;}
