// Find a shortest whole-row recorded-dependency path from a physical root
// to an invalidated donor. This diagnoses one selected proof, not any
// necessary obstruction for the chart or spectrum.
#include <algorithm>
#include <array>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <queue>
#include <sstream>
#include <stdexcept>
#include <vector>
using namespace std;
struct Bits{array<uint64_t,4>a{};};
void ck(bool b,const char*p){if(!b)throw runtime_error(p);}
bool bit(Bits const&b,int z){return b.a[z/64]&(uint64_t(1)<<(z%64));}
struct Record{int file=-1,n=0;uint64_t off=0;};
int main(int argc,char**argv)try{
 ck(argc>=5,"rows D root cache-dir...");int D=stoi(argv[2]),root=stoi(argv[3]);ck(D>0&&D<=256,"D");
 ifstream f(argv[1]);ck(bool(f),"rows");vector<Bits> rows;string l;
 while(getline(f,l)){Bits b;istringstream s(l);int x,y,prev=0;while(s>>x){ck(bool(s>>y)&&prev<=x&&x<y&&y<=D,"run");prev=y;for(int z=x;z<y;z++)b.a[z/64]|=uint64_t(1)<<(z%64);}ck(s.eof(),"parse");rows.push_back(b);}
 int N=rows.size();ck(root>=0&&root<N,"root");vector<Record> index(N);vector<string> paths;
 for(int d=4;d<argc;d++){vector<unsigned char> seen(N);vector<string> next;
  for(auto p:filesystem::directory_iterator(argv[d]))if(p.is_regular_file()&&p.path().filename().string().starts_with("dep."))next.push_back(p.path());
  sort(next.begin(),next.end());
  for(auto p:next){int file=paths.size();paths.push_back(p);ifstream in(p,ios::binary);ck(bool(in),"cache");long long bytes=filesystem::file_size(p);uint64_t pos=0;int r,n;
   while(pos<uint64_t(bytes)){ck(bool(in.read((char*)&r,4).read((char*)&n,4))&&0<=r&&r<N&&0<=n&&n<10000000&&!seen[r],"record");seen[r]=1;pos+=8;if(index[r].file<0)index[r]={file,n,pos};pos+=12ULL*n;ck(pos<=uint64_t(bytes),"record extent");in.seekg(pos);ck(bool(in),"seek");}
  }
 }
 vector<ifstream> files(paths.size());for(int i=0;i<int(paths.size());i++){files[i].open(paths[i],ios::binary);ck(bool(files[i]),"open");}
 vector<int> parent(N,-2);queue<int> q;q.push(root);parent[root]=-1;long long seen=0;
 auto printpath=[&](int r){vector<int> p;for(;r>=0;r=parent[r])p.push_back(r);reverse(p.begin(),p.end());cout<<"path";for(int x:p)cout<<" "<<x;cout<<"\n";};
 while(!q.empty()){
  int r=q.front();q.pop();seen++;auto rec=index[r];if(rec.file<0){printpath(r);cout<<"missing proof "<<r<<" visited "<<seen<<"\n";return 0;}
  auto&in=files[rec.file];in.clear();in.seekg(rec.off);vector<int> adjacent;
  for(int i=0;i<rec.n;i++){
   int x,a,b;ck(bool(in.read((char*)&x,4).read((char*)&a,4).read((char*)&b,4))&&0<=x&&x<N&&0<=a&&a<b&&b<=D,"span");
   for(int z=a;z<b;z++)if(!bit(rows[x],z)){printpath(r);cout<<"invalid donor "<<x<<" "<<a<<" "<<b<<" absent atom "<<z<<" visited "<<seen<<"\n";return 0;}
   if(adjacent.empty()||adjacent.back()!=x)adjacent.push_back(x);
  }
  for(int x:adjacent)if(parent[x]==-2){parent[x]=r;q.push(x);}
 }
 cout<<"no invalidated donor reachable by these row proofs; visited "<<seen<<"\n";return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
