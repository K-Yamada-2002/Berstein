// Whole-spectrum outer mesh. Closed bins, unclassified on any limit.
// No floating comparisons enter a rejection.
#include <bits/stdc++.h>
using namespace std;
using I = int64_t;
using W = __int128_t;
constexpr I S=1000000000000000000LL;
constexpr W SS=W(S)*S;
constexpr I ceildiv(I x,I y){return x/y+(x%y!=0);}
struct Box{I l,h;};
constexpr Box J{5*S/19,I((19*W(S)+23)/24)};
Box cf(int d,Box z){I a=d*S+z.h,b=d*S+z.l;return {I(SS/a),I((SS+b-1)/b)};}
Box fold(const string& w,Box t=J){for(auto i=w.rbegin();i!=w.rend();++i)t=cf(*i-'0',t);return t;}
string rev(string w){reverse(w.begin(),w.end());return w;}
I num(string w){
 if(w.size()<3 || w.size()>20 || w[1]!='.' || w[0]<'3' || w[0]>'4')throw runtime_error("decimal");
 I a=w[0]-'0';w.erase(0,2);w.resize(18,'0');
 for(char c:w){if(c<'0'||c>'9')throw runtime_error("digit");a=10*a+c-'0';}return a;
}
vector<string> bans(I ceiling,int R) {
 set<string> all;
 vector<pair<string,string>> cur{{"",""}};
 for(int z=0;z<=R&&!cur.empty();z++){
  vector<pair<string,string>> next;
  for(auto& [x,y]:cur){
   auto a=fold(x),b=fold(y);
   if(3*S+a.l+b.l>ceiling){all.insert(rev(x)+"3"+y);continue;}
   if(3*S+a.h+b.h<=ceiling||z==R)continue;
   for(char i: {'1','2','3'})for(char j:{'1','2','3'})next.push_back({x+i,y+j});
  }
  swap(cur,next);
 }
 vector<string> out;
 for(auto& w:all){
  bool small=false;
  for(size_t n=1;n<w.size()&&!small;n++)for(size_t i=0;i+n<=w.size();i++)if(all.count(w.substr(i,n))) {small=true;break;}
  if(!small)out.push_back(w);
 }
 for(auto& w:out)if(!binary_search(out.begin(),out.end(),rev(w)))throw runtime_error("asymmetric ban");
 return out;
}
struct Node{
 array<int,3> next{{-1,-1,-1}};
 int fail=0;bool bad=false,live=true;Box tail{J};
};
struct DFA{
 vector<Node> A{Node()};
 DFA(const vector<string>& B){
  for(auto& b:B){
   int q=0;
   for(char d:b){int a=d-'1',j=A[q].next[a]; if(j==-1){j=A.size();A[q].next[a]=j;A.push_back(Node());}q=j;}
   A[q].bad=true;
  }
  queue<int> Q;
  for(int d=0;d<3;d++){int& x=A[0].next[d];if(x<0)x=0;else Q.push(x);}
  while(!Q.empty()){
   int s=Q.front();Q.pop();int f=A[s].fail;
   A[s].bad=A[s].bad||A[f].bad;
   for(int d=0;d<3;d++){int& x=A[s].next[d];if(x<0)x=A[f].next[d];else{A[x].fail=A[f].next[d];Q.push(x);}}
  }
  for(auto& q:A)q.live=!q.bad;
  bool changed=true;
  while(changed){
   changed=false;
   for(auto& q:A)if(q.live){bool keep=false;for(auto t:q.next)keep=keep||A[t].live;if(!keep){q.live=false;changed=true;}}
  }
  for(int i=0;i<int(A.size());i++)if(A[i].live){
   array<Box,2> extreme;
   for(int h=0;h<2;h++){
    string w;int q=i;
    for(int k=0;k<44;k++){
     bool asc=h^(k&1);int d;
     for(int j=0;j<3;j++){d=asc?j:2-j;if(A[A[q].next[d]].live)break;}
     w+='1'+d;q=A[q].next[d];
    }
    extreme[h]=fold(w);
   }
   A[i].tail={extreme[0].l,extreme[1].h};
   if(A[i].tail.l>A[i].tail.h)throw runtime_error("inverted tail");
  }
 }
 int scan(const string& z)const{
  int q=0;
  for(char a:z){q=A[q].next[a-'1'];if(A[q].bad)return -1;}
  return A[q].live?q:-1;
 }
};
struct Atom{string x,y;Box X,Y;};
int main(int argc,char**argv){
 if(argc!=9)throw runtime_error("lo hi bins budget depth banDepth mode bias; modes raw/filt/cond; bias width/iterate");
 I a=num(argv[1]),b=num(argv[2]);int n=stoi(argv[3]);I budget=stoll(argv[4]);
 int dep=stoi(argv[5]),radius=stoi(argv[6]);string mode=argv[7],bias=argv[8];
 if(a<=18*(S/5)|| b>=22*(S/5) || a>=b || n<1 || n>300000 || dep<1||dep>65||radius<0||radius>7||budget<=0)throw runtime_error("range");
 if(mode!="raw"&&mode!="filt"&&mode!="cond")throw runtime_error("mode");
 if(bias!="width"&&bias!="iterate")throw runtime_error("bias");
 auto bad=mode=="raw"?vector<string>{}:bans(b,radius);
 DFA aut(bad);
 auto mesh=ceildiv(b-a,n);n=ceildiv(b-a,mesh);
 vector<I> dif(n+1);
 vector<Atom> stack{{"","",J,J}};
 I nodes=0,terminal=0,unref=0,rejected=0,external=0,dom=0,mirror=0;
 auto record=[&](I l,I h){auto u=l==a?0:(l-a-1)/mesh,v=min(I(n-1),(h-a)/mesh);if(u<=v){++dif[u];--dif[v+1];}};
 while(!stack.empty()){
  auto [x,y,X,Y]=std::move(stack.back());stack.pop_back();++nodes;
  auto m=min(x.size(),y.size());if(x.compare(0,m,y,0,m)>0){++mirror;continue;}
  I lo=max(a,3*S+X.l+Y.l),hi=min(b,3*S+X.h+Y.h);
  if(lo>hi){++external;continue;}
  string w=rev(x)+"3"+y;
  Box T=J,U=J;
  if(mode!="raw"){
   int qr=aut.scan(w),ql=aut.scan(rev(w));
   if(qr<0||ql<0){++rejected;continue;}
   if(mode=="cond"){
    T=aut.A[ql].tail;U=aut.A[qr].tail;
    X=fold(x,T);Y=fold(y,U);
    lo=max(a,3*S+X.l+Y.l);hi=min(b,3*S+X.h+Y.h);
    if(lo>hi){++external;continue;}
   }
  }
  array<Box,132> R;
  R[w.size()]=U;
  for(int j=int(w.size())-1;j>=0;j--) R[j]=cf(w[j]-'0',R[j+1]);
  auto L=T;bool lose=false;
  for(size_t j=0;j<w.size();j++){
   if(j!=x.size()&&w[j]=='3'&&3*S+L.l+R[j+1].l>hi){lose=true;break;}
   L=cf(w[j]-'0',L);
  }
  if(lose){++dom;continue;}
  if(hi-lo<=mesh||nodes>=budget||(int(x.size())==dep&&int(y.size())==dep)){
   ++terminal;if(hi-lo>mesh)++unref;record(lo,hi);continue;
  }
  const bool left=int(y.size())==dep||(int(x.size())<dep&&(bias=="width"?X.h-X.l>=Y.h-Y.l:x.size()<=y.size()));
  for(char d:{'1','2','3'}){
   if(left){string z=x+d; stack.push_back({z,y,fold(z),Y});}
   else {string z=y+d;stack.push_back({x,z,X,fold(z)});}
  }
 }
 cout<<"{\"loGrid\":\""<<a<<"\",\"hiGrid\":\""<<b<<"\",\"scale\":\""<<S<<"\",\"step\":\""<<mesh
     <<"\",\"mode\":\""<<mode<<"\",\"bias\":\""<<bias<<"\",\"banRadius\":"<<radius<<",\"states\":"<<aut.A.size()<<",\"bans\":[";
 bool first=true;for(auto z:bad){if(!first)cout<<',';cout<<'\"'<<z<<'\"';first=false;}
 cout<<"],\"stats\":{\"nodes\":"<<nodes<<",\"external\":"<<external<<",\"mirror\":"<<mirror<<",\"ban_reject\":"<<rejected<<",\"dominated\":"<<dom<<",\"terminal\":"<<terminal<<",\"notRefined\":"<<unref<<"},\"counts\":[";
 I v=0;for(int i=0;i<n;i++){v+=dif[i];if(i)cout<<',';cout<<v;}cout<<"]}\n";
}
