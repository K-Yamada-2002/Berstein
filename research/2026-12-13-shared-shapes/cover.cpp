// Derived from moving-bands/project.cpp. The Python driver checks each
// exceptional prefix pair. Integer comparisons decide each advance.
#define main original_auditor_main
#include "audit-closure.cpp"
#undef main
#include <deque>
#include <map>
#include <cmath>
using namespace audit;
using namespace std;
#include "common.h"

using Mask=uint64_t;
Input dataSet;
int N,H;
constexpr int W=155;
vector<Mask> rows;
Integer error[10][61];
Integer factor;

struct Node {
    int a,b,c,d,id;
    Node* kids[3]{};
    Range lo,hi;
    Integer bottom,low,high;
    bool inside;
    Integer length()const{return hi.upper-lo.lower;}
    Node(int a,int b,int c,int d,int id):
        a(a),b(b),c(c),d(d),id(id) {
        require(0<=a && a<=d && 0<=b && b<=d && 0<=c && c<=d &&
            d>0 && d<(1<<24) && abs(Integer(a)*d-Integer(b)*c)==1,"prefix");
        auto& s=dataSet.sides.at(id);
        inside=Wide(d)*(s.shape.lower+1)<=Wide(c)*unit && Wide(c)*unit<=Wide(d)*(s.shape.upper-1);
        auto denom=[&](Integer t){return Wide(c)*t+Wide(d)*unit;};
        Range anchor=s.tails[s.anchor];
        low=floor_quotient(denom(anchor.lower),unit/1024);
        high=ceil_quotient(denom(anchor.upper),unit/1024);
        require(low>=1024 && high<(Integer(1)<<36),"denominator");
        bottom=low/1024;
        auto project=[&](int j){
            auto t=s.tails[s.transitions[0].endpoint[j]];
            auto num=[&](Integer z){return (Wide(a)*z+Wide(b)*unit)*unit;};
            if(s.parity) swap(t.lower,t.upper);
            return Range{floor_quotient(num(t.lower),denom(t.lower)),
                         ceil_quotient(num(t.upper),denom(t.upper))};
        };
        lo=project(0); hi=project(1);
        require(0<=lo.lower && hi.upper<=unit && lo.lower<=hi.upper,"range");
    }
};
deque<Node> pool;
Node* child(Node* s,int k){
    auto& c=s->kids[k-1];
    if(!c) {
        auto v=dataSet.sides[s->id].transitions[k].state;
        if(v<0)return nullptr;
        pool.emplace_back(s->b,s->a+k*s->b,s->d,s->c+k*s->d,v);
        c=&pool.back();
    }
    return c;
}
Mask row(int i,int j,int k,int h) {
    if(k>=0){swap(i,j);k=-1-k;}
    return rows.at(((h*N+i)*N+j)*W+k+W);
}
int lookup[65537];
Integer endAt(Node* a,int j,bool upper) {
    Integer t=fraction(dataSet.sides[a->id],j)/(unit/1024);
    return upper ? (1024-t)*a->lo.upper+t*a->hi.upper :
                   (1024-t)*a->lo.lower+t*a->hi.lower;
}

Integer front,best;
int chosen,visits;
long long seen;

bool offer(Node* x,Node* y){
    if(!x->inside||!y->inside)return false;
    int w=(2+dataSet.sides[x->id].parity)*(2+dataSet.sides[y->id].parity);
    Wide limit=Wide(unit)*x->bottom*y->bottom;
    if(Wide(error[w][H])*factor>limit)return false;
    // Find the weakest level paying for the whole band, with the requested absolute precision.
    int a=0,h=H;
    while(a<h){
        int m=(a+h)/2;
        if(Wide(error[w][m])*factor<=limit) h=m;
        else a=m+1;
    }
    auto& cuts=dataSet.grid;
    // Floating point only suggests a starting bin. Check both sides with
    // integers, intersecting all the masks up to the upper enclosure.
    double q=double(x->low)/y->high;
    if(q>4.01 || q<0.24)return false;
    int k=lookup[min(65536,int(q*q*4096))];
    auto sq=[](Integer v){return Wide(v)*v;};
    while(k<W && sq(x->low)*unit>=sq(y->high)*cuts[W+k+1].upper)k++;
    if(k>=W || sq(x->low)*unit<sq(y->high)*cuts[W+k].upper)return false;
    Mask z=row(x->id,y->id,k,h);
    while(z && sq(x->high)*unit>sq(y->low)*cuts[W+k+1].lower){
        if(++k>=W)return false;
        z &= row(x->id,y->id,k,h);
    }
    // Endpoint scale is 1024 * unit. The inward interval covers a full
    // segment of the physical sum of the two arms.
    auto endpoint=[&](int j,bool upper){return endAt(x,j,upper)+endAt(y,j,upper);};
    while(z){
        int i=__builtin_ctzll(z);
        Mask stop=~z&(~Mask(0)<<i);
        int j=stop?__builtin_ctzll(stop):64;
        z=stop?z&(~Mask(0)<<j):0;
        Integer left=endpoint(i,true);
        if(left>front*1024)continue;
        Integer right=endpoint(j,false);
        if(right>=(best+1)*1024) {
            best=right/1024;
            chosen=h;
            return true;
        }
    }
    return false;
}
void walk(Node* x,Node* y,int depth) {
    if(++visits>12000)return;
    if(pool.size()>1300000) throw runtime_error("tree cap");
    if(depth>58 || x->d>4000000 || y->d>4000000)return;
    Integer small=x->lo.lower+y->lo.lower,large=x->hi.upper+y->hi.upper;
    if(small>front||large<=best)return;
    if(offer(x,y))return;
    if(best>front && large-small<3*(best-front))return;
    bool left=x->length()>=y->length();
    auto s=left?x:y;
    for(int a=1;a<=3;a++){
        bool forward=!dataSet.sides[s->id].parity;
        int d=forward?a:4-a;
        auto z=child(s,d);
        if(z)walk(left?z:x,left?y:z,depth+1);
        if(best>front && (visits>250 || best-front>unit/4000000))return;
    }
}

