// Exact finite cylinder-net search. Outputs intervals of proximity,
// not a certificate of interval inclusion.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <vector>
#include <stdexcept>
#include <chrono>
using namespace std;
using I=int64_t;using U=uint64_t;using W=unsigned __int128;
constexpr U Q=U(1)<<40, H=U(1)<<60;
void check(bool ok,const char* s){if(!ok)throw runtime_error(s);}
struct Side{array<int,3> next;I l0,l1,h0,h1;};
vector<Side> side;
struct Mat{U a,b,c,d;};
struct Axis{int state;Mat f;string word;I l,h;};
Mat step(Mat f,int k){
 auto a=W(f.a)+W(k)*f.b,b=W(f.c)+W(k)*f.d;
 check(a<UINT64_MAX&&b<UINT64_MAX,"matrix overflow");
 return {f.b,U(a),f.d,U(b)};
}
I eval(Mat f,I t,bool up){
 W p=W(f.a)*t+W(f.b)*Q,q=W(f.c)*t+W(f.d)*Q;
 check(q>0&&p<=q,"bad value");
 W rr;
 if(p <= (~W(0)>>60)-1){
  W n=p*H; if(up) return I(n/q+(n%q!=0));else return I(n/q);
 }
 check(q<=(~W(0)>>1),"long division range");
 U v=0;W rem=p;
 if(rem==q)return I(H);
 for(int i=0;i<60;i++){rem*=2;v*=2;if(rem>=q){rem-=q;v++;}}
 return I(v+(up&&rem!=0));
}
Axis make(int state,Mat f,string w){
 auto s=side[state]; bool odd=w.size()%2;
 I l=eval(f,odd?s.h1:s.l0,false),h=eval(f,odd?s.l0:s.h1,true);
 check(l<=h&&l>=0&&h<I(H),"bad cylinder");
 return {state,f,move(w),l,h};
}
map<I,I> missing, actual_missing;long long visited=0,covered=0,pruned=0;I maxleaf=0,limit;ofstream leaves;
long long maxnodes;int seconds;chrono::steady_clock::time_point t0;
bool expired(){return visited>=maxnodes||chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-t0).count()>=seconds;}
bool useful(I a,I b){
 if(a>=b)return false;
 auto it=missing.upper_bound(a);
 if(it!=missing.begin()){auto p=prev(it);if(p->second>a)return true;}
 return it!=missing.end()&&it->first<b;
}
void erase(map<I,I>& missing,I a,I b){
 auto it=missing.upper_bound(a);if(it!=missing.begin())--it;
 while(it!=missing.end()&&it->first<b){
  auto [l,h]=*it;if(h<=a){++it;continue;}
  it=missing.erase(it);
  if(l<a)missing.emplace(l,a);
  if(h>b){missing.emplace(b,h);break;}
 }
}
void explore(const Axis& x,const Axis& y){
 if(missing.empty())return;
 if((visited++&65535)==0&&expired())throw runtime_error("budget exhausted");
 I l=3*I(H)+x.l+y.l,h=3*I(H)+x.h+y.h;
 if(!useful(l,h)){pruned++;return;}
 if(h-l<=limit){
   maxleaf=max(maxleaf,h-l);covered++;erase(missing,l,h);erase(actual_missing,l,h);
   if(leaves)leaves<<x.word<<" "<<y.word<<" "<<l<<" "<<h<<"\n";
   return;
 }
 bool left=(x.h-x.l>=y.h-y.l);
 const auto& a=left?x:y;
 vector<Axis> cs;
 for(int d=1;d<=3;d++)if(side[a.state].next[d-1]>=0)
   cs.push_back(make(side[a.state].next[d-1],step(a.f,d),a.word+char('0'+d)));
 check(!cs.empty(),"dead word");
 sort(cs.begin(),cs.end(),[](const Axis&a,const Axis&b){return a.l<b.l;});
 for(auto& p:cs){if(left)explore(p,y);else explore(x,p);if(missing.empty())break;}
}
I scaled(string s,bool up){
 auto i=s.find('.');string frac=i==string::npos?"":s.substr(i+1),whole=i==string::npos?s:s.substr(0,i);
 U p=stoull(whole),q=1;for(char c:frac){p=p*10+(c-'0');q*=10;}
 W a=W(p)*H;return I(a/q+(up&&a%q));
}
int main(int argc,char**argv)try{
 check(argc==11,"chart leftState leftWord rightState rightWord lo hi epsilon maxnodes seconds");
 ifstream f(argv[1]);int n,w,d,t;U q;f>>n>>w>>d>>t>>q;
 check(q==Q,"chart unit");side.resize(n);for(auto&s:side){I a,b;f>>s.next[0]>>s.next[1]>>s.next[2]>>a>>b>>s.l0>>s.l1>>s.h0>>s.h1;check(f&&0<s.l0&&s.l0<=s.l1&&s.l1<s.h0&&s.h0<=s.h1&&s.h1<I(Q),"bad state");}
 auto axis=[&](int s,string w){Mat f{1,0,0,1};for(char d:w)f=step(f,d-'0');return make(s,f,w);};
 auto x=axis(stoi(argv[2]),argv[3]),y=axis(stoi(argv[4]),argv[5]);
 I lo=scaled(argv[6],false),hi=scaled(argv[7],true);limit=scaled(argv[8],false);
 maxnodes=stoll(argv[9]);seconds=stoi(argv[10]);
 check(lo<hi&&limit>0,"bounds");
 actual_missing[lo]=hi;
 if (auto p=getenv("TARGETS")) {
   ifstream f(p); I a,b,previous=lo;
   while(f>>a>>b){check(lo<=a&&a<b&&b<=hi&&previous<=a,"bad target union");missing[a]=b;previous=b;}
   check(f.eof()&&!missing.empty(),"target input");
 } else missing[lo]=hi;
 t0=chrono::steady_clock::now();
 if(auto p=getenv("LEAVES"))leaves.open(p);
 bool complete=true;try{explore(x,y);}catch(const runtime_error&e){if(string(e.what())!="budget exhausted")throw;complete=false;}
 if(leaves){leaves.close();check(bool(leaves),"leaf output");}
 I remain=0,biggest=0;for(auto [l,h]:actual_missing){remain+=h-l;biggest=max(biggest,h-l);}
 cout<<"complete "<<complete<<" covered "<<missing.empty()<<" visited "<<visited<<" leaves "<<covered<<" pruned "<<pruned<<" maxleaf "<<maxleaf<<" limit "<<limit<<" targeted_remaining "<<missing.size()<<" remaining "<<actual_missing.size()<<" total_missing_ticks "<<remain<<" max_missing_ticks "<<biggest<<" elapsed "<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<endl;
 for(auto [l,h]:actual_missing){cout<<l<<" "<<h<<"\n";}
 return complete?(actual_missing.empty()?0:2):3;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
