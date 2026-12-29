// Upper sums for simultaneous children via linear inequalities in the parent ratio.
#include "chart.hpp"
namespace {
struct Line { I bias,slope; };
struct Zone { Line low,high;I a,b;int id; };
// low and high bound D * (1+rho) * z.
Line line(int x,I p,I q){return {p*(D-x)+q*x,x};}
// Test low <= high on ratios [a,b]. Bounds rounded out by one unit.
bool test(Line low,Line high,I& a,I& b){
    I k=high.slope-low.slope;
    I h=(low.bias-high.bias)*(Q/S);
    if(k>0)a=max(a,h/k-1);
    if(k<0)b=min(b,h/k+1);
    return a<=b && (k!=0 || h<=0);
}
bool pairtest(const Zone& x,const Zone& y,I& a,I& b){
    return test(x.low,y.high,a,b)&&test(y.low,x.high,a,b);
}
struct List { int pos[3]; };
vector<List> terms;
vector<int> stop;
struct Work {
    array<vector<Zone>,3> part;
    int digits;
    List trial;
    const Zone* picked[4];
    void add(int k,I a,I b){
        if(k==digits){
            if(!(trial.pos[0]||trial.pos[1]||trial.pos[2]))return;
            terms.push_back(trial);
            check(terms.size()<25000000,"terms limit");
            return;
        }
        if(k>=3)throw runtime_error("digit index");
        bool have=false;
        for(const Zone& z:part[k]){
            I ll=max(a,z.a),rr=min(b,z.b);
            if(ll>rr)continue;
            for(int t=0;t<=k&&ll<=rr;t++)
                if(picked[t]&&!pairtest(*picked[t],z,ll,rr))ll=rr+1;
            if(ll>rr)continue;
            trial.pos[k]=z.id+1;
            picked[k+1]=&z;
            add(k+1,ll,rr);
            have=true;
        }
        trial.pos[k]=0;
        picked[k+1]=nullptr;
        // Dropping the last digit is dominated whenever an extension exists.
        if(!have||k+1<digits)add(k+1,a,b);
    }
};
void link(){
    struct Pair { I a,b;int s,t; };
    vector<vector<Pair>> options(n*B*3);
    for(int i=0;i<n;i++)for(int k=0;k<B;k++){
        int id=3*(i*B+k);
        for(const auto& d:graph[i]){
            for(int s:{0,1})for(int t=0;t<B;t++){
                I a=bins[k].a,b=bins[k].b;
                if(intersect(a,b,d,bins[t],bool(s)))options[id].push_back({a,b,s,t});
            }
            id++;
        }
    }
    Work memo;
    stop.push_back(0);
    terms.reserve(min(size_t(25000000),5*tiles.size()+100));
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int e:{0,1})for(int k=0;k<B;k++){
        auto& r=rows[key(i,j,e,k)];
        if(r.first==r.stop)continue;
        const auto v=bins[k];
        int t0=0;
        for(auto& d:graph[i]){
            auto& dest=memo.part[t0++];
            dest.clear();
            for(auto [a,b,s,t]:options[3*(i*B+k)+t0-1]){
                const auto& child=rows[s?key(j,d.next,1-e,t):key(d.next,j,1-e,t)];
                bool rev=!s||e;
                for(int m=child.first;m<child.stop;m++){
                    auto u=tiles[m];
                    auto l=line(rev?D-u.h:u.l,d.p,d.q);
                    auto h=line(rev?D-u.l:u.h,d.u,d.v);
                    dest.push_back({l,h,a,b,m});
                }
            }
        }
        memo.digits=t0;
        memo.trial={};
        check(int(stop.size())==r.first+1,"tile ordering");
        for(int m=r.first;m<r.stop;m++){
            auto p=tiles[m];
            Zone own{line(p.l,0,S),line(p.h,0,S),v.a,v.b,m};
            memo.picked[0]=&own;
            memo.add(0,v.a,v.b);
            stop.push_back(int(terms.size()));
        }
    }
}

