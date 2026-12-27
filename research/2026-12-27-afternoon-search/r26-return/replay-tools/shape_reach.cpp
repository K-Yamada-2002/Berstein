// Root-specific finite outer reachability of the continued-fraction
// denominator shape q, with exact interval arithmetic. The finite support
// is an invariant union of closed cells, not an estimate of the limit set.
#include <bits/stdc++.h>
using namespace std;using I=long long;using Z=__int128_t;
const I Q=1LL<<40; struct State{array<int,3> next;I lo,hi;vector<int>zero;};
void ck(bool b,const char*s){if(!b)throw runtime_error(s);}
struct Rat{Z a,b;};
int main(int argc,char**argv)try{
 ck(argc==6,"chart seeds(seed-state numerator denominator lines) fine coarse out-prefix");
 ifstream f(argv[1]);int N,W,D,T;I q;f>>N>>W>>D>>T>>q;ck(f&&q==Q&&N>0&&N<=100,"chart header");vector<State>st(N);
 for(auto&s:st){for(int&j:s.next){f>>j;ck(f&&-1<=j&&j<N,"next");}I m1,m2,M1,M2;f>>s.lo>>s.hi>>m1>>m2>>M1>>M2;ck(f&&0<=s.lo&&s.lo<s.hi&&s.hi<=Q,"shape hull");}
 I prev=0;for(int k=0;k<=W*T;k++){I x;f>>x;ck(f&&prev<x&&x<=Q,"ratio");prev=x;}ck(prev==Q,"last ratio");
 for(int rounds=0;!(f>>ws).eof();rounds++){ck(rounds<2,"zero rows");for(int i=0;i<N;i++){int j;f>>j;ck(f&&-1<=j&&j<N,"zero");if(j>=0)st[i].zero.push_back(j);}}
 int F=stoi(argv[3]),S=stoi(argv[4]);ck(F>=S&&S>=1&&F%S==0&&F<=262144,"grid");
 vector<vector<I>> knots(N,vector<I>(F+1));for(int i=0;i<N;i++){for(int k=0;k<=F;k++)knots[i][k]=st[i].lo+Z(st[i].hi-st[i].lo)*k/F;for(int k=0;k<F;k++)ck(knots[i][k]<knots[i][k+1],"duplicate knot");}
 vector<vector<unsigned char>>mark(N,vector<unsigned char>(F));deque<pair<int,int>>todo;long long edges=0;
 auto add=[&](int j,Rat l,Rat h){ // l,h expressed in Q-units
  auto&v=knots[j];ck(l.b>0&&h.b>0&& Z(v.front())*l.b<=l.a&&h.a<=Z(v.back())*h.b&&l.a*h.b<=h.a*l.b,"image outside hull");
  auto L=lower_bound(v.begin()+1,v.end(),l,[](I a,Rat b){return Z(a)*b.b<b.a;});
  auto H=upper_bound(v.begin(),v.end()-1,h,[](Rat a,I b){return a.a<Z(b)*a.b;});
  int a=L-v.begin()-1,b=H-v.begin();ck(0<=a&&a<b&&b<=F,"image cells");
  for(int k=a;k<b;k++)if(!mark[j][k]){mark[j][k]=1;todo.emplace_back(j,k);} };
 ifstream seeds(argv[2]);int i;I num,den;int nseed=0;while(seeds>>i>>num>>den){ck(0<=i&&i<N&&0<num&&num<den,"seed");add(i,{Z(num)*Q,den},{Z(num)*Q,den});nseed++;}ck(seeds.eof()&&nseed>0,"seed read");
 long long reach=0;while(!todo.empty()){auto [i,k]=todo.front();todo.pop_front();reach++;I l=knots[i][k],h=knots[i][k+1];for(int a=1;a<=3;a++)if(st[i].next[a-1]>=0){add(st[i].next[a-1],{Z(Q)*Q,a*Q+h},{Z(Q)*Q,a*Q+l});edges++;}for(int j:st[i].zero){add(j,{l,1},{h,1});edges++;}}
 // States with no reachable bins are irrelevant to the physical root.
 // For checker compatibility use their entire hull, and close these
 // conservative additions too; this is still a valid outer support.
 int empty=0;for(int i=0;i<N;i++)if(none_of(mark[i].begin(),mark[i].end(),[](auto v){return v;})){empty++;add(i,{knots[i].front(),1},{knots[i].back(),1});}
 long long broadened=0;while(!todo.empty()){auto [i,k]=todo.front();todo.pop_front();broadened++;I l=knots[i][k],h=knots[i][k+1];for(int a=1;a<=3;a++)if(st[i].next[a-1]>=0)add(st[i].next[a-1],{Z(Q)*Q,a*Q+h},{Z(Q)*Q,a*Q+l});for(int j:st[i].zero)add(j,{l,1},{h,1});}
 string p=argv[5];ofstream fine(p+".fine"),coarse(p+".mask");fine<<N<<' '<<F<<'\n';coarse<<N<<' '<<S<<'\n';int coarsecount=0;
 for(int i=0;i<N;i++){for(int k=0;k<F;k++)fine<<char('0'+mark[i][k]);fine<<'\n';for(int k=0;k<S;k++){bool yes=any_of(mark[i].begin()+k*(F/S),mark[i].begin()+(k+1)*(F/S),[](auto v){return v;});coarse<<char('0'+yes);coarsecount+=yes;}coarse<<'\n';}
 ck(fine&&coarse,"output");cout<<"seeds "<<nseed<<" states "<<N<<" fine "<<F<<" coarse "<<S<<" root_reachable "<<reach<<" unused_states "<<empty<<" broadened "<<broadened<<" transitions "<<edges<<" coarse_marked "<<coarsecount<<" total "<<N*S<<'\n';return 0;
}catch(exception&e){cerr<<e.what()<<'\n';return 1;}
