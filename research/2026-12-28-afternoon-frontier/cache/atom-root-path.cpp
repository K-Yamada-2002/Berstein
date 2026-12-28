// Shortest failure path from an individual physical root atom, using
// the most recent actual atom-labelled or conservative whole-row proof.
#include <algorithm>
#include <array>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <vector>
using namespace std;
constexpr int D=208;
struct Bits{array<uint64_t,4>a{};};
bool bit(const Bits&b,int z){return (b.a[z/64]>>(z%64))&1;}
void put(Bits&b,int z){b.a[z/64]|=1ULL<<(z%64);}
void ck(bool b,const char*p){if(!b)throw runtime_error(p);}
struct Record{int file=-1,n=0;uint64_t off=0;};
struct Node{int row,z,parent;};
struct Span{int row,a,b,l,h;};
int main(int argc,char**argv)try{
 ck(argc>=6,"rows root atom max_nodes A:cache R:cache ...");
 int root=stoi(argv[2]),atom=stoi(argv[3]);size_t limit=stoull(argv[4]);ck(0<=atom&&atom<D&&limit>=1,"params");
 vector<Bits> rows;string l;ifstream f(argv[1]);ck(bool(f),"rows");
 while(getline(f,l)){Bits b;istringstream s(l);int a,h,prev=-1;while(s>>a){ck(bool(s>>h)&&prev<a&&a<h&&h<=D,"table");for(int z=a;z<h;z++)put(b,z);prev=h;}ck(s.eof(),"table EOF");rows.push_back(b);}
 ck(f.eof(),"rows EOF");int N=rows.size();ck(0<=root&&root<N&&bit(rows[root],atom),"root absent");
 vector<Record> index(N);vector<string> paths;vector<bool> fine;
 for(int d=5;d<argc;d++){
  string dir=argv[d];ck(dir.size()>2&&dir[1]==':'&&(dir[0]=='A'||dir[0]=='R'),"cache type");bool at=dir[0]=='A';
  vector<bool> seen(N);vector<string> next;
  for(auto p:filesystem::directory_iterator(dir.substr(2)))if(p.is_regular_file()&&p.path().filename().string().starts_with("dep."))next.push_back(p.path());
  sort(next.begin(),next.end());long long selected=0;
  for(auto p:next){int file=paths.size();paths.push_back(p);fine.push_back(at);ifstream in(p,ios::binary);ck(bool(in),"cache");uint64_t bytes=filesystem::file_size(p),pos=0;int r,n;
   while(pos<bytes){ck(bool(in.read((char*)&r,4).read((char*)&n,4))&&0<=r&&r<N&&0<=n&&n<=10000000&&!seen[r],"index entry");seen[r]=true;pos+=8;
    if(index[r].file<0){index[r]={file,n,pos};selected++;}
    pos+=(at?20ULL:12ULL)*n;ck(pos<=bytes,"cache length");in.seekg(pos);ck(bool(in),"index seek");}
  }
  cerr<<dir<<" indexed "<<selected<<"\n";
 }
 vector<ifstream> files(paths.size());for(int i=0;i<int(paths.size());i++){files[i].open(paths[i],ios::binary);ck(bool(files[i]),"open");}
 vector<Bits> visited(N);put(visited[root],atom);vector<Node> nodes{{root,atom,-1}};
 vector<int> wave{0},next;
 auto printpath=[&](int i){vector<Node> p;while(i>=0){p.push_back(nodes[i]);i=nodes[i].parent;}reverse(p.begin(),p.end());cout<<"path";for(auto a:p)cout<<" "<<a.row<<":"<<a.z;cout<<"\n";};
 for(int depth=0;!wave.empty();depth++){
  cerr<<"depth "<<depth<<" frontier "<<wave.size()<<" visited "<<nodes.size()<<"\n";
  sort(wave.begin(),wave.end(),[&](int a,int b){return tie(nodes[a].row,nodes[a].z)<tie(nodes[b].row,nodes[b].z);});
  next.clear();
  for(int q=0;q<int(wave.size());){
   int r=nodes[wave[q]].row,end=q+1;while(end<int(wave.size())&&nodes[wave[end]].row==r)end++;
   auto rec=index[r];if(rec.file<0){printpath(wave[q]);cout<<"missing proof row "<<r<<"\n";return 0;}
   auto& in=files[rec.file];in.clear();in.seekg(rec.off);Bits touched;
   for(int i=0;i<rec.n;i++){Span s;ck(bool(in.read((char*)&s.row,4).read((char*)&s.a,4).read((char*)&s.b,4))&&0<=s.row&&s.row<N&&0<=s.a&&s.a<s.b&&s.b<=D,"span");
    s.l=0;s.h=D;if(fine[rec.file])ck(bool(in.read((char*)&s.l,4).read((char*)&s.h,4))&&0<=s.l&&s.l<s.h&&s.h<=D,"atom span");
    int parent=-1;for(int k=q;k<end;k++){int z=nodes[wave[k]].z;if(s.l<=z&&z<s.h){put(touched,z);if(parent<0)parent=wave[k];}}
    if(parent<0)continue;
    for(int z=s.a;z<s.b;z++){
     if(!bit(rows[s.row],z)){printpath(parent);cout<<"invalid donor "<<s.row<<" span "<<s.a<<" "<<s.b<<" absent atom "<<z<<" parent band "<<s.l<<" "<<s.h<<" visited "<<nodes.size()<<"\n";return 0;}
     if(!bit(visited[s.row],z)){put(visited[s.row],z);next.push_back(nodes.size());nodes.push_back({s.row,z,parent});if(nodes.size()>=limit){cout<<"capacity stop "<<nodes.size()<<" depth "<<depth<<" (not closed)\n";return 0;}}
    }
   }
   for(int k=q;k<end;k++)if(!bit(touched,nodes[wave[k]].z)){printpath(wave[k]);cout<<"atom missing capture "<<r<<" "<<nodes[wave[k]].z<<"\n";return 0;}
   q=end;
  }
  wave.swap(next);
 }
 cout<<"closed dependency reach "<<nodes.size()<<" (selected proof only; independent full subset replay required)\n";
 for(int r=0;r<N;r++){bool any=false;for(auto v:visited[r].a)any|=v!=0;if(!any)continue;cout<<r;for(int z=0;z<D;z++)if(bit(visited[r],z))cout<<" "<<z;cout<<"\n";}
 return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
