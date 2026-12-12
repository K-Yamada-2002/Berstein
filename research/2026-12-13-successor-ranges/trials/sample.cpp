// Floating pilot only. Sample a different parameter on each sweep.
// A run [l,h] represents the consecutive atoms with indices l*N ... h*N-1.
#define main original_audit_main
#include "audit-closure.cpp"
#undef main
#include <cmath>
using namespace audit;
using namespace std;

constexpr int width=66, atoms=2048, limit=140;
const double pitch=log(1.043);
struct Run { double l,h; };
struct Axis { double start, length, derivative; int child; };
struct Move { Axis x,y; double shift, score; };
using Menu=vector<vector<Move>>;

struct Cover {
    vector<Run> runs;
    bool contains(double l,double h) const {
        for(auto r:runs) if(r.h>=h) return r.l<=l;
        return false;
    }
    void add(double l,double h) {
        auto i=runs.begin();
        while(i!=runs.end() && i->h<l) ++i;
        if(i==runs.end() || i->l>h){
            runs.insert(i,{l,h});
            return;
        }
        i->l=min(l,i->l);
        i->h=max(h,i->h);
        auto j=i+1;
        while(j!=runs.end() && j->l<=i->h){
            i->h=max(i->h,j->h);
            ++j;
        }
        runs.erase(i+1,j);
    }
};

double mid(Range v){return double(v.lower+v.upper)/(2*unit);}

vector<vector<Axis>> axes(const Input& d, bool high) {
    vector<vector<Axis>> out(d.states);
    for(int i=0;i<d.states;i++){
        const auto& s=d.sides[i];
        double a=mid(s.tails[s.anchor]);
        double r=double(high?s.shape.upper:s.shape.lower)/unit;
        for(const auto& t:s.transitions){
            if(t.state<0){out[i].push_back({});continue;}
            auto pos=[&](int j){
                double x=mid(s.tails[t.endpoint[j]]);
                return (s.parity?-1:1)*(x-a)*(1+r*a)/(1+r*x);
            };
            bool upper=high==bool(s.parity);
            double u=double(upper?t.derivative.upper:t.derivative.lower)/unit;
            out[i].push_back({pos(0),pos(1)-pos(0),u,t.state});
        }
    }
    return out;
}

Menu prepare(const Input& d,const vector<vector<Axis>>& a,const vector<vector<Axis>>& b) {
    int n=d.states;
    Menu menu(n*n);
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        auto& out=menu[i*n+j];
        for(auto p:d.pairs){
            if(p.spine && !(d.sides[i].transitions[p.left].spine &&
                            d.sides[j].transitions[p.right].spine))continue;
            auto x=a[i][p.left],y=b[j][p.right];
            if(x.length==0 || y.length==0)continue;
            double q=log(y.derivative/x.derivative)/pitch;
            if(abs(q)<2*width)out.push_back({x,y,q,x.length*y.length});
        }
        sort(out.begin(),out.end(),[](const Move& u,const Move& v){return u.score>v.score;});
        if(out.size()>limit)out.resize(limit);
    }
    return menu;
}

int main(int argc,char**argv){
    require(argc==2,"supply three.dat");
    auto d=read_input(argv[1]);
    int n=d.states;
    require(n==26,"expected three-ban chart");
    vector<vector<Run>> table(n*n*width,vector<Run>{{0,1}});
    auto index=[&](int i,int j,int k){
        if(k>=0){swap(i,j);k=-1-k;}
        return (i*n+j)*width+width+k;
    };
    auto low=axes(d,false),high=axes(d,true);
    Menu menus[4];
    Cover cover;
    for(int sweep=0;sweep<90;sweep++){
        int corner=sweep%4;
        const auto& a=corner&1?high:low;
        const auto& b=corner&2?high:low;
        auto& menu=menus[corner];
        if(menu.empty())menu=prepare(d,a,b);
        double phases[]={1e-8,1-1e-8,.5};
        double phase=phases[(sweep/4)%3];
        int changes=0,count=0,spans=0,peak=0;
        for(int g=0;g<n*n;g++)for(int k=-width;k<0;k++){
            auto& current=table[index(g/n,g%n,k)];
            if(current.empty())continue;
            double ratio=exp(pitch*(k+phase));
            double size=a[g/n][0].length+ratio*b[g%n][0].length;

            // Add the complement so that only the old runs require a cover.
            cover.runs.clear();
            double cursor=0;
            for(auto p:current){
                if(cursor<p.l)cover.add(cursor,p.l);
                cursor=p.h;
            }
            if(cursor<1)cover.add(cursor,1);
            for(const auto& e:menu[g]){
                int h=k+int(floor(e.shift+phase));
                if(h>=width || h< -width)continue;
                double l=(e.x.start+ratio*e.y.start)/size;
                double w=(e.x.length+ratio*e.y.length)/size;
                if(cover.contains(l,l+w))continue;
                for(auto p:table[index(e.x.child,e.y.child,h)])
                    cover.add(l+w*p.l-1e-13,l+w*p.h+1e-13);
                if(cover.contains(0,1))break;
            }
            if(!cover.contains(0,1)){
                changes++;
                vector<Run> next;
                for(auto r:current)for(auto t:cover.runs){
                    double l=max(r.l,ceil(t.l*atoms)/atoms);
                    double h=min(r.h,floor(t.h*atoms)/atoms);
                    if(l<h)next.push_back({l,h});
                }
                current.swap(next);
            }
            for(auto p:current)count+=int((p.h-p.l)*atoms);
            spans+=current.size();
            peak=max(peak,int(current.size()));
        }
        cout<<sweep+1<<" "<<count<<" "<<changes<<" "<<spans<<" "<<peak<<endl;
    }
}
