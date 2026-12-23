#define WIDTH_AS_LIBRARY
#include "kernel.hpp"
#include <chrono>
#include <deque>
#include <unordered_map>

using U=uint64_t;
struct Cell {int id,x,y,r,a;};
U encode(Cell w) {return ((((U(w.id)*G+w.x)*G+w.y)*R+w.r)*D+w.a);}
Cell decode(U p) {
    int a=p%D;p/=D;int r=p%R;p/=R;int y=p%G;p/=G;int x=p%G;p/=G;
    return {int(p),x,y,r,a};
}
void loc(ostream& f,U p) {
    auto [id,x,y,r,a]=decode(p);
    f<<id<<':'<<x<<':'<<y<<':'<<r<<':'<<a;
}
int main(int argc,char** argv) try {
    check(argc==10,"local chart table S depth shape_parts ratio_parts min_digits cap seconds");
    S=stoi(argv[3]);depth=stoi(argv[4]);G=stoi(argv[5]);R=stoi(argv[6]);min_digits=stoi(argv[7]);
    check(1<=G&&G<=S&&S%G==0,"shape slots");
    load(argv[1],argv[2]);
    check(1<=R&&T%R==0,"ratio slots");
    const int cap=stoi(argv[8]),sec=stoi(argv[9]);
    tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
    auto query=[&](Cell a){
        int g=a.id/W,k=a.id%W-W;
        return Query{g/2/N,g/2%N,g%2,
            {{a.x*S/G,(a.x+1)*S/G},{a.y*S/G,(a.y+1)*S/G},
                {k*T+a.r*T/R,k*T+(a.r+1)*T/R}},0,0,{{a.a*Q,(a.a+1)*Q}}};
    };
    unordered_map<U,U> pred;
    deque<U> todo;
    auto enqueue=[&](U p,U from){
        if(pred.emplace(p,from).second)todo.push_back(p);
    };
    int id,x,y,r,a,b;
    while(cin>>id>>x>>y>>r>>a>>b) {
        check(0<=id&&id<int(table.size())&&0<=x&&x<G&&0<=y&&y<G&&0<=r&&r<R&&0<=a&&a<b&&b<=D,"bad seeds");
        check(any_of(table[id].begin(),table[id].end(),[&](Band z){return z.a<=a&&b<=z.b;}),"seeds absent");
        for(int m=a;m<b;m++)enqueue(encode({id,x,y,r,m}),UINT64_MAX);
    }
    int n=0,bad=0;
    auto start=std::chrono::steady_clock::now();
    capture=true;
    while(!todo.empty()&&n<cap) {
        U p=todo.front();todo.pop_front();
        auto q=query(decode(p));
        used_rows.clear();n++;
        if(!q.proof(0)){
            bad++;
            cout<<"bad box ";
            loc(cout,p); cout<<" path";
            for(U z=pred[p];z!=UINT64_MAX;z=pred[z]){cout<<' ';loc(cout,z);}
            cout<<"\n";break;
        }
        for(auto z:used_rows)for(int a=z.lo;a<z.hi;a++)enqueue(encode({z.row,z.xs,z.ys,z.rr,a}),p);
        if(n%128==0&&std::chrono::duration_cast<std::chrono::seconds>(
                 std::chrono::steady_clock::now()-start).count()>=sec)break;
    }
    cout<<"checked "<<n<<" reached "<<pred.size()<<" pending "<<todo.size()<<" bad "<<bad
        <<" boxes "<<calls<<" nodes "<<tested<<" donors "<<offered<<endl;
    if(!bad&&todo.empty()&&n>0)cerr<<"candidate observed closure; independent replay needed\n";
    return 0;
} catch(const std::exception& e){cerr<<e.what()<<endl;return 1;}
