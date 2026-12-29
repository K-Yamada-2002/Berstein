// Test initial placements of one run of twos against an arbitrary
// path in the opposite arm. No floating point is used.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
using namespace std;

namespace {
using Int=int64_t;
using Wide=__int128;
constexpr Int S=Int(1)<<32,Q=Int(1)<<40;
constexpr int O=16,N=42,W=419,D=208,COUNT=2*N*N*W;
constexpr int STEPS=4;
struct Range {Int l,h;};
using Parts=vector<Range>;
using Layer=vector<Parts>;
void check(bool ok,const char* msg){if(!ok)throw runtime_error(msg);}
Int floorq(Wide a,Int b){
    check(b>0,"nonpositive denominator");
    Wide z=(a<0?a-(b-1):a)/b;
    check(-1000*S<=z&&z<=1000*S,"result range");
    return Int(z);
}
Int ceilq(Wide a,Int b){return -floorq(-a,b);}
Range product(Range m,Range n){
    return {floorq(Wide(m.l)*n.l,S),ceilq(Wide(m.h)*n.h,S)};
}
Range divide(Range m,Range n){
    return {floorq(Wide(S)*m.l,n.h),ceilq(Wide(S)*m.h,n.l)};
}
Parts combine(Parts u){
    sort(u.begin(),u.end(),[](Range a,Range b){return a.l<b.l;});
    Parts v;
    for(auto t:u){
        if(t.l>t.h)continue;
        if(!v.empty()&&v.back().h>=t.l)v.back().h=max(v.back().h,t.h);
        else v.push_back(t);
    }
    return v;
}
Parts intersect(const Parts& a,const Parts& b){
    Parts v;
    size_t i=0,j=0;
    while(i<a.size()&&j<b.size()){
        auto l=max(a[i].l,b[j].l),h=min(a[i].h,b[j].h);
        if(l<=h)v.push_back({l,h});
        if(a[i].h<=b[j].h)++i;else ++j;
    }
    return v;
}

int key(int i,int j,int s,int b){return (2*(i*N+j)+s)*W+b;}
int index_of[COUNT];
vector<array<uint8_t,D>> ranks;
void read_rows(const string& dir){
    ifstream file(dir+"/rows");
    ranks.resize(1);
    string line;
    for(int j=0;j<COUNT;++j){
        check(bool(getline(file,line)),"rows");
        if(j/(2*N*W)!=O&&j/(2*W)%N!=O)continue;
        index_of[j]=int(ranks.size());
        ranks.emplace_back();
        auto& row=ranks.back();
        row.fill(0);
        const char* p=line.c_str();
        while(*p){
            char* e;
            int a=int(strtol(p,&e,10));
            if(p==e)break;
            p=e;
            int b=int(strtol(p,&e,10));
            check(p!=e&&0<=a&&a<b&&b<=D,"table");
            fill(row.begin()+a,row.begin()+b,1);
            p=e;
        }
    }
    check(ranks.size()==69555,"slice");
    for(auto name:{"/lowres","/bres"}){
        ifstream f(dir+name);
        while(getline(f,line)){
            char* e;
            int d=int(strtol(line.c_str(),&e,10));
            int i=int(strtol(e,&e,10));
            check(0<=i&&i<COUNT,"rank index");
            if(!index_of[i])continue;
            auto& row=ranks[index_of[i]];
            while(*e){
                char* p=e;
                int a=int(strtol(p,&e,10));
                if(p==e)break;
                p=e;
                int b=int(strtol(p,&e,10));
                check(p!=e&&0<=a&&a<b&&b<=D,"runs");
                for(int z=a;z<b;z++){
                    check(row[z]==d&&d<19,"rank");
                    row[z]=uint8_t(d+1);
                }
            }
        }
        check(f.eof(),"rank input");
    }
    int count,i,z;
    cin>>count;
    check(count>=0&&count<10000,"holes");
    for(int j=0;j<count;j++){
        cin>>i>>z;
        check(0<=i&&i<COUNT&&index_of[i]&&0<=z&&z<D,"hole");
        ranks[index_of[i]][z]=0;
    }
}

struct Bin {Int l,h;int number;bool swap;};
vector<Bin> bins;
Range rate,center,seed;
struct Edge {
    int child;
    Int p,q,u,v;
    Range width;
};
struct Node {
    int state,cost;
    vector<Edge> next;
};
vector<Node> graph;
int B;
vector<Int> mesh;
int slot(int i,int sign,int r){return (2*i+sign)*B+r;}
void read_problem(){
    vector<Int> cuts(W+1);
    for(auto& t:cuts)cin>>t;
    check(cuts.back()==Q&&cuts[0]*1000>88*Q,"cuts");
    for(int b=0;b<W;b++){
        check(cuts[b]<cuts[b+1],"order");
        bins.push_back({floorq(Wide(S)*cuts[b],Q),ceilq(Wide(S)*cuts[b+1],Q),b,false});
    }
    for(int b=W-1;b>=0;b--)
        bins.push_back({floorq(Wide(S)*Q,cuts[b+1]),ceilq(Wide(S)*Q,cuts[b]),b,true});
    cin>>B>>rate.l>>rate.h>>center.l>>center.h>>seed.l>>seed.h;
    check(B>=8&&B<=4000&&6*rate.l>S&&rate.l<=rate.h&&rate.h*1000<173*S,"rate");
    check(0<center.l&&center.l<=center.h&&center.h<S,"center");
    check(0<seed.l&&seed.l<=seed.h&&seed.h<S,"seed");
    for(Int k=0;k<=B;++k)mesh.push_back(S+floorq(Wide(S)*k*(2*B+3*k),B*B));
    check(mesh[0]==S&&mesh[B]==6*S,"mesh");
    int n;
    cin>>n;
    check(0<n&&n<200,"vertices");
    graph.resize(n);
    for(auto& a:graph){
        int m;
        cin>>a.state>>a.cost>>m;
        check(0<=a.state&&a.state<34&&0<=a.cost&&a.cost<=19&&0<m&&m<=3,"state");
        a.next.resize(m);
        for(auto& e:a.next){
            cin>>e.child>>e.p>>e.q>>e.u>>e.v>>e.width.l>>e.width.h;
            check(0<=e.child&&e.child<n&&0<=e.p&&e.p<e.q&&e.q<=S,"endpoint");
            check(0<=e.u&&e.u<e.v&&e.v<=S&&e.p<=e.u&&e.q<=e.v,"opposite endpoint");
            check(e.width.l*50>S&&e.width.l<=e.width.h&&e.width.h<=S,"contraction");
        }
    }
    check((cin>>ws).eof(),"input end");
}

// The normalized target is (y + R z)/(1+R) in the increasing
// coordinate on the variable arm. Keep the closed complement of
// the interiors of guaranteed bands. The ends of the bins overlap.
Parts missing(int j,int c,int flip,Range z,Range r){
    if(!c||r.l<=bins.front().l+1||
       r.h>=bins.back().h-1)return {{0,S}};
    if(flip)z={S-z.h,S-z.l};
    Parts gaps;
    auto it=lower_bound(bins.begin(),bins.end(),r.l,
                       [](Bin b,Int v){return b.h<v;});
    check(it!=bins.end()&&it->l<=r.h,"ratio");
    for(;it!=bins.end()&&it->l<=r.h;it++){
        int t=it->number;
        int row=it->swap?key(O,j,flip,t):key(j,O,flip,t);
        auto& v=ranks.at(index_of[row]);
        auto good=[&](int i){int d=v[it->swap&&flip?D-1-i:i];return 0<d&&d<=c;};
        Int a=max(it->l,r.l),b=min(it->h,r.h);
        auto place=[](int i,Int x,Int m){
            return Wide(S)*S*i+Wide(m)*(S*i-x*D);
        };
        Int p=0;
        for(int i=0;i<D;){
            if(!good(i)){++i;continue;}
            int h=i+1;
            while(h<D&&good(h))++h;
            Int l=ceilq(max(place(i,z.l,a),place(i,z.l,b)),D*S);
            Int u=floorq(min(place(h,z.h,a),place(h,z.h,b)),D*S);
            if(l<u&&u>0&&l<S){
                if(p<=l)gaps.push_back({p,l});
                p=max(p,u);
            }
            i=h;
        }
        if(p<=S)gaps.push_back({p,S});
    }
    return combine(std::move(gaps));
}
Parts initial(int j,int c,int sign,int r){
    Range v{mesh[r],mesh[r+1]};
    Parts allowed{{0,S}};
    for(int k=-1;k<=2;++k){
        Range t=v;
        if(k<0)t=divide(t,rate);
        else for(int i=0;i<k;i++)t=product(t,rate);
        allowed=intersect(allowed,missing(j,c,sign^(k%2!=0),center,t));
        if(allowed.empty())break;
    }
    return allowed;
}

int check_seed(){
    int checks=0;
    for(const Bin& b:bins){
        if(b.swap||5*b.h<2*S)continue;
        for(int s:{0,1}){
            auto& row=ranks.at(index_of[key(O,O,s,b.number)]);
            Int a=s?S-seed.h:seed.l,h=s?S-seed.l:seed.h;
            Int left=S,right=0;
            for(Int t:{max(b.l,(2*S)/5),b.h}){
                left=min(left,floorq(Wide(S)*seed.l+Wide(t)*a,S+t));
                right=max(right,ceilq(Wide(S)*seed.h+Wide(t)*h,S+t));
            }
            bool good=false;
            for(int i=0;i<D;){
                if(!row[i]){++i;continue;}
                int j=i+1;while(j<D&&row[j])++j;
                if(12*(left*D-S*i)>S*D&&12*(S*j-right*D)>S*D)good=true;
                i=j;
            }
            check(good,"initial margin");
            ++checks;
        }
    }
    return checks;
}

Range image(const Edge& e,Range w){
    return {floorq(Wide(e.p)*w.h+Wide(e.q)*(S-w.h),S),
            ceilq(Wide(e.u)*w.l+Wide(e.v)*(S-w.l),S)};
}
// The budget is measured by the number of further twos. A shift
// of zero can use the current necessary condition for this budget.
using Layers=array<Layer,STEPS+1>;
Parts pull(int i,int sign,int r,int n,const Layers& f){
    int row=slot(i,sign,r);
    auto& prior=f[n%f.size()][row];
    if(prior.empty())return {};
    Parts all;
    for(auto& e:graph[i].next){
        Range t=divide({mesh[r],mesh[r+1]},e.width);
        for(int k=0;k<=STEPS;k++){
            if(t.l<=6*S&&t.h>=S){
                if(n<k)all.push_back({e.p,e.v});
                else {
                    int a=max(0,int(lower_bound(mesh.begin(),mesh.end(),t.l)-mesh.begin())-1);
                    int b=min(B-1,int(upper_bound(mesh.begin(),mesh.end(),t.h)-mesh.begin())-1);
                    const auto& next=f[(n-k)%f.size()];
                    for(int h=a;h<=b;h++){
                        auto& v=next[slot(e.child,sign^1^(k%2),h)];
                        for(auto w:v)all.push_back(image(e,w));
                    }
                }
            }
            if(k==STEPS)check(t.h<6*S,"failed to place next ratio");
            t=product(t,rate);
        }
    }
    return intersect(prior,combine(std::move(all)));
}
bool report(const Layer& v){
    Int count=0,parts=0,top=0,length=0;
    for(auto& u:v){
        if(u.empty())continue;
        check(u.size()<=1000000,"fragmentation");
        ++count;parts+=Int(u.size());top=max(top,Int(u.size()));
        for(auto b:u)length+=b.h-b.l;
    }
    cout<<"["<<count<<","<<parts<<","<<top<<","<<length<<"]"<<flush;
    return count>0;
}
}
int main(int argc,char** argv)try{
    check(argc==2,"usage: track cache < instance");
    read_rows(argv[1]);
    read_problem();
    int starts=check_seed();
    cout<<"{\"seed_checks\":"<<starts<<",\"steps\":[";
    Layers f;
    for(auto& v:f)v.resize(2*B*graph.size());
    for(int i=0;i<int(graph.size());i++)for(int s:{0,1})for(int r=0;r<B;r++)
        f[0][slot(i,s,r)]=initial(graph[i].state,graph[i].cost,s,r);
    int n=0;
    check(report(f[0]),"empty first layer");
    for(;;){
        if(n)f[n%f.size()]=f[(n-1)%f.size()];
        auto& current=f[n%f.size()];
        for(int turn=0;turn<4;turn++)
            for(int i=0;i<int(graph.size());i++)for(int s:{0,1})for(int r=0;r<B;r++){
                auto& item=current[slot(i,s,r)];
                if(!item.empty())item=pull(i,s,r,n,f);
            }
        cout<<',';
        if(!report(current)||n>=36)break;
        ++n;
    }
    cout<<"],\"budget\":"<<n<<"}"<<endl;
    for(auto& z:f[n%f.size()])check(z.empty(),"not eliminated");
}catch(const exception& e){
    cerr<<e.what()<<endl;
    return 1;
}
