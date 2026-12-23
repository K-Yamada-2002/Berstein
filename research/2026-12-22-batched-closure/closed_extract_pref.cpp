// Extract a fixed, dependency-closed subtable from an already verified source.
// No mutation/deletion: on any failed local query, stop rather than infer a gap.
#define WIDTH_AS_LIBRARY
#include "worklist_verify.hpp"
#include <chrono>
#include <deque>
#include <unordered_set>
using U=uint32_t;
vector<uint64_t> wanted,proven;
vector<unsigned char> queued;
deque<int> pending;
int stride;
long long verified=0,checks=0,preferred=0,preftries=0;
bool bit(const vector<uint64_t>& v,int row,int a){return (v[size_t(row)*stride+a/64]>>(a%64))&1;}
void setbit(vector<uint64_t>& v,int row,int a){v[size_t(row)*stride+a/64]|=uint64_t(1)<<(a%64);}
bool present(const Row& r,int a){return any_of(r.begin(),r.end(),[&](Band b){return b.a<=a&&a<b.b;});}
void enqueue(int id){if(!queued[id]){queued[id]=1;pending.push_back(id);}}
Row row_of(const vector<uint64_t>& bits,int id,bool need=false){
 Row out;for(int a=0;a<D;a++)if(bit(bits,id,a)&&(!need||!bit(proven,id,a))){
  if(!out.empty()&&out.back().b==a)out.back().b++;else out.push_back({a,a+1});
 }return out;
}
long long screened=0,screenpass=0;
bool screen(int id,const Row& bands){
 prefer_certified=true;used_rows.clear();
 int g=id/W,k=id%W-W,m=k*T+T/2;
 Query q{g/2/N,g/2%N,g%2,{{S/2,S/2},{S/2,S/2},{m,m}},0,0,{}};
 for(auto [a,b]:bands)q.need.push_back({a*Q,b*Q});
 screened++;
 bool ok=q.proof(0);screenpass+=ok;return ok;
}
bool prove(int id,const Row& bands,bool pref){
 prefer_certified=pref;used_rows.clear();
 int g=id/W,k=id%W-W;Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{}};
 for(auto [a,b]:bands)q.need.push_back({a*Q,b*Q});
 return q.proof(0);
}
int main(int argc,char**argv)try{
 check(argc==10,"chart rows S depth max_checks seconds preference_every output checkpoint|-");
 S=stoi(argv[3]);depth=stoi(argv[4]);int cap=stoi(argv[5]),seconds=stoi(argv[6]),prefevery=stoi(argv[7]);
 load(argv[1],argv[2]);stride=(D+63)/64;wanted.resize(table.size()*stride);proven.resize(wanted.size());
 certified.resize(table.size());queued.resize(table.size());
 vector<U> roots;int row,a,b;
 while(cin>>row>>a>>b){check(0<=row&&row<int(table.size())&&0<=a&&a<b&&b<=D,"root");
 for(int i=a;i<b;i++){check(present(table[row],i),"root atom");roots.push_back(U(row*D+i));setbit(wanted,row,i);}}
 check(!roots.empty(),"no roots");
 string cp=argv[9];
 if(cp!="-"){
   ifstream f(cp,ios::binary);check(bool(f),"checkpoint open");
   string magic;getline(f,magic);
   if(magic=="MASK1"){
      int n,w,d,ss,dd;f.read(reinterpret_cast<char*>(&n),sizeof(n));f.read(reinterpret_cast<char*>(&w),sizeof(w));
      f.read(reinterpret_cast<char*>(&d),sizeof(d));f.read(reinterpret_cast<char*>(&ss),sizeof(ss));f.read(reinterpret_cast<char*>(&dd),sizeof(dd));
      check(n==N&&w==W&&d==D&&ss==S&&dd==depth,"checkpoint parameters");
      f.read(reinterpret_cast<char*>(wanted.data()),wanted.size()*sizeof(uint64_t));
      f.read(reinterpret_cast<char*>(proven.data()),proven.size()*sizeof(uint64_t));check(bool(f)&&f.peek()==EOF,"checkpoint size");
   }else{
      f.clear();f.seekg(0);int n,w,d,ss,dd;long long nd,nb;f>>magic>>n>>w>>d>>ss>>dd>>nd>>nb;
      check(f&&magic=="RANGE1"&&n==N&&w==W&&d==D&&ss==S&&dd==depth&&nd==0,"known closed checkpoint");
      for(long long j=0;j<nb;j++){
       int id,nrun,ndep;f>>id>>nrun>>ndep;check(f&&0<=id&&id<int(table.size()),"batch");
       for(int k=0;k<nrun;k++){int l,h;f>>l>>h;check(f&&0<=l&&l<h&&h<=D,"band");for(int a=l;a<h;a++){setbit(wanted,id,a);setbit(proven,id,a);}}
       for(int k=0;k<ndep;k++){int r,l,h;f>>r>>l>>h;check(f&&0<=r&&r<int(table.size())&&0<=l&&l<h&&h<=D,"dep");for(int a=l;a<h;a++)setbit(wanted,r,a);}
      }
      check((f>>ws).eof(),"checkpoint end");
   }
 }
 for(U p:roots)setbit(wanted,p/D,p%D);
 for(int id=0;id<int(table.size());id++){
   bool any=false;for(int k=0;k<stride;k++){size_t z=size_t(id)*stride+k;check((proven[z]&~wanted[z])==0,"unrequested proved atom");verified+=__builtin_popcountll(proven[z]);if(wanted[z]&~proven[z])any=true;}
   if(any)enqueue(id);
   if(prefevery>0)certified[id]=row_of(proven,id);
 }
 cout<<"restored verified "<<verified<<" pending rows "<<pending.size()<<endl;
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);capture=true;
 auto start=chrono::steady_clock::now();
 auto checkpoint=[&](){
    string name=string(argv[8])+".state",tmp=name+".tmp";ofstream f(tmp,ios::binary);
    f<<"MASK1\n";for(int x:{N,W,D,S,depth})f.write(reinterpret_cast<char*>(&x),sizeof(x));
    f.write(reinterpret_cast<char*>(wanted.data()),wanted.size()*sizeof(uint64_t));
    f.write(reinterpret_cast<char*>(proven.data()),proven.size()*sizeof(uint64_t));
    f.close();check(bool(f)&&rename(tmp.c_str(),name.c_str())==0,"checkpoint write");
 };
 bool fail=false;
 while(!pending.empty()&&checks<cap&&chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-start).count()<seconds){
  int id=pending.front();pending.pop_front();queued[id]=0;Row need=row_of(wanted,id,true);if(need.empty())continue;
  checks++;bool ok=false;
  if(prefevery>0&&verified>=4096&&checks%prefevery==0&&screen(id,need)){preftries++;ok=prove(id,need,true);if(ok)preferred++;}
  if(!ok)ok=prove(id,need,false);
  if(!ok){cout<<"failed local demand "<<id<<endl;fail=true;break;}
  for(auto [a,b]:need)for(int i=a;i<b;i++){check(!bit(proven,id,i),"duplicate");setbit(proven,id,i);verified++;}
  if(prefevery>0)certified[id]=row_of(proven,id);
  for(auto z:used_rows){bool changed=false;for(int a=z.lo;a<z.hi;a++)if(!bit(wanted,z.row,a)){setbit(wanted,z.row,a);changed=true;}if(changed)enqueue(z.row);}
  if(checks%4096==0)cout<<"checks "<<checks<<" verified "<<verified<<" pending "<<pending.size()<<" preferred "<<preferred<<"/"<<preftries<<" elapsed "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
  if(checks%32768==0)checkpoint();
 }
 checkpoint();bool ok=pending.empty()&&!fail;
 if(ok){
    for(size_t i=0;i<wanted.size();i++)check(wanted[i]==proven[i],"incomplete closure");
    ofstream f(argv[8]);for(int id=0;id<int(table.size());id++){for(auto [a,b]:row_of(proven,id))f<<a<<" "<<b<<" ";f<<"\n";}check(bool(f),"write");
 }
 cout<<"result "<<ok<<" checks "<<checks<<" verified "<<verified<<" pending "<<pending.size()<<" preferred "<<preferred<<"/"<<preftries<<" screen "<<screenpass<<"/"<<screened<<" boxes "<<calls<<" donors "<<offered<<" elapsed "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
 return ok?0:2;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
