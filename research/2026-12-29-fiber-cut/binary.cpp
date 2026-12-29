// Eliminate binary words with both a long past and a long future.
#include "chart.hpp"
namespace {
// The child coordinate x is in units of 1/D. Its parent coordinate
// is a weighted mean of the position inside the first arm and x.
int bound(int x,I p,I q,I a,I b,bool upper){
    W f=W(p)*(D-x)+W(q)*x;
    I m=(f<W(S)*x)==upper?b:a;
    W d=W(S)*(Q+m),v=f*Q+W(S)*m*x;
    check(0<=x&&x<=D&&0<=v&&v<=D*d,"height bound");
    return upper ? min(D,int(v/d)+1) : max(0,int((v-1)/d));
}

struct Zone {int first,second,stop;};
struct Label {int i,j,e,k;};
vector<Zone> nexts;
vector<int> edges;
vector<Label> label;

void link(){
    check(span==1,"unit heights");
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int e:{0,1})for(int k=0;k<B;k++){
        auto r=rows[key(i,j,e,k)];
        check(r.first==int(nexts.size())&&graph[i].size()==2,"row order");
        array<vector<int>,D> hit;
        nexts.resize(r.stop);
        label.resize(r.stop,{state[i],state[j],e,k});
        for(int digit=0;digit<2;digit++){
            // For the first digit hold temporary lists until both have been generated.
            const auto& d=graph[i][digit];
            for(int s:{0,1})for(int t=0;t<B;t++){
                I a=bins[k].a,b=bins[k].b;
                if(!intersect(a,b,d,bins[t],bool(s)))continue;
                auto child=rows[s?key(j,d.next,1-e,t):key(d.next,j,1-e,t)];
                bool rev=!s||e;
                for(int m=child.first;m<child.stop;m++){
                    auto u=tiles[m];
                    int l=bound(rev?D-u.h:u.l,d.p,d.q,a,b,false);
                    int h=bound(rev?D-u.l:u.h,d.u,d.v,a,b,true);
                    check(l<h,"nonempty image");
                    for(int z=l;z<h;z++)hit[z].push_back(m);
                }
            }
            if(!digit)for(int h=r.first;h<r.stop;h++)
                nexts[h].second=int(hit[tiles[h].l].size());
        }
        for(int h=r.first;h<r.stop;h++){
            auto& out=nexts[h];
            out.first=int(edges.size());
            out.second+=out.first;
            auto& v=hit[tiles[h].l];
            edges.insert(edges.end(),v.begin(),v.end());
            check(edges.size()<30000000,"edge bound");
            out.stop=int(edges.size());
        }
    }
}

int solve(){
    vector<uint8_t> keep(tiles.size(),1),front=keep,back=keep;
    cout<<"geometry "<<B<<" "<<rows.size()<<" "<<tiles.size()<<" "<<edges.size()<<endl;
    for(int turn=0;turn<=100;turn++){
        int count=0,both=0,unusual=0;
        fill(back.begin(),back.end(),0);
        for(size_t i=0;i<tiles.size();i++)if(keep[i]){
            auto x=label[i];
            auto z=nexts[i];
            bool one=false,two=false;
            for(int k=z.first;k<z.stop;k++)if(keep[edges[k]]){
                back[edges[k]]=1;
                if(k<z.second)one=true;
                else two=true;
            }
            // Check a stronger condition than just the absence of branching.
            front[i]=one||two;
            count++;
            both+=one&&two;
            unusual+=!((x.i==5||x.i==7)&&(x.j==5||x.j==7)&&
                       x.e==(x.i!=x.j)&&one==(x.i==5)&&two==(x.i==7));
        }
        cout<<turn<<" "<<count<<" "<<both<<" "<<unusual<<endl;
        if(!unusual)return 0;
        for(size_t i=0;i<tiles.size();i++)keep[i]&=front[i]&&back[i];
    }
    return 1;
}
}
int main(int argc,char** argv)try{
    check(argc==2,"usage: binary ranks < parameters");
    read_problem();
    read_table(argv[1]);
    link();
    return solve();
}catch(const exception& e){
    cerr<<e.what()<<endl;
    return 2;
}
