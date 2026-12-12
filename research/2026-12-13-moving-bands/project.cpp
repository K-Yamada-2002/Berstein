// Project the level sets at actual prefix pairs, without rounding the
// displacement to an atom. Integer enclosures decide all accepted steps.
#define main original_auditor_main
#include "audit-closure.cpp"
#undef main
#include <deque>
#include <cmath>
using namespace audit;
using namespace std;
#include "common.h"

using Mask=uint64_t;
Input dataSet;
constexpr int N=26, W=155, H=52;
vector<Mask> rows;
Integer error[10][H+1];
constexpr Range one{unit,unit};
Range shift;
int example;
constexpr int outer[] = {170000,442000,362000};
Range p;
Integer factor;
struct Node {
    int a,b,c,d,id;
    bool right;
    Node* kids[3]{};
    Range lo,hi;
    Integer bottom,low,high;
    bool inside;
    Integer length()const{return hi.upper-lo.lower;}
    Node(int a,int b,int c,int d,int id,bool y):
        a(a),b(b),c(c),d(d),id(id),right(y) {
        require(0<=a && a<=d && 0<=b && b<=d && 0<=c && c<=d &&
            d>0 && d<1<<26 && abs(Integer(a)*d-Integer(b)*c)==1,"prefix");
        auto& s=dataSet.sides[id];
        auto r=[&](int n){return Range{floor_quotient(Wide(unit)*n,d),ceil_quotient(Wide(unit)*n,d)};};
        auto offset=[&](Range x,Range base) {
            return y ? sum(product(shift,base),negative(x)):x;
        };
        // Effective denominator after the common fractional transformation.
        // A and B are divided by d. The determinant still has magnitude 1.
        auto A=sum(r(c),negative(product(p,offset(r(a),r(c)))));
        auto B=sum(one,negative(product(p,offset(r(b),one))));
        auto shape=quotient(A,B);
        // The audited rational box is rounded OUT by less than one unit
        // at each end. Stay one whole unit inside both printed endpoints.
        inside=s.shape.lower<shape.lower && shape.upper<s.shape.upper;
        auto denom=sum(B,product(A,s.tails[s.anchor]));
        low=floor_quotient(Wide(d)*denom.lower*1024,unit);
        high=ceil_quotient(Wide(d)*denom.upper*1024,unit);
        require(low>0 && high<(Integer(1)<<38),"denominator");
        bottom=low/1024;
        auto project=[&](int j){
            auto t=s.tails[s.transitions[0].endpoint[j]];
            auto num=[&](Integer z){return (Wide(a)*z+Wide(b)*unit)*unit;};
            auto den=[&](Integer z){return Wide(c)*z+Wide(d)*unit;};
            if(s.parity) swap(t.lower,t.upper);
            Range value{floor_quotient(num(t.lower),den(t.lower)),
                        ceil_quotient(num(t.upper),den(t.upper))};
            Range u=offset(value,one);
            return quotient(y?negative(u):u,sum(one,negative(product(p,u))));
        };
        lo=project(0); hi=project(1);
        require(-2*unit<=lo.lower && lo.upper<=2*unit &&
                -2*unit<=hi.lower && hi.upper<=2*unit && lo.lower<=hi.upper,"range");
    }
};
deque<Node> pool;
Node* child(Node* s,int k){
    auto& c=s->kids[k-1];
    if(!c) {
        auto v=dataSet.sides[s->id].transitions[k].state;
        if(v<0)return nullptr;
        pool.emplace_back(s->b,s->a+k*s->b,s->d,s->c+k*s->d,v,s->right);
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
int signum;
Integer front,best;
int chosen,visits;
long long seen;

bool offer(Node* x,Node* y){
    if(!x->inside||!y->inside)return false;
    int w=(2+dataSet.sides[x->id].parity)*(2+dataSet.sides[y->id].parity);
    Wide limit=Wide(front)*x->bottom*y->bottom;
    if(Wide(error[w][H])*factor>limit)return false;
    // Find the weakest level paying for the whole band, even at its start.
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
    // segment of the normalized displacement for every p in the box.
    auto endpoint=[&](int j,bool upper){return endAt(x,j,upper)+endAt(y,j,upper);};
    while(z){
        int i=__builtin_ctzll(z);
        Mask stop=~z&(~Mask(0)<<i);
        int j=stop?__builtin_ctzll(stop):64;
        z=stop?z&(~Mask(0)<<j):0;
        Integer left=signum>0 ? endpoint(i,true):-endpoint(j,false);
        if(left>front*1024)continue;
        Integer right=signum>0 ? endpoint(j,false):-endpoint(i,true);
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
    if(signum<0){swap(small,large);small=-small;large=-large;}
    if(small>front||large<=best)return;
    if(offer(x,y))return;
    if(best>front && large-small<3*(best-front))return;
    bool left=x->length()>=y->length();
    auto s=left?x:y;
    for(int a=1;a<=3;a++){
        bool forward=(signum>0)!=bool(dataSet.sides[s->id].parity);
        int d=forward?a:4-a;
        auto z=child(s,d);
        if(z)walk(left?z:x,left?y:z,depth+1);
        if(best>front && (visits>250 || best-front>front/40000))return;
    }
}
void run(Integer lo,Integer hi,int sign){
    signum=sign;
    pool.clear();
    // Left prefix 11. Right prefix 11 or 12. The driver checks the IDs.
    Node x(1,1,1,2,4,false);
    Node y=example==2 ? Node(1,2,1,3,0,true) : Node(1,1,1,2,4,true);
    int count=0,peak=0,mn=H,mx=0;
    seen=0;
    for(front=lo;front<hi;front=best){
        visits=0;best=front;
        walk(&x,&y,0);
        if(best<=front){
            cerr<<"stalled "<<front<<" "<<double(front)/unit<<" nodes "<<visits<<" count "<<count<<" tree "<<pool.size()<<endl;
            exit(2);
        }
        seen+=visits;
        peak=max(peak,visits);
        mn=min(mn,chosen);mx=max(mx,chosen);
        count++;
        if(count>1500000)throw runtime_error("bound reached");
    }
    cout<<sign<<" "<<count<<" "<<peak<<" "<<mn<<" "<<mx<<" "<<pool.size()<<" "<<seen<<endl;
}
int main(int argc,char** argv){
    require(argc==6,"graph table B p.txt example");
    example=stoi(argv[5]);
    require(0<=example && example<3,"example");
    int num[]={6,5,9}, den[]={5,4,7};
    shift={unit*num[example]/den[example], (unit*num[example]+den[example]-1)/den[example]};
    dataSet=read_input(argv[1]);
    Integer B=stoll(argv[3]);
    require(B>0 && B<=1000000000,"bound");
    factor=2*B+1;
    require(dataSet.states==N && dataSet.last==W,"graph");
    const uint16_t native=1;
    require(*reinterpret_cast<const unsigned char*>(&native)==1,"use little endian");
    rows.resize((H+1)*N*N*W);
    ifstream in(argv[2],ios::binary);
    in.read(reinterpret_cast<char*>(rows.data()),rows.size()*8);
    require(bool(in),"short table");
    // The last, empty layer of the checked family is not used.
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
    ifstream boxes(argv[4]);
    for (int n=0;n<8;n++) {
        require(bool(boxes>>p.lower>>p.upper),"missing box");
        require(0<=p.lower&&p.lower<=p.upper&&p.upper<=unit/2,"p");
        for(int s:{1,-1})run(unit/outer[example],(unit+999)/1000,s);
    }
}
