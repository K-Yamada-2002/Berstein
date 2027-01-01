// One-pass independent certificate check of a proposed root demand.
// Every demanded atom is either explicitly left for repair or has an entire
// recorded cover choice whose donor spans lie in the proposed demand.
// It does NOT prove geometric validity of cache records or repair success.
#include <bits/stdc++.h>
#include <filesystem>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
using namespace std;namespace fs=filesystem;
constexpr int D=208;using B=bitset<D>;
void ck(bool x,const char*s){if(!x)throw runtime_error(s);}
vector<B> mask(const char*p){ifstream f(p);ck(bool(f),"open");vector<B> a;string line;
 while(getline(f,line)){istringstream s(line);int l,h,last=-1;B b;while(s>>l){ck(bool(s>>h)&&last<l&&0<=l&&l<h&&h<=D,"mask syntax");for(int i=l;i<h;i++)b.set(i);last=h;}ck(s.eof(),"mask tail");a.push_back(b);}
 ck(f.eof(),"mask read");return a;}
int main(int argc,char**argv)try{
 ck(argc>=6,"live-mask wanted-mask repair-targets root-spans cache-dirs...");
 auto live=mask(argv[1]),want=mask(argv[2]);int N=live.size();ck(int(want.size())==N,"dimensions");vector<B> need(N),repair(N),pass(N);
 long long total=0,rep=0;
 for(int i=0;i<N;i++){ck((want[i]&~live[i]).none(),"demand outside frozen donor mask");total+=want[i].count();}
 {ifstream f(argv[3]);ck(bool(f),"repair open");string line;int old=-1;while(getline(f,line)){istringstream s(line);int r,n,x,p=-1;ck(bool(s>>r>>n)&&old<r&&r<N&&n>0&&n<=D,"repair header");old=r;for(int j=0;j<n;j++){ck(bool(s>>x)&&p<x&&x<D&&want[r][x],"repair atom");p=x;repair[r].set(x);rep++;}ck((s>>ws).eof(),"repair tail");}ck(f.eof(),"repair read");}
 long long root=0;{ifstream f(argv[4]);int r,a,b;while(f>>r>>a>>b){ck(0<=r&&r<N&&0<=a&&a<b&&b<=D,"root span");for(int i=a;i<b;i++)ck(want[r][i],"root not demanded"),root++;}ck(f.eof(),"root read");}
 for(int i=0;i<N;i++)need[i]=want[i]&~repair[i];
 // Independent interval bitset table; cache records are read sequentially.
 vector<array<B,D+1>> I(D);for(int l=0;l<D;l++)for(int h=l+1;h<=D;h++){I[l][h]=I[l][h-1];I[l][h].set(h-1);}
 long long recs=0,spans=0,used=0;
 for(int j=5;j<argc;j++){
  vector<bool>seen(N);
  for(auto f:fs::directory_iterator(argv[j]))if(f.is_regular_file()&&f.path().filename().string().starts_with("dep.")){
   int fd=open(f.path().c_str(),O_RDONLY);struct stat st;ck(fd>=0&&fstat(fd,&st)==0&&st.st_size%4==0,"cache file");if(!st.st_size){close(fd);continue;}
   const auto* m=(const int*)mmap(nullptr,st.st_size,PROT_READ,MAP_PRIVATE,fd,0);close(fd);ck(m!=MAP_FAILED,"mmap");auto q=m,end=m+st.st_size/4;
   while(q<end){ck(end-q>=2,"record header");int r=q[0],n=q[1];q+=2;ck(0<=r&&r<N&&n>=0&&end-q>=5LL*n&&!seen[r],"record");seen[r]=true;recs++;spans+=n;B todo=need[r]&~pass[r];if(todo.any()){
    ++used;B touched,bad;for(int k=0;k<n;k++){auto p=q+5*k;int d=p[0],a=p[1],b=p[2],l=p[3],h=p[4];ck(0<=d&&d<N&&0<=a&&a<b&&b<=D&&0<=l&&l<h&&h<=D,"span");
      const B&t=I[l][h];if((todo&t).none())continue;touched|=t;if((I[a][b]&~want[d]).any())bad|=t;}
    pass[r]|=todo&touched&~bad;
   }q+=5LL*n;}
   ck(q==end,"cache end");munmap((void*)m,st.st_size);
  }
  cerr<<"after "<<argv[j]<<" records "<<recs<<" spans "<<spans<<" tested "<<used<<endl;
 }
 long long missing=0,ok=0;for(int r=0;r<N;r++){B a=need[r]&~pass[r];missing+=a.count();ok+=pass[r].count();if(a.any()){cout<<r<<" "<<a.count();for(int i=0;i<D;i++)if(a[i])cout<<" "<<i;cout<<"\n";}}
 ck(total==rep+ok+missing,"partition");cerr<<"ROOT incidences "<<root<<" DEMAND "<<total<<" REPAIR "<<rep<<" VERIFIED_RECORD "<<ok<<" INVALID "<<missing<<" records "<<recs<<" spans "<<spans<<endl;
 return missing?2:0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
