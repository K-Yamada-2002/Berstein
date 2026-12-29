// Common geometry of one-digit cuts in two ordered continued-fraction arms.
#pragma once
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;

namespace {
using I=int64_t;
using W=__int128;
constexpr I S=I(1)<<32,Q=I(1)<<40,U=I(1)<<24;
constexpr int N=42,T=419,D=208;
void check(bool ok,const char* s){if(!ok)throw runtime_error(s);}

struct Step {int next; I p,q,u,v,x,y,cost;};
struct Ratio {I a,b; int first,stop;};
struct Tile {int l,h;};
struct Row {int first,stop;};
using Mask=bitset<D>;
vector<vector<Step>> graph;
vector<Ratio> bins;
vector<Tile> tiles;
vector<Row> rows;
int n,B,span;
vector<I> basecuts;
int key(int i,int j,int e,int t){return ((i*n+j)*2+e)*B+t;}
int slot[N],level[N];
vector<int> state;

void read_problem(){
    I s,q,u;
    cin>>s>>q>>u>>span>>n;
    check(cin&&s==S&&q==Q&&u==U&&1<=span&&span<=D&&1<=n&&n<=34,"grid");
    graph.resize(n);
    fill_n(slot,N,-1);
    for(int i=0;i<n;i++){
        int m,j,c;
        cin>>j>>c>>m;
        check(cin&&1<=m&&m<=3&&0<=j&&j<34&&slot[j]<0&&(c>=5&&c<=19),"vertex");
        slot[j]=i;
        level[j]=c;
        state.push_back(j);
        graph[i].resize(m);
        for(auto& d:graph[i]){
            cin>>d.next>>d.p>>d.q>>d.u>>d.v>>d.x>>d.y>>d.cost;
            check(cin&&0<=d.next&&d.next<n&&0<=d.p&&d.p<d.q&&d.q<=S&&
                  0<=d.u&&d.u<d.v&&d.v<=S&&d.p<=d.u&&d.q<=d.v&&
                  d.x*50>S&&d.x<=d.y&&d.y<=S&&0<d.cost&&d.cost<=U,"edge bounds");
        }
    }
    int m,k;
    cin>>m>>k;
    check(cin&&m>=0&&m<=100&&k>=1&&k<=72,"ratio partition");
    vector<I> cuts(T+1+m);
    for(auto& t:cuts)cin>>t;
    check(cin&&cuts.front()>=Q/50&&cuts.back()==Q,"end ratios");
    for(size_t i=1;i<cuts.size();i++)check(cuts[i-1]<cuts[i],"ratio order");
    for(const auto& g:graph)for(auto d:g)check(W(d.x)*Q>W(cuts.front())*S,"invariant ratio");
    basecuts.assign(cuts.begin()+m,cuts.end());
    for(int i=0;i<m;i++)bins.push_back({cuts[i],cuts[i+1],-1,-1});
    for(int i=0;i<T;i+=k){
        int j=min(T,i+k);
        bins.push_back({cuts[m+i],cuts[m+j],i,j});
    }
    B=int(bins.size());
    rows.resize(2*n*n*B);
}

// 'bres' lists each promotion from rank r to r+1. All cells entered
// at rank one. For a threshold c>=5 remove all cells promoted at r=c.
vector<Mask> deletions(const string& dir){
    vector<Mask> skip;
    int count;
    cin>>count;
    check(cin&&count>=0&&count<10000,"deletions");
    bool budgets=false;
    for(int j:state)budgets|=level[j]<19;
    if(count||budgets)skip.resize(2*N*N*T);
    for(int k=0;k<count;k++){
        int w,z;
        cin>>w>>z;
        check(cin&&0<=w&&w<2*N*N*T&&0<=z&&z<D,"landing");
        skip[w].set(z);
    }
    check((cin>>ws).eof(),"trailing input");
    if(!budgets)return skip;
    ifstream f(dir+"/bres");
    string line;
    while(getline(f,line)){
        char* e;
        int rank=int(strtol(line.c_str(),&e,10));
        check(5<=rank&&rank<19,"promotion level");

        int w=int(strtol(e,&e,10));
        check(0<=w&&w<2*N*N*T,"rank row");
        int i=w/(2*T)/N,j=w/(2*T)%N;
        if(slot[i]<0||slot[j]<0||min(level[i],level[j])!=rank)continue;
        while(*e){
            char* t=e;
            int a=int(strtol(t,&e,10));
            if(t==e)break;
            t=e;
            int b=int(strtol(t,&e,10));
            check(t!=e&&0<=a&&a<b&&b<=D,"promotion");
            for(int z=a;z<b;z++)skip[w].set(z);
        }
    }
    check(f.eof(),"rank file");
    return skip;
}

vector<Mask> skip;
void read_table(const string& dir,int old=0,const vector<Mask>& keep={},const vector<int>& parent={}){
    if(!old)skip=deletions(dir);
    ifstream f(dir+"/rows");
    string line;
    for(int x=0;x<N;x++)for(int y=0;y<N;y++)for(int e:{0,1}){
        int i=slot[x],j=slot[y];
        array<Mask,T> table{};
        for(int t=0;t<T;t++){
            check(bool(getline(f,line)),"table");
            if(i<0||j<0)continue;
            const char* p=line.c_str();
            while(*p){
                char* end;
                long l=strtol(p,&end,10);
                if(p==end)break;
                p=end;
                long h=strtol(p,&end,10);
                check(p!=end&&0<=l&&l<h&&h<=D,"height intervals");
                p=end;
                for(int z=int(l);z<h;z++)table[t].set(z);
            }
            if(!skip.empty())table[t]&=~skip[(2*(x*N+y)+e)*T+t];
            check(!table[t][0]&&!table[t][D-1],"endpoints");
        }
        if(i<0||j<0)continue;
        for(int k=0;k<B;k++){
            auto b=bins[k];
            Mask good;
            if(b.first>=0){
                good.set();
                for(int h=b.first;h<b.stop;h++)good&=table[h];
            }
            if(old)good|=~keep.at((2*(i*n+j)+e)*old+parent.at(k));
            auto& r=rows[key(i,j,e,k)];
            r.first=int(tiles.size());
            for(int h=0;h<D;){
                if(good[h]){h++;continue;}
                int l=h++;
                while(h<D&&!good[h]&&h-l<span)h++;
                tiles.push_back({l,h});
            }
            r.stop=int(tiles.size());
        }
    }
    check(!getline(f,line)&&f.eof(),"table end");
}
// Clip the possible parent ratio by the child one. If the axes
// exchange order, the child ratio gets inverted.
bool intersect(I& a,I& b,const Step& d,const Ratio& t,bool swap){
    if(swap){
        a=max(a,I((W(d.x)*Q*Q)/(S*W(t.b))));
        b=min(b,I((W(d.y)*Q*Q+W(S)*t.a-1)/(W(S)*t.a)));
    }else{
        a=max(a,I(W(d.x)*t.a/S));
        b=min(b,I((W(d.y)*t.b+S-1)/S));
    }
    return a<=b;
}

}
