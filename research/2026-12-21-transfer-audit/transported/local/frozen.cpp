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
int main(int argc,char** argv) try {
    check(argc==11,"frozen chart table certificate S depth G R min_digits layers seconds");
    S=stoi(argv[4]);depth=stoi(argv[5]);G=stoi(argv[6]);R=stoi(argv[7]);min_digits=stoi(argv[8]);
    check(1<=S&&S<=128&&1<=depth&&depth<=8&&1<=G&&G<=S&&S%G==0,"shape slots");
    load(argv[1],argv[2]);
    check(1<=R&&T%R==0,"ratio slots");
    const int max_layers=stoi(argv[9]),sec=stoi(argv[10]);
    check(max_layers>=0&&sec>0,"limits");
    ifstream f(argv[3]);check(bool(f),"cannot open certificate");
    int id,x,y,r,a,b;
    char d1,d2,d3,d4;
    U last=UINT64_MAX,n_certs=0;
    while(f>>id>>d1>>x>>d2>>y>>d3>>r>>d4>>a) {
        check(d1==':'&&d2==':'&&d3==':'&&d4==':'&&0<=id&&id<int(table.size()) &&
                 0<=x&&x<G&&0<=y&&y<G&&0<=r&&r<R&&0<=a&&a<D,"bad cert row");
        U idx=encode({id,x,y,r,a});
        check(!n_certs || last<idx,"certificate not strictly sorted");
        last=idx;n_certs++;
        check(any_of(table[id].begin(),table[id].end(),[&](Band z){return z.a<=a&&a<z.b;}),"certificate outside candidate");
        auto& row=modified[cellid(id,x,y,r)];
        if(!row.empty()&&row.back().b==a)row.back().b++;
        else row.push_back({a,a+1});
    }
    check(f.eof()&&n_certs,"input ended");
    frozen_only=true;
    tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
    std::unordered_map<U,int> seen;
    deque<U> todo;
    auto enqueue=[&](Cell c,int l) {
        check(0<=c.id&&c.id<int(table.size()),"child row");
        const auto& bands=available(c.id,c.x,c.y,c.r);
        check(any_of(bands.begin(),bands.end(),[&](Band z){return z.a<=c.a&&c.a<z.b;}),"missing required replayer atom");
        U p=encode(c);
        if(seen.emplace(p,l).second)todo.push_back(p);
    };
    while(cin>>id>>x>>y>>r>>a>>b) {
        check(0<=id&&id<int(table.size())&&0<=x&&x<G&&0<=y&&y<G&&0<=r&&r<R&&0<=a&&a<b&&b<=D,"seed");
        for(int j=a;j<b;j++)enqueue({id,x,y,r,j},0);
    }
    check(cin.eof()&&!todo.empty(),"no roots");
    const auto initial=todo.size();
    const auto start=std::chrono::steady_clock::now();
    Int n=0, boundary=0;
    capture=true;
    while(!todo.empty()){
        U p=todo.front();todo.pop_front();
        int l=seen.at(p);
        if(max_layers&&l==max_layers){boundary++;continue;}
        if(n%1000==0&&std::chrono::duration_cast<std::chrono::seconds>(
                  std::chrono::steady_clock::now()-start).count()>=sec)
            throw runtime_error("frozen replay timed out");
        n++;
        auto [id,x,y,r,a]=decode(p);
        int g=id/W,k=id%W-W;
        Query q{g/2/N,g/2%N,g%2,
            {{x*S/G,(x+1)*S/G},{y*S/G,(y+1)*S/G},{k*T+r*T/R,k*T+(r+1)*T/R}},
            0,0,{{a*Q,(a+1)*Q}}};
        used_rows.clear();
        check(q.proof(0),"frozen proof rejected an obligation");
        for(auto z:used_rows)for(int a=z.lo;a<z.hi;a++)enqueue({z.row,z.xs,z.ys,z.rr,a},l+1);
    }
    cout<<"roots "<<initial<<" cert "<<n_certs<<" parameter cells "<<modified.size()<<" checked "<<n
        <<" boundary unchecked "<<boundary<<" boxes "<<calls<<" nodes "<<tested<<" donors "<<offered<<endl;
    return 0;
} catch(const std::exception& e){cerr<<e.what()<<endl;return 1;}
