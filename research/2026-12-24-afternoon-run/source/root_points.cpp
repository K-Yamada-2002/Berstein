#define WIDTH_AS_LIBRARY
#include "verify_product_hint.cpp"
#include <chrono>
// Necessary bounded search of exact outer support for one chart atom.
// Refine the arm with the larger weighted hull to keep pairs balanced;
// at terminal total depth the emitted intervals cover every possible sum.
Range image_exact(Matrix f,Range z){
 auto at=[&](Int x,bool up){
  check(max({f.a,f.b,f.c,f.d})<(1LL<<43),"CF depth too large for 128-bit numerator");
  Wide p=Wide(f.a)*x+Wide(f.b)*Q,q=Wide(f.c)*x+Wide(f.d)*Q;
  check(q>0&&p>=0&&p<=q,"fractional map");
  return Int((p*Q+(up?q-1:0))/q);
 };
 return {min(at(z.lo,false),at(z.hi,false)),max(at(z.lo,true),at(z.hi,true))};
}
struct Node{int state,depth;Matrix matrix;Range r;array<int,3> child{{-1,-1,-1}};int nchild=0;};
struct Arm{
 int i;Int shape_;vector<Node> nodes;
 int add(Matrix f,int state,int d){
  const auto&s=sides[state];const auto& root=sides[i];
  Range l=image_exact(f,d%2?s.M:s.m),h=image_exact(f,d%2?s.m:s.M);
  Range r{fraction(root,shape_,l).lo,fraction(root,shape_,h).hi};
  check(0<=r.lo&&r.lo<r.hi&&r.hi<=Q,"bad child hull");
  Node n{state,d,f,r};nodes.push_back(n);return int(nodes.size())-1;
 }
 Arm(int i_,Int s):i(i_),shape_(s){add({1,0,0,1},i,0);nodes[0].r={0,Q};}
 void expand(int id){
  if(nodes[id].nchild)return;auto n=nodes[id];auto f=n.matrix;auto s=sides[n.state];
  for(int a=1;a<=3;a++)if(s.next[a-1]>=0){
   int j=add({f.b,f.a+a*f.b,f.d,f.c+a*f.d},s.next[a-1],n.depth+1);
   int k=nodes[id].nchild++;nodes[id].child[k]=j;
  }
  check(nodes[id].nchild>0,"dead branch");
 }
};

// Sparse exact-point necessary check. Union-find skips any point already
// covered by a terminal outer hull. Uncovered points after a COMPLETE
// traversal are rigorous exclusions at the selected parameter sample.
struct Uncovered {
 vector<int> next;int count;
 explicit Uncovered(int P):next(P+2),count(P+1){for(int i=0;i<int(next.size());i++)next[i]=i;}
 int get(int x){int y=x;while(next[y]!=y)y=next[y];while(x!=y){int z=next[x];next[x]=y;x=z;}return y;}
 void mark(int l,int h){for(int a=get(l);a<=h;a=get(a)){next[a]=get(a+1);count--;}}
};
int main(int argc,char**argv)try{
 check(argc==12,"chart rows row atom shape_parts xsample ysample ratio_sample total_depth max_nodes P");
 S=stoi(argv[5]);depth=2;load(argv[1],argv[2]);
 int id=stoi(argv[3]),atom=stoi(argv[4]),X=stoi(argv[6]),Y=stoi(argv[7]),K=stoi(argv[8]),limit=stoi(argv[9]),P=stoi(argv[11]);
 long long cap=stoll(argv[10]);check(X>=0&&X<=S&&Y>=0&&Y<=S&&K>=0&&K<=T&&limit>0&&limit<31&&0<=atom&&atom<D&&P>0&&P<=10000000,"parameters");
 int g=id/W,k=id%W-W,i=g/2/N,j=g/2%N,sign=g%2;Int lambda=cut(k*T+K);
 Arm A(i,shape(sides[i],X)),B(j,shape(sides[j],Y));Uncovered missing(P);
 auto combine=[&](Int x,Int y,bool up){Wide n=Wide(Q)*x+Wide(lambda)*y;return up?ceil_q(n,Q+lambda):floor_q(n,Q+lambda);};
 long long seen=0,terminal=0,skipped=0;bool capped=false;
 // Point t has exact coordinate (atom*P+t)/(D*P). A dyadic outer
 // hull contains it if z.lo*(D*P)<=Q*(atom*P+t)<=z.hi*(D*P).
 auto range=[&](Range z)->pair<int,int>{
   Wide l=Wide(z.lo)*D*P-Wide(Q)*atom*P,h=Wide(z.hi)*D*P-Wide(Q)*atom*P;
   if(h<0||l>Wide(Q)*P)return {1,0};
   int a=l<=0?0:ceil_q(l,Q),b=h>=Wide(Q)*P?P:floor_q(h,Q);
   return {a,b};
 };
 auto rec=[&](auto&&self,int a,int b)->void{
  if(capped||missing.count==0)return;if(++seen>cap){capped=true;return;}
  auto x=A.nodes[a],y=B.nodes[b];Range r=y.r;if(sign)r={Q-r.hi,Q-r.lo};
  auto [l,h]=range({combine(x.r.lo,r.lo,false),combine(x.r.hi,r.hi,true)});
  if(l>h||missing.get(l)>h){skipped++;return;}
  if(x.depth+y.depth==limit){terminal++;missing.mark(l,h);return;}
  if(Wide(Q)*(x.r.hi-x.r.lo)>=Wide(lambda)*(y.r.hi-y.r.lo)){
   A.expand(a);auto n=A.nodes[a];for(int t=0;t<n.nchild;t++)self(self,n.child[t],b);
  }else{
   B.expand(b);auto n=B.nodes[b];for(int t=0;t<n.nchild;t++)self(self,a,n.child[t]);
  }
 };
 auto start=chrono::steady_clock::now();rec(rec,0,0);
 cout<<"{\"row\":"<<id<<",\"atom\":"<<atom<<",\"i\":"<<i<<",\"j\":"<<j<<",\"sign\":"<<sign
  <<",\"shape\":["<<shape(sides[i],X)<<","<<shape(sides[j],Y)<<"],\"ratio\":"<<lambda
  <<",\"depth\":"<<limit<<",\"points\":"<<P+1<<",\"seen\":"<<seen<<",\"skipped\":"<<skipped<<",\"terminal\":"<<terminal<<",\"unique_arm_nodes\":["<<A.nodes.size()<<","<<B.nodes.size()<<"],\"incomplete\":"<<(capped?"true":"false")<<",\"missing\":"<<missing.count;
 if(missing.count&&!capped)cout<<",\"witness\":\""<<(static_cast<long long>(atom)*P+missing.get(0))<<"/"<<(static_cast<long long>(D)*P)<<"\"";
 if(!capped){
  int sub[16]={};for(int a=missing.get(0);a<=P;a=missing.get(a+1)){
   int t=min(15,a*16/P);sub[t]++;
   // boundary points also lie in the immediately preceding closed atom.
   if(a>0&&a<P&&(a*16)%P==0)sub[t-1]++;
  }
  cout<<",\"missing_subatoms16\":[";
  for(int q=0;q<16;q++)cout<<(q?",":"")<<sub[q];cout<<"]";
 }

 cout<<",\"elapsed\":"<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<"}"<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
