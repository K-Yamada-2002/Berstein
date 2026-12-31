// Independent finite n-local SCC branching; unsigned 128-bit exact masks.
#include <bits/stdc++.h>
using namespace std;using U=__uint128_t;using V=uint64_t;
U parse(string s){U x=0;for(char c:s){assert(c>='0'&&c<='9');x=x*10+c-'0';}return x;}
string out(U x){string s;do{s.push_back(char('0'+x%10));x/=10;}while(x);reverse(s.begin(),s.end());return s;}
int count(U x){return __builtin_popcountll((V)x)+__builtin_popcountll((V)(x>>64));}
struct Hash{size_t operator()(U x)const{V a=x,b=x>>64;return a^(b*0x9E3779B97F4A7C15ULL);}};
struct Edge{int a,b;U bit;};vector<Edge> edges;vector<vector<pair<int,U>>> E,R;int N,h;
unordered_map<U,U,Hash> mem;
U close(U x){auto it=mem.find(x);if(it!=mem.end())return it->second;
 auto visit=[&](auto&T){U seen=(U(1)<<h);int todo[128],ct=1;todo[0]=h;for(int i=0;i<ct;i++)for(auto [j,b]:T[todo[i]])if(!(x&b)&&!((seen>>j)&1)){seen|=U(1)<<j;todo[ct++]=j;}return seen;};
 U S=visit(E)&visit(R),y=x;for(auto e:edges)if(!((S>>e.a)&(S>>e.b)&1))y|=e.bit;mem[x]=y;return y;
}
int code(string w){int v=0;for(char d:w)v=3*v+d-'1';return v;}
string word(int x,int l){string s(l,'1');for(int i=l-1;i>=0;i--){s[i]='1'+x%3;x/=3;}return s;}
int main(){int n,k,m;cin>>n>>k>>m;assert(0<k&&k<128);map<string,U> O;for(int j=0;j<k;j++){string s;cin>>s;O[s]=U(1)<<j;}N=1;for(int i=1;i<n;i++)N*=3;assert(N<=128);h=code(string(n-1,'2'));E.resize(N);R.resize(N);
 for(int w=0;w<3*N;w++){string s=word(w,n),t=s;reverse(t.begin(),t.end());U b=0;if(s.find('3')!=string::npos){auto it=O.find(min(s,t));assert(it!=O.end());b=it->second;}int a=code(s.substr(0,n-1)),c=code(s.substr(1));edges.push_back({a,c,b});E[a].push_back({c,b});R[c].push_back({a,b});}
 vector<U>P{0};for(int i=0;i<m;i++){string s;cin>>s;U b=parse(s);assert(b);unordered_set<U,Hash> C;for(auto x:P){if(x&b)C.insert(x);else for(U r=b;r;r&=r-1){U d=r&-r;C.insert(close(x|d));}}vector<U>Q(C.begin(),C.end());sort(Q.begin(),Q.end(),[](U a,U b){int x=count(a),y=count(b);return x==y?a<b:x<y;});P.clear();for(auto x:Q){bool bad=false;for(auto y:P)if((x&y)==y){bad=true;break;}if(!bad)P.push_back(x);}cout<<i<<" "<<P.size()<<"\n";if(i%100==0)cerr<<i<<" "<<P.size()<<" "<<mem.size()<<"\n";}
 sort(P.begin(),P.end());cout<<"FINAL "<<P.size()<<"\n";for(auto x:P)cout<<out(x)<<"\n";
}