// Only a necessary condition for a path that can be extended in both
// directions. Dropping a tile when one direction fails costs one step.
vector<Mask> prune(int turns){
    vector<uint8_t> keep(tiles.size()+1,1),in=keep,out=keep;
    keep[0]=0;
    int alive=0;
    for(int t=0;t<turns;t++){
        fill(in.begin(),in.end(),0);
        fill(out.begin(),out.end(),0);
        for(int h=0;h<int(tiles.size());h++)if(keep[h+1])
            for(int k=stop[h];k<stop[h+1];k++)
                for(int w:terms[k].pos)if(keep[w]){
                    in[w]=1;
                    out[h+1]=1;
                }
        alive=0;
        for(size_t i=1;i<keep.size();i++){
            keep[i]&=in[i]&&out[i];
            alive+=keep[i];
        }
    }
    cout<<"prune "<<turns<<" "<<B<<" "<<tiles.size()<<" "<<terms.size()<<" "<<alive<<endl;
    vector<Mask> mask(rows.size());
    for(size_t j=0;j<rows.size();j++)
        for(int h=rows[j].first;h<rows[j].stop;h++)if(keep[h+1])
            for(int z=tiles[h].l;z<tiles[h].h;z++)mask[j].set(z);
    vector<List>().swap(terms);
    vector<Tile>().swap(tiles);
    vector<int>().swap(stop);
    return mask;
}

void refine(const string& dir,int stride,int width,int turns){
    check(stride==1||stride==2,"stride");
    check(1<=width&&width<=D,"width");
    check(turns>=0&&turns<=50,"rounds");
    auto keep=prune(turns);
    int old=B;
    vector<Ratio> prev;
    prev.swap(bins);
    vector<int> parent;
    for(int j=0;j<old;j++){
        auto r=prev[j];
        if(r.first<0){
            bins.push_back(r);parent.push_back(j);
            continue;
        }
        for(int k=r.first;k<r.stop;k+=stride){
            int m=min(k+stride,r.stop);
            bins.push_back({basecuts[k],basecuts[m],k,m});
            parent.push_back(j);
        }
    }
    B=int(bins.size());
    span=width;
    rows.resize(2*n*n*B);
    read_table(dir,old,keep,parent);
    link();
}
int power(int steps){
    constexpr I A=1<<16,limit=I(1)<<34;
    vector<I> value(tiles.size()+1,A),next=value;
    value[0]=next[0]=0;
    cout<<"geometry "<<B<<" "<<rows.size()<<" "<<tiles.size()<<" "
        <<terms.size()<<endl;
    for(int t=1;t<=steps;t++){
        I high=0,remain=0,peak=0,large=0;
        int ind=0;
        for(const Row& r:rows){
            int i=ind++/B/2/n;
            I cost[3]={};
            for(size_t u=0;u<graph[i].size();u++)cost[u]=graph[i][u].cost;
            for(int h=r.first;h<r.stop;h++){
                I v=0;
                for(int k=stop[h];k<stop[h+1];k++){
                    auto& p=terms[k].pos;
                    v=max(v,cost[0]*value[p[0]]+cost[1]*value[p[1]]+cost[2]*value[p[2]]);
                }
                v=(v+U-1)/U;
                peak=max(peak,v);
                high=max(high,(v*1000000+value[h+1]-1)/value[h+1]);
                large+=v>value[h+1];
                remain+=v>=value[h+1];
                next[h+1]=max(A,(v*1024+1022)/1023);
            }
        }
        cout<<t<<" "<<remain<<" "<<large<<" "<<high<<" "<<peak<<endl;
        if(high<1000000)return 0;
        check(peak<=limit/2,"weight limit");
        value.swap(next);
    }
    return 1;
}
}
int main(int argc,char** argv)try{
    check(argc==9,"usage: cut ranks iterations stride width rounds stride width rounds < parameters");
    int steps=atoi(argv[2]);
    check(1<=steps&&steps<=200,"steps");
    read_problem();
    read_table(argv[1]);
    link();
    for(int k=3;k+2<argc;k+=3)refine(argv[1],atoi(argv[k]),atoi(argv[k+1]),atoi(argv[k+2]));
    check(stop.size()==tiles.size()+1,"length of sums");
    return power(steps);
}catch(const exception& e){
    cerr<<e.what()<<endl;
    return 2;
}
