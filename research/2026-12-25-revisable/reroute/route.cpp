// Every blocked donation is covered by unblocked alternatives.
#include "routes.hpp"
int pass_number, isrc, jsrc;

struct Alarm {int id,z,side,n;};
vector<vector<Alarm>> all;

map<array<int,4>,Row> cache;
const Row& escape_row(int id,int bin,const Axis& x,const Axis& y) {
    auto ix=&x-tree[isrc].data(),iy=&y-tree[jsrc].data();
    auto a=P[isrc][ix],b=P[jsrc][iy];
    static const Row blank;
    if(max(a.follow,b.follow)>=pass_number)return blank;
    int cost=max(a.charge,b.charge);
    int level=cost?pass_number-cost:19;
    if(level<=0)return blank;
    int tx=tails[isrc][ix],ty=tails[jsrc][iy];
    if(bin>=0)swap(tx,ty);
    bool danger=false;
    for(auto [i,z,d,t]:all[id])if((d?ty:tx)>=t){danger=true;break;}
    if(!danger){
       if(level>=19||complete[id]<=level)return table[id];
       tx=ty=0;
    }
    auto it=cache.try_emplace(array<int,4>{id,level,tx,ty});
    Row &ret=it.first->second;
    if(!it.second)return ret;
    for(auto [l,h]:table[id])for(int z=l;z<h;z++){
       if(R[id][z]>level)continue;
       bool ok=true;
       for(auto [i,u,d,t]:all[id])if(u==z&&(d?ty:tx)>=t){ok=false;break;}
       if(!ok)continue;
       if(ret.empty()||ret.back().b<z)ret.push_back({z,z+1});
       else ret.back().b=z+1;
    }
    return ret;
}
#include "replace.hpp"
constexpr int lolev=5;
// Enumerate every inverse image of the flagged atom by an old hand.
bool back(Alarm s){
    auto [id,z,h,n]=s;
    int p=id/W,i=p/2/N,j=p/2%N,sg=p%2,k=id%W-W,cj=R[id][z];
    Int l=cut(k*T),r=cut((k+1)*T);
    check(cj>5,"only known ranks may be blocked");
    for(int a=n+1;a<=8;++a)for(auto A:into[h?j:i][a]){
        if(A.tail<n)continue;
        for(int b=0;b<=8-a;b++)for(auto B:into[h?i:j][b]){
           ++pairc;
           // Use both choices for which of the arms was longer.
           for(int sw=0;sw<2;sw++){
             Path x=(sw==h?A:B),y=(sw==h?B:A);
             Range w=x.width(),t=y.width();
             // Bounds on Q times the parent ratio, before division.
             Wide min0=sw?Wide(Q)*Q*w.lo:Wide(l)*w.lo;
             Wide den0=sw?Wide(r)*t.hi:t.hi;
             Wide max0=sw?Wide(Q)*Q*w.hi:Wide(r)*w.hi;
             Wide den1=sw?Wide(l)*t.lo:t.lo;
             if(min0>Wide(Q)*den0||max0<Wide(cuts[0])*den1)continue;
             int start=0,end=W;
             while(start<end){
                int m=(start+end)/2;
                if(Wide(cuts[(m+1)*T])*den0<min0)start=m+1;
                else end=m;
             }
             ++invs;
             auto ax=x.start(),ay=y.start();
             int cost=max(ax.charge,ay.charge);
             int m=min(8,a+b);
             bool mon=digit(x.src)||digit(y.src);
             // The old proof used depth <= min(8,rank+3).
             // For an unknown low rank we impose the most restrictive case.
             int low=max({ax.follow+1,ay.follow+1,m-3,cost?cj+cost:1});
             if(low>19)continue;
             int parity=sg^((a+b)&1);
             bool flip=(x.length()%2)^(sg&&sw);
             int zz=flip?D-1-z:z;
             isrc=x.src;jsrc=y.src;
             for(int u=start;u<W&&Wide(cuts[u*T])*den1<=max0;u++){
                int pg=(isrc*N+jsrc)*2+parity;
                int pid=pg*W+u;
                int k0=u-W;
                if(table[pid].empty())continue;
                ++total;
                int minlev=mon?low:20;
                int maxlev=mon?complete[pid]:20;
                for(int rank=minlev;rank<=maxlev;rank++){
                   if(mon&&rank<lolev&&rank!=low)continue;
                   pass_number=rank;
                   depth=8;
                   Query q{isrc,jsrc,parity,{{0,S},{0,S},{k0*T,(k0+1)*T}},0,0,{}};
                   if(!mon){
                      for(auto [l0,h0]:table[pid])q.need.push_back({l0*Q,h0*Q});
                   }else{
                      for(auto [l0,h0]:table[pid])for(int u0=l0;u0<h0;u0++){
                          if((R[pid][u0]==lolev && rank==low && low<=lolev)||(R[pid][u0]==rank && rank>lolev)){
                             if(q.need.empty()||q.need.back().hi<u0*Q)q.need.push_back({u0*Q,(u0+1)*Q});
                             else q.need.back().hi=(u0+1)*Q;
                          }
                      }
                   }
                   if(q.need.empty())continue;
                   ++requests;
                   Test test{x,y,sw?-1-k:k,zz};
                   if(!test.solve(std::move(q)))return false;
                }
             }
           }
        }
    }
    return true;
}

int main(int argc,char**argv) try {
    check(argc==4,"route chart rows residuals < constraints");
    prep(argv[1],argv[2],argv[3]);
    all.resize(table.size());
    int id,z,h,n,flags=0;
    while(!(cin>>ws).eof()){
        check(bool(cin>>id>>z>>h>>n) && 0<=id && id<int(table.size()) &&
              0<=z && z<D && 0<=h && h<2 && 1<=n && n<=7,"flag");
        all[id].push_back({id,z,h,n});
        ++flags;
    }
    for(const auto& v:all)for(auto a:v) {
        if(!back(a)){
            cerr<<"failed at "<<a.id<<" "<<a.z<<" "<<a.side<<" "<<a.n<<"\n";
            throw runtime_error("unverified substitution");
        }
    }
    cout<<"{\"flags\":"<<flags<<",\"pairs\":"<<pairc
        <<",\"ratios\":"<<invs<<",\"bins\":"<<total<<",\"requests\":"<<requests
        <<",\"boxes\":"<<boxes<<",\"visits\":"<<work<<"}\n";
} catch(const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
