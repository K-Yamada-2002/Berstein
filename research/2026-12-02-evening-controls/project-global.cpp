#include <array>
#include <algorithm>
#include <chrono>
#include <cmath>
#include <functional>
#include <iomanip>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using Real=long double;
using std::string;
struct Edge {long long a=1,b=0,c=0,d=1;int q=0,n=0;string word;};
int main(int argc,char**argv){
 if(argc!=9)return 2;
 std::vector<string> bans;string bs=argv[1];for(size_t i=0,j;i<bs.size();i=j+1){j=bs.find(',',i);if(j==string::npos)j=bs.size();bans.push_back(bs.substr(i,j-i));}
 std::map<string,int> state={{"",0}};
 for(auto w:bans)for(size_t i=1;i<w.size();i++)state.emplace(w.substr(0,i),0);
 size_t maxlen=0;for(auto w:bans)maxlen=std::max(maxlen,w.size());
 int m=0;for(auto& [w,k]:state)k=m++;
 std::vector<std::array<int,4>> t(m);
 for(auto [w,k]:state)for(int d=1;d<=3;d++){
  string v=w+char('0'+d);
  auto finish=[&](const string& u){return v.size()>=u.size()&&v.substr(v.size()-u.size())==u;};
  bool ok=true;for(auto u:bans)ok&=!finish(u);
  t[k][d]=-1;if(!ok)continue;
  while(!state.count(v))v=v.substr(1);
  t[k][d]=state.at(v);
 }
 std::vector<unsigned char> live(m,1);
 for(const auto& [w,k]:state)for(const auto& b:bans)if(w.find(b)!=string::npos) live[k]=0;
 for(bool more=true;more;){
  more=false;
  for(int k=0;k<m;k++)if(live[k]){
   bool ok=false;for(int d=1;d<=3;d++)if(t[k][d]>=0&&live[t[k][d]])ok=true;
   if(!ok){live[k]=0;more=true;}
  }
 }
 for(int k=0;k<m;k++)for(int d=1;d<=3;d++)if(t[k][d]>=0&&!live[t[k][d]])t[k][d]=-1;
 std::vector<std::array<Real,2>> e(m);
 for(int k=0;k<m;k++)if(live[k])for(int p=0;p<2;p++){
  int q=k; std::vector<int> w; for(int i=0;i<50;i++){
   int d=(p^(i%2))?1:3,di=(d==1)?1:-1;
   while(d>=1&&d<=3&&t[q][d]<0)d+=di;
   if(d==0||d==4) return 3;
   q=t[q][d];w.push_back(d);
  }
  Real x=0.5L;for(auto it=w.rbegin();it!=w.rend();it++)x=1/(x+*it);
  e[k][p]=x;
 }
 auto app=[&](Edge x,int v){auto y=x;int q=t[x.q][v];return Edge{x.b,x.a+x.b*v,x.d,x.c+x.d*v,q,x.n+1,x.word.size()<maxlen?x.word+char('0'+v):x.word};};
 auto seed=[&](string w){Edge x;for(char v:w){x=app(x,v-'0');if(x.q<0)throw 1;}return x;};
 auto bound=[&](Edge x){auto F=[&](Real y){return (x.a*y+x.b)/(x.c*y+x.d);};Real s=F(e[x.q][0]),u=F(e[x.q][1]);return std::pair<Real,Real>{std::min(s,u)-2e-17L,std::max(s,u)+2e-17L};};
 Real lo=std::stold(argv[4]),hi=std::stold(argv[5]),eps=std::stold(argv[6]);int lim=std::stoi(argv[7]);long long cap=std::stoll(argv[8]),visit=0;
 std::map<Real,Real> out;
 auto covered=[&](Real l,Real h){auto it=out.upper_bound(l);return it!=out.begin()&&std::prev(it)->second>=h;};
 auto push=[&](Real l,Real h){
    auto it=out.lower_bound(l);
    if(it!=out.begin()&&std::prev(it)->second>=l)it=std::prev(it);
    while(it!=out.end()&&it->first<=h){
       l=std::min(l,it->first);h=std::max(h,it->second);it=out.erase(it);
    }
    out.emplace_hint(it,l,h);
 };
 auto a=seed(argv[2]),b=seed(argv[3]);
 auto walk=[&](auto&&self,Edge x,Edge y,std::pair<Real,Real> A,std::pair<Real,Real>B)->void {
  if(++visit>cap)return;
  Real l=3+A.first+B.first,h=3+A.second+B.second;
  if(l>hi||h<lo||covered(std::max(lo,l),std::min(hi,h)))return;
  if(x.n<(int)maxlen||y.n<(int)maxlen){
   string core=x.word;std::reverse(core.begin(),core.end());core+='3';core+=y.word;
   for(const auto& w:bans)if(core.find(w)!=string::npos)return;
  }
  Real wa=A.second-A.first,wb=B.second-B.first;
  if(h-l<=eps||(x.n>=lim&&y.n>=lim)){push(std::max(lo,l),std::min(hi,h));return;}
  bool left=(wa>=wb&&x.n<lim)||y.n>=lim;
  for(int d=1;d<=3;d++){
   if(left&&t[x.q][d]>=0){auto z=app(x,d);self(self,z,y,bound(z),B);}
   if(!left&&t[y.q][d]>=0){auto z=app(y,d);self(self,x,z,A,bound(z));}
  }
 };
 walk(walk,a,b,bound(a),bound(b));if(visit>cap){std::cerr<<"CAP "<<visit<<" "<<out.size()<<"\n";return 3;}

 std::vector<std::array<Real,3>> gaps;auto u=lo;
 for(auto [l,h]:out){if(l>u)gaps.push_back({l-u,u,l});u=std::max(u,h);}if(u<hi)gaps.push_back({hi-u,u,hi});
 std::sort(gaps.rbegin(),gaps.rend());
 std::cout<<"visited "<<visit<<" leaves "<<out.size()<<" gaps "<<gaps.size()<<"\n"<<std::setprecision(20);
 for(size_t i=0;i<std::min(gaps.size(),size_t(25));i++)std::cout<<gaps[i][0]<<" "<<gaps[i][1]<<" "<<gaps[i][2]<<"\n";
}