// Root matrices, state indices and exceptional-prefix guards are
// independently checked by the Python driver before being sent here.
using Root=pair<Node*,Node*>;
map<string,Node*> stems;
Node* load() {
    string word;
    int a,b,c,d,i;
    require(bool(cin>>word>>a>>b>>c>>d>>i),"bad prefix");
    auto& ptr=stems[word];
    if(!ptr) {
        require(0<d && d<=4000000, "initial denominator");
        pool.emplace_back(a,b,c,d,i);
        ptr=&pool.back();
    }
    require(ptr->id==i && ptr->a==a && ptr->b==b && ptr->c==c && ptr->d==d,
            "inconsistent prefix");
    return ptr;
}

void run(Integer lo,Integer hi){
    pool.clear();
    stems.clear();
    vector<Root> roots;
    vector<int> hits;
    auto read_roots=[&](){
        int k;
        require(bool(cin>>k) && k>=0 && k<20000,"bad number of roots");
        while(k-->0){
            auto x=load(),y=load();
            roots.push_back({x,y});
            hits.push_back(0);
        }
    };
    read_roots();
    int base=int(roots.size());
    int count=0,peak=0,mn=H,mx=0;
    seen=0;
    auto offer_root=[&](int i){
        auto [x,y]=roots[i];
        if(x->lo.lower+y->lo.lower>front || x->hi.upper+y->hi.upper<=front)return;
        visits=0;
        walk(x,y,0);
        seen+=visits;
        peak=max(peak,visits);
        if(best>front) hits[i]++;
    };
    for(front=lo;front<hi;front=best){
        best=front;
        for(int i=0; i<base && best==front; ++i) offer_root(i);
        for(int i=int(roots.size())-1; i>=base && best==front; --i) offer_root(i);
        if(best<=front){
            // Add the next fixed group when the current menus stop advancing.
            int old=int(roots.size());
            read_roots();
            for(int i=int(roots.size())-1; i>=old && best==front; --i) offer_root(i);
        }
        if(best<=front){
            cerr.precision(17);
            cerr<<"stalled "<<front<<" "<<double(front)/unit<<" count "<<count<<" tree "<<pool.size()<<endl;
            exit(2);
        }
        mn=min(mn,chosen);mx=max(mx,chosen);
        count++;
        if(count>3200000)throw runtime_error("band cap");
    }
    cout<<count<<" "<<peak<<" "<<mn<<" "<<mx<<" "<<pool.size()<<" "<<seen<<" "<<front<<endl;
    for(auto u:hits)cout<<u<<" ";
    cout<<endl;
}
int main(int argc,char** argv){
    require(argc==7,"graph table precision lower upper last-level");
    dataSet=read_input(argv[1]);
    N=dataSet.states;
    H=stoi(argv[6]);
    require(H>=1 && H<=60 && N<=30,"dimensions");
    factor=stoll(argv[3]);
    require(factor>0 && factor<=10000000000000LL,"precision");
    require(dataSet.first==-W && dataSet.last==W,"graph");
    const uint16_t native=1;
    require(*reinterpret_cast<const unsigned char*>(&native)==1,"use little endian");
    rows.resize((H+1)*N*N*W);
    ifstream in(argv[2],ios::binary);
    in.read(reinterpret_cast<char*>(rows.data()),rows.size()*8);
    require(bool(in),"short table");
    // Use only levels from the checked table.
    for(int w:{4,6,9})for(int h=0;h<=H;h++){
        // unit^2 is divisible by 2^h, so the shift below loses nothing.
        Wide t=Wide(unit)*unit*w;
        Integer lo=0,hi=4*unit;
        while(lo+1<hi){
            Integer m=(lo+hi)/2;
            if(Wide(m)*m>=(t>>h))hi=m;
            else lo=m;
        }
        error[w][h]=hi;
    }
    int bin=-W;
    for(int j=0;j<=65536;j++){
        while(bin+1<W && dataSet.grid[W+bin+1].upper<=Integer(j)*(unit/4096)) bin++;
        lookup[j]=bin;
    }
    Integer l=stoll(argv[4]),r=stoll(argv[5]);
    require(unit<=l && l<r && r<2*unit,"bad window");
    run(l,r);
}
