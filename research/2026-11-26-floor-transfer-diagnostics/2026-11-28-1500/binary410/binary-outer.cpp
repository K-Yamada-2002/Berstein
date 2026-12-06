#include <bits/stdc++.h>
using namespace std;
using I=long long; using W=__int128_t;
static constexpr I U=I(1)<<48;
struct Box{I l,h;};
struct Mat{I a,b,c,d;int parity,dep;};
struct Rec {Mat x,y;};
Mat step(Mat m,int t){return {m.b,m.a+t*m.b,m.d,m.c+t*m.d,1-m.parity,m.dep+1};}
Box raw(Mat w,int a,int b) {
 auto div=[&](int t){const W n=W(U)*(W(w.a)*t+W(w.b)*1000);const I d=w.c*t+w.d*1000;return pair{I(n/d), I((n+d-1)/d)};};
 auto x=div(a),y=div(b);
 return {min(x.first,y.first),max(x.second,y.second)};
}
int main(int argc,char**argv){
 if(argc!=6) throw runtime_error("need depth, low numerator, high numerator, precision divisor, node cap");
 int dep=stoi(argv[1]);I div=stoll(argv[4]),cap=stoll(argv[5]);assert(dep<=30&&dep>0);
 I goalL=W(stoll(argv[2])-3*div)*U/div,goalH=(W(stoll(argv[3])-3*div)*U+div-1)/div;
 vector<Box> out; vector<Rec> todo; Mat one{1,0,0,1,0,0};todo.push_back({one,one});I n=0;
 while(!todo.empty()){
  if(++n>cap){cerr<<"cap reached: incomplete; no output guarantee"<<endl;return 2;}
  auto [x,y]=todo.back();todo.pop_back();auto a=raw(x,365,733),b=raw(y,365,733);
  if(a.l+b.l>goalH||a.h+b.h<goalL)continue;
  if(x.dep==dep&&y.dep==dep){out.push_back({max(goalL,a.l+b.l),min(goalH,a.h+b.h)});continue;}
  if(out.size()>12000000){cerr<<"output cap: incomplete"<<endl;return 2;}
  if(y.dep==dep||(x.dep<dep&&a.h-a.l>=b.h-b.l)){
    for(int j=1;j<=2;j++)todo.push_back({step(x,j),y});
  }else for(int j=1;j<=2;j++)todo.push_back({x,step(y,j)});
 }
 sort(out.begin(),out.end(),[](Box a,Box b){return tie(a.l,a.h)<tie(b.l,b.h);});
 vector<Box>uni;
 for(auto iv:out){if(!uni.empty()&&uni.back().h>=iv.l)uni.back().h=max(uni.back().h,iv.h);else uni.push_back(iv);}
 cout<<setprecision(16)<<"depth "<<dep<<"; visited "<<n<<"; leaves "<<out.size()<<"; components "<<uni.size()<<"\n";
 for(auto u:uni)cout<<u.l<<' '<<u.h<<' '<<3+u.l/(long double)U<<' '<<3+u.h/(long double)U<<"\n";
}
