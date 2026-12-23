// Independent trace replay: raw forbidden-prefix automaton, greedy extrema,
// backward continued-fraction evaluation, exact integer long division.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
#include <stdexcept>
#include <chrono>
#include <queue>
#include <sstream>
using namespace std;
using I=int64_t;using U=uint64_t;using W=unsigned __int128;
constexpr U Q=U(1)<<40,H=U(1)<<60;
void check(bool ok,const char* s){if(!ok)throw runtime_error(s);}
I scaled_div(W p,W q,int bits,bool upper){
 check(q>0&&p<=q&&q<=(~W(0)>>1),"bad fraction");
 if(p==q)return I(U(1)<<bits);
 U out=0;
 for(int k=0;k<bits;k++){p*=2;out*=2;if(p>=q){p-=q;out++;}}
 return I(out+(upper&&p!=0));
}
I cf_eval(const string& w,W p,W q,int bits,bool upper){
 for(auto it=w.rbegin();it!=w.rend();++it){int d=*it-'0';check(1<=d&&d<=3&&q<=(~W(0)-p)/d,"CF overflow");W z=d*q+p;p=q;q=z;}
 return scaled_div(p,q,bits,upper);
}
bool suffix(const string& w,const string& s){return w.size()>=s.size()&&w.compare(w.size()-s.size(),s.size(),s)==0;}
struct Raw {
 vector<string> bans,states;vector<array<int,3>> edges;vector<bool> live;
 Raw(string input){
   string s;istringstream f(input);while(f>>s)bans.push_back(s);
   set<string> prefixes{""};for(auto w:bans)for(size_t i=1;i<w.size();i++)prefixes.insert(w.substr(0,i));
   states.assign(prefixes.begin(),prefixes.end());edges.resize(states.size());
   for(size_t i=0;i<states.size();i++)for(int d=1;d<=3;d++){
     string w=states[i]+char('0'+d);int nxt=-1;
     if(none_of(bans.begin(),bans.end(),[&](auto s){return suffix(w,s);})){
       nxt=0;for(int j=0;j<int(states.size());j++)if(states[j].size()>states[nxt].size()&&suffix(w,states[j]))nxt=j;
     }
     edges[i][d-1]=nxt;
   }
   live.assign(states.size(),true);
   bool change=true;while(change){change=false;for(int i=0;i<int(states.size());i++)if(live[i]&&none_of(edges[i].begin(),edges[i].end(),[&](int j){return j>=0&&live[j];})){live[i]=false;change=true;}}
   for(auto& edge:edges)for(int& j:edge)if(j>=0&&!live[j])j=-1;
 }
 int scan(string w)const{int i=0;for(char c:w){if(c<'1'||c>'3'||i<0)return -1;i=edges[i][c-'1'];}return i;}
 string greedy(int i,bool low)const{
   string w;for(int j=0;j<56;j++){bool mx=low^(j%2);int d=mx?3:1,delta=mx?-1:1;while(d>=1&&d<=3&&edges[i][d-1]<0)d+=delta;check(d>=1&&d<=3,"dead greedy state");w+=char('0'+d);i=edges[i][d-1];}return w;
 }
};
struct Side{array<int,3> next;I l0,l1,h0,h1;};
vector<Side> side;
set<pair<int,int>> seen;
void semantic_pair(int i,int r,const Raw& raw){
 if(!seen.emplace(i,r).second)return;
 check(i>=0&&r>=0,"bad chart root");
 for(int d=0;d<3;d++){
   int u=side[i].next[d],v=raw.edges[r][d];
   check((u<0)==(v<0),"language transition mismatch");
   if(u>=0)semantic_pair(u,v,raw);
 }
 for(bool low:{false,true}){
   string w=raw.greedy(r,low);I l=min(cf_eval(w,0,1,40,false),cf_eval(w,1,1,40,false));
   I h=max(cf_eval(w,0,1,40,true),cf_eval(w,1,1,40,true));
   auto s=side[i];check((low?s.l0:s.h0)<=l&&h<=(low?s.l1:s.h1),"endpoint independently not enclosed");
 }
}
pair<I,I> hull(const string& w,int i,const string& root){
 check(w.starts_with(root),"wrong rooted prefix");
 for(size_t j=root.size();j<w.size();j++){check(w[j]>='1'&&w[j]<='3'&&i>=0,"bad digit");i=side[i].next[w[j]-'1'];}
 check(i>=0,"illegal leaf");auto s=side[i];bool odd=w.size()%2;
 return {cf_eval(w,odd?s.h1:s.l0,Q,60,false),cf_eval(w,odd?s.l0:s.h1,Q,60,true)};
}
I scaled(string s,bool up){
 auto i=s.find('.');string frac=i==string::npos?"":s.substr(i+1),whole=i==string::npos?s:s.substr(0,i);
 U p=stoull(whole),q=1;for(char c:frac){p=p*10+(c-'0');q*=10;}
 W a=W(p)*H;return I(a/q+(up&&a%q));
}
int main(int argc,char**argv)try{
 check(argc==11||argc==12,"chart raw_bans lState lRoot rState rRoot lo hi epsilon trace [gaplist]");
 ifstream f(argv[1]);int n,w,d,t;U q;f>>n>>w>>d>>t>>q;
 check(q==Q,"chart unit");side.resize(n);for(auto&s:side){I a,b;f>>s.next[0]>>s.next[1]>>s.next[2]>>a>>b>>s.l0>>s.l1>>s.h0>>s.h1;check(bool(f),"chart parse");}
 Raw raw(argv[2]);int li=stoi(argv[3]),ri=stoi(argv[5]);string lr=argv[4],rr=argv[6];semantic_pair(li,raw.scan(lr),raw);semantic_pair(ri,raw.scan(rr),raw);
 I lo=scaled(argv[7],false),hi=scaled(argv[8],true),eps=scaled(argv[9],false);
 ifstream trace(argv[10]);check(bool(trace),"trace open");
 vector<pair<I,I>> intervals;string a,b;I l,h;I maxspan=0;
 auto start=chrono::steady_clock::now();
 while(trace>>a>>b>>l>>h){
   auto x=hull(a,li,lr),y=hull(b,ri,rr);
   check(l==3*I(H)+x.first+y.first&&h==3*I(H)+x.second+y.second,"leaf arithmetic mismatch");
   check(0<=h-l&&h-l<=eps,"leaf too wide");maxspan=max(maxspan,h-l);
   intervals.emplace_back(l,h);
 }
 check(trace.eof()&&!intervals.empty(),"trace parse");
 sort(intervals.begin(),intervals.end());I front=lo;vector<pair<I,I>> gaps;
 for(auto [l,h]:intervals){
   if(h<=lo||l>=hi)continue; l=max(l,lo);h=min(h,hi);
   if(l>front)gaps.emplace_back(front,l);
   front=max(front,h);if(front>=hi)break;
 }
 if(front<hi)gaps.emplace_back(front,hi);
 if(argc==11)check(gaps.empty(),"coverage gap");
 else{ifstream g(argv[11]);vector<pair<I,I>> expected;I l,h;while(g>>l>>h)expected.emplace_back(l,h);
   check(g.eof()&&gaps==expected,"gap complement mismatch");
   cout<<"replayed complement "<<gaps.size()<<endl;}

 cout<<"raw states "<<raw.states.size()<<" checked chart-state pairs "<<seen.size()<<" leaves "<<intervals.size()<<" maxspan "<<maxspan<<" limit "<<eps<<" cover "<<front<<" elapsed "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
