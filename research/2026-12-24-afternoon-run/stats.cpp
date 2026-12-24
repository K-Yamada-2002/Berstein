// Read the exploratory HGZ1 graph, count unproved demanded atoms and
// which rows are shared dependencies. This is a diagnosis, not closure.
#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using I=int64_t;
int main(int argc,char**argv)try{
 if(argc!=2)throw runtime_error("HGZ1 checkpoint");
 ifstream f(argv[1],ios::binary);auto read=[&](){uint32_t a;f.read((char*)&a,4);if(!f)throw runtime_error("truncated");return int(a);};
 if(read()!=0x48475a31)throw runtime_error("magic");
 int N=read(),W=read(),D=read(),S=read(),dep=read(),n=read(),R=2*N*N*W,L=(D+63)/64;
 if(N<1||W<1||D<1||D>8192||n<0)throw runtime_error("dims");
 auto header=f.tellg();
 vector<U> active(size_t(R)*L),wanted(active.size());vector<int> counts(R),needs(R);
 auto mask=[&](vector<U>&m,int r,int a,int b){if(r<0||r>=R||a<0||a>=b||b>D)throw runtime_error("band");for(int t=a;t<b;){int w=t/64,j=t%64,h=min(b,(w+1)*64)-64*w;U low=~U(0)<<j,high=h==64?~U(0):((U(1)<<h)-1);m[size_t(r)*L+w]|=low&high;t=w*64+h;}};
 auto missing=[&](int r,int a,int b){int k=0;for(int t=a;t<b;){int w=t/64,j=t%64,h=min(b,(w+1)*64)-64*w;U low=~U(0)<<j,high=h==64?~U(0):((U(1)<<h)-1);U m=low&high&~active[size_t(r)*L+w];k+=__builtin_popcountll(m);t=w*64+h;}return k;};
 for(int i=0;i<n;i++){
  int row=read(),nt=read(),nd=read();if(nt<1||nt>D||nd<0||nd>1000000)throw runtime_error("block");
  for(int j=0;j<nt;j++){int a=read(),b=read();mask(active,row,a,b);mask(wanted,row,a,b);}
  for(int j=0;j<nd;j++){int r=read(),a=read(),b=read();mask(wanted,r,a,b);}
 }
 if(f.peek()!=EOF)throw runtime_error("trailing");f.clear();f.seekg(header);
 I hit=0,edges=0,missingBlocks=0;
 for(int i=0;i<n;i++){
  int row=read(),nt=read(),nd=read();for(int j=0;j<2*nt;j++)read();bool bad=false;
  int prev=-1;
  for(int j=0;j<nd;j++){
   int r=read(),a=read(),b=read();int k=missing(r,a,b);
   if(k){if(prev!=r)counts[r]++;prev=r;edges++;needs[r]+=k;hit+=k;bad=true;}
  }
  missingBlocks+=bad;
 }
 I na=0,nw=0,np=0;vector<int> rows;
 for(int r=0;r<R;r++){
  I a=0,b=0;for(int k=0;k<L;k++){a+=__builtin_popcountll(active[size_t(r)*L+k]);b+=__builtin_popcountll(wanted[size_t(r)*L+k]);}
  na+=a;nw+=b;if(b>a){np++;rows.push_back(r);}
 }
 sort(rows.begin(),rows.end(),[&](int a,int b){if(counts[a]!=counts[b])return counts[a]>counts[b];return needs[a]>needs[b];});
 cout<<"{\"blocks\":"<<n<<",\"active_atoms\":"<<na<<",\"wanted_atoms\":"<<nw<<",\"pending_rows\":"<<np<<",\"missing_dep_runs\":"<<edges<<",\"missing_dep_atoms_counted_with_multiplicity\":"<<hit<<",\"blocks_with_missing_donor\":"<<missingBlocks<<",\"top\":[";
 for(int j=0;j<min(40,int(rows.size()));j++){
  int r=rows[j],g=r/W/2,sign=r/W%2,bin=r%W-W;
  cout<<(j?",":"")<<"{\"row\":"<<r<<",\"states\":["<<g/N<<","<<g%N<<"],\"sign\":"<<sign<<",\"bin\":"<<bin<<",\"blocks_needing_missing\":"<<counts[r]<<",\"multiplicity\":"<<needs[r]<<",\"atoms\":[";
  bool first=true;for(int a=0;a<D;a++)if(!(active[size_t(r)*L+a/64]>>(a%64)&1)&&(wanted[size_t(r)*L+a/64]>>(a%64)&1)){cout<<(first?"":",")<<a;first=false;}
  cout<<"]}";
 }
 cout<<"]}"<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
