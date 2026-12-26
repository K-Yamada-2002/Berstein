// Exact outward finite physical-root cover. No chart shape assumptions.
// Method independently enumerates suffix-valid finite continuants and sweeps all
// dyadic pair hulls intersecting the supplied inward target band.
#include <bits/stdc++.h>
using namespace std; using I=long long;using X=__int128_t;
const I Q=1LL<<60;
struct V{I l,h;};
struct M{I p,a,q,b;};
M append(M m,int d){return {d*m.p+m.a,m.p,d*m.q+m.b,m.q};}
V box(M m){
 // Exact endpoints at remaining tail 1/4 and 4/5.
 X a=(X(4)*m.p+m.a)*Q,b=X(4)*m.q+m.b;
 X c=(X(5)*m.p+4*m.a)*Q,d=X(5)*m.q+4*m.b;
 I l=min(I(a/b),I(c/d)),h=max(I((a+b-1)/b),I((c+d-1)/d));return {l,h};
}
vector<string>B;
int L;
vector<array<int,3>> E;vector<string>S;
bool legal(string v){for(auto b:B)if(v.size()>=b.size()&&v.compare(v.size()-b.size(),b.size(),b)==0)return false;return true;}
map<string,int> id;
int reg(string w){
 auto q=id.find(w);if(q!=id.end())return q->second;
 int i=S.size();S.push_back(w);id[w]=i;E.push_back({-1,-1,-1});return i;
}
void build(){
 reg("");
 for(int i=0;i<(int)S.size();i++){
  string w=S[i];
  for(int d=1;d<=3;d++){
   string t=w+char('0'+d);if(!legal(t))continue;
   if((int)t.size()>L)t=t.substr(t.size()-L);
   int j=reg(t);E[i][d-1]=j;
  }
 }
}
void trim_future(){
 vector<int> live(S.size(),1);bool changed=true;
 while(changed){changed=false;for(int i=0;i<(int)S.size();i++)if(live[i]){
   bool ok=false;for(int j:E[i])if(j>=0&&live[j])ok=true;
   if(!ok){live[i]=0;changed=true;}
 }}
 for(auto &row:E)for(int &j:row)if(j>=0&&!live[j])j=-1;
 cerr<<"live states "<<count(live.begin(),live.end(),1)<<"/"<<S.size()<<endl;
}
void dfs(int s,M m,int n,vector<V>&out){
 if(!n){out.push_back(box(m));return;}
 for(int d=1;d<=3;d++){int t=E[s][d-1];if(t>=0)dfs(t,append(m,d),n-1,out);}
}
map<pair<string,int>,vector<V>> cache;
const vector<V>&make(string w,int n){
 auto k=make_pair(w,n);auto it=cache.find(k);if(it!=cache.end())return it->second;
 I s=0;M m{0,1,1,0};for(char x:w){int d=x-'0';s=E[s][d-1];if(s<0)throw runtime_error("illegal root");m=append(m,d);}
 vector<V> v;dfs(s,m,n,v);
 sort(v.begin(),v.end(),[](V a,V b){return tie(a.l,a.h)<tie(b.l,b.h);});
 for(int i=1;i<(int)v.size();i++)if(v[i].l<v[i-1].h)throw runtime_error("unexpected overlapping rounded hulls");
 return cache.emplace(k,move(v)).first->second;
}
I parse(const string&s,bool up){
 X n=0,d=1;bool dec=false;for(char c:s){if(c=='.'){dec=true;continue;}if(c<'0'||c>'9')throw runtime_error("decimal");n=n*10+c-'0';if(dec)d*=10;}
 // Avoid overflow with long decimal by keeping only 18 fractional digits.
 // Input is first truncated/rounded outward in Python to exact 16-place inward target.
 if(d>X(1000000000000000000LL))throw runtime_error("precision");
 X t=n*Q;return I((t+(up?d-1:0))/d);
}
int main(int argc,char**argv)try{
 if(argc!=3)throw runtime_error("bans file, continuation depth");ifstream f(argv[1]);string b;while(f>>b){B.push_back(b);L=max(L,int(b.size()-1));}
 if(!B.size())throw runtime_error("no bans");build();trim_future();int depth=stoi(argv[2]);
 int ix;string w,v,lo,hi;while(cin>>ix>>w>>v>>lo>>hi){
  auto t0=chrono::steady_clock::now();I a=parse(lo,true),z=parse(hi,false);if(a>=z)throw runtime_error("empty target");a-=3*Q;z-=3*Q;
  auto&U=make(w,depth);auto&V0=make(v,depth);
  vector<V>sum;
  for(V u:U){
   auto low=lower_bound(V0.begin(),V0.end(),a-u.h,[](V x,I k){return x.h<k;});
   auto high=upper_bound(low,V0.end(),z-u.l,[](I k,V x){return k<x.l;});
   for(auto it=low;it!=high;++it){I l=max(a,u.l+it->l),h=min(z,u.h+it->h);if(l<=h)sum.push_back({l,h});}
  }
  sort(sum.begin(),sum.end(),[](V x,V y){return tie(x.l,x.h)<tie(y.l,y.h);});
  I front=a,maxgap=0,gl=a,gh=a,unionlen=0;int gaps=0;
  for(V t:sum){if(t.h<=front)continue;if(t.l>front){I gap=t.l-front;gaps++;if(gap>maxgap){maxgap=gap;gl=front;gh=t.l;}}
    unionlen+=t.h-max(front,t.l);front=t.h;
  }
  if(front<z){I gap=z-front;gaps++;if(gap>maxgap){maxgap=gap;gl=front;gh=z;}}
  // Count overlapping finite outer cylinder pairs on positive-length segments.
  // This is an exact finite statistic, not an inner approximation.
  vector<pair<I,int>> ev;ev.reserve(2*sum.size()+2);ev.push_back({a,0});ev.push_back({z,0});
  for(V t:sum)if(t.l<t.h){ev.push_back({t.l,1});ev.push_back({t.h,-1});}
  sort(ev.begin(),ev.end());
  I past=a,cover=0;int mn=INT_MAX,mx=0;X weighted=0;map<int,I> hist;
  for(size_t i=0;i<ev.size();){I x=ev[i].first;
   if(x>past){I len=x-past;mn=min(mn,(int)cover);mx=max(mx,(int)cover);weighted+=X(cover)*len;hist[(int)cover]+=len;}
   int delta=0;while(i<ev.size()&&ev[i].first==x)delta+=ev[i++].second;cover+=delta;past=x;
  }
  if(cover!=0||past!=z)throw runtime_error("event sweep");
  I cum=0;int p1=0,p10=0;bool found1=false;
  for(auto [n,len]:hist){cum+=len;if(!found1&&cum>=((z-a)+99)/100){p1=n;found1=true;}if(cum>=((z-a)+9)/10){p10=n;break;}}

  cout<<"{\"id\":"<<ix<<",\"depth\":"<<depth<<",\"cylinders\":["<<U.size()<<","<<V0.size()<<"],\"pairs\":"<<sum.size()<<",\"target\":["<<a+3*Q<<","<<z+3*Q<<"],\"union_width\":"<<unionlen<<",\"gaps\":"<<gaps<<",\"largest_gap\":["<<gl+3*Q<<","<<gh+3*Q<<"],\"gap_width\":"<<maxgap<<",\"min_overlap\":"<<mn<<",\"p01_overlap\":"<<p1<<",\"p10_overlap\":"<<p10<<",\"max_overlap\":"<<mx<<",\"mean_overlap\":"<<(double)(static_cast<long double>(weighted)/(z-a))<<",\"seconds\":"<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<"}"<<endl;
 }
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
