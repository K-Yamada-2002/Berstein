// New witness engine: exact period matrix and maximizer test at the chosen mark.
// Inputs are independent of the outdoor/rival zero-bin proof.
#define main conditioned_public_main
#include "conditioned-mesh.cpp"
#undef main
#include <gmpxx.h>
using Z=mpz_class;
struct Mat{Z a=1,b=0,c=0,d=1;};
Mat mul(const Mat&a,const Mat&b){
 return {a.a*b.a+a.b*b.c,a.a*b.b+a.b*b.d,a.c*b.a+a.d*b.c,a.c*b.b+a.d*b.d};
}
struct Stat{Z num,C;};
Stat periodic(const string&w,size_t mark,bool requireCenter){
 vector<Mat> left(w.size()+1),right(w.size()+1);
 auto digit=[](int a){return Mat{a,1,1,0};};
 for(size_t j=0;j<w.size();j++)left[j+1]=mul(left[j],digit(w[j]-'0'));
 for(size_t e=w.size();e>0;){--e;right[e]=mul(digit(w[e]-'0'),right[e+1]);}
 Z mc=0,root=0;
 for(size_t j=0;j<w.size();j++){
  Z c=right[j].c*left[j].a+right[j].d*left[j].c;
  if(mc==0||c<mc)mc=c;
  if(j==mark)root=c;
 }
 if(requireCenter && root!=mc)return {0,0};
 Z T=left.back().a+left.back().d;
 return {T*T-(w.size()%2?-4:4),mc*mc};
}
int main(int argc,char**argv){
 if(argc!=12)throw runtime_error("lo hi bins budget depth pad banRadius armBans rootL rootR order; use - for empty");
 I a=num(argv[1]),b=num(argv[2]);int n=stoi(argv[3]);I budget=stoll(argv[4]);int dep=stoi(argv[5]),pad=stoi(argv[6]),radius=stoi(argv[7]);
 if(a<=19*(S/5) || b>=22*(S/5) || a>=b || !n || n>150000 || dep<5 || dep>55 ||pad<1||pad>12)throw runtime_error("range");
 auto fixed=[](string s){return s=="-"?string{}:s;};
 auto l=fixed(argv[9]),r=fixed(argv[10]);string order=argv[11];if(order!="asc"&&order!="desc")throw runtime_error("order");
 vector<string> arm;string bv=fixed(argv[8]);
 if(!bv.empty()){istringstream ss(bv);string z;while(getline(ss,z,','))arm.push_back(z);}
 auto forb=bans(b,radius);DFA aut(forb),sub(arm);
 if(sub.scan(l)<0||sub.scan(r)<0)throw runtime_error("bad roots");
 const I mesh=ceildiv(b-a,n);n=ceildiv(b-a,mesh);
 vector<pair<string,string>> hit(n);vector<int> next(n+1);for(int j=0;j<=n;j++)next[j]=j;
 auto find=[&](int i){int j=i;while(next[j]!=j)j=next[j];while(next[i]!=i){int k=next[i];next[i]=j;i=k;}return j;};
 vector<Atom> todo{{l,r,fold(l),fold(r)}};I nodes=0,tried=0,got=0,banReject=0,badmark=0,depcap=0;
 const Z q=Z(S)*S;
 while(!todo.empty()&&nodes<budget&&got<n){
  auto [x,y,X,Y]=move(todo.back());todo.pop_back();++nodes;
  auto m=min(x.size(),y.size());
  if(l==r && x.compare(0,m,y,0,m)>0)continue;
  I lo=max(a,3*S+X.l+Y.l),hi=min(b,3*S+X.h+Y.h);
  if(lo>hi)continue;
  int low=lo==a?0:(lo-a-1)/mesh,high=min(I(n-1),(hi-a)/mesh);
  if(find(low)>high)continue;
  string w=rev(x)+"3"+y;
  int A=aut.scan(rev(w)),B=aut.scan(w);
  if(A<0||B<0||sub.scan(x)<0||sub.scan(y)<0){++banReject;continue;}
  auto T=aut.A[A].tail,U=aut.A[B].tail; X=fold(x,T);Y=fold(y,U);
  lo=max(a,3*S+X.l+Y.l);hi=min(b,3*S+X.h+Y.h);
  if(lo>hi)continue;
  low=lo==a?0:(lo-a-1)/mesh;high=min(I(n-1),(hi-a)/mesh);
  if(find(low)>high)continue;
  array<Box,112> V; V[w.size()]=U;
  for(int j=int(w.size())-1;j>=0;j--)V[j]=cf(w[j]-'0',V[j+1]);
  auto L=T;bool bad=false;
  for(size_t j=0;j<w.size();j++){
   if(j!=x.size()&&w[j]=='3'&&3*S+L.l+V[j+1].l>hi){bad=true;break;}
   L=cf(w[j]-'0',L);
  }
  if(bad)continue;
  bool end=int(x.size())==dep && int(y.size())==dep;
  if(hi-lo<=2*mesh||end){
   string join(pad,'2');
   if(sub.scan(x+join)>=0&&sub.scan(y+join)>=0){
    ++tried;
    auto [v,C]=periodic(w+join,x.size(),true);
    if(C==0){++badmark;}
    else{
     Z sq=v*q;
     int j0=low,j1=high+1;
     // Find the bin by exact squared comparison. Both edges are strict.
     auto above=[&](I t){return sq>Z(t)*t*C;};
     while(j0<j1){int k=(j0+j1)/2;if(above(min(a+(k+1)*mesh,b)))j0=k+1;else j1=k;}
     int k=j0;
     if(k>=low&&k<=high&&hit[k].first.empty()&&above(a+k*mesh)&&sq<Z(min(a+(k+1)*mesh,b))*min(a+(k+1)*mesh,b)*C){
      hit[k]={x,y};next[k]=find(k+1);++got;
     }
    }
   }
  }
  if(end){++depcap;continue;}
  if(find(low)>high)continue;
  bool left=int(y.size())==dep||(int(x.size())<dep&&X.h-X.l>=Y.h-Y.l);
  string ds=order=="asc"?"123":"321";
  for(char d:ds)if(left){string z=x+d;todo.push_back({z,y,fold(z),Y});}
   else{string z=y+d;todo.push_back({x,z,X,fold(z)});}
 }
 cout<<"{\"lo\":\""<<a<<"\",\"hi\":\""<<b<<"\",\"scale\":\""<<S<<"\",\"step\":\""<<mesh
     <<"\",\"bins\":"<<n<<",\"pad\":"<<pad<<",\"nodes\":"<<nodes<<",\"tried\":"<<tried<<",\"bad_mark\":"<<badmark
     <<",\"got\":"<<got<<",\"ban_reject\":"<<banReject<<",\"depth_limit\":"<<depcap<<",\"saved_queue\":"<<todo.size()<<"}\n";
 for(int i=0;i<n;i++)if(!hit[i].first.empty())cout<<i<<" "<<hit[i].first<<" "<<hit[i].second<<"\n";
}
