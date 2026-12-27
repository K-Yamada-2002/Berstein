// Convert finer parent-atom captures into conservative whole-row
// dependency records. Only used to preserve the previous cache interface.
#include <algorithm>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <tuple>
#include <vector>
#include <stdexcept>
using namespace std;
struct Span{int row,lo,hi;};
void ck(bool b,const char*p){if(!b)throw runtime_error(p);}
int main(int argc,char**argv)try{
 ck(argc==3,"atom-cache-dir row-cache-dir");filesystem::create_directories(argv[2]);long long rows=0,inputs=0,outputs=0;
 for(auto p:filesystem::directory_iterator(argv[1]))if(p.is_regular_file()&&p.path().filename().string().starts_with("dep.")){
  ifstream in(p.path(),ios::binary);ofstream out(filesystem::path(argv[2])/p.path().filename(),ios::binary);ck(bool(in)&&bool(out),"open");
  int r,n;while(in.read((char*)&r,4)){
   ck(bool(in.read((char*)&n,4))&&r>=0&&n>=0&&n<=10000000,"header");vector<Span> v;v.reserve(n);
   for(int i=0;i<n;i++){int x,a,b,l,h;ck(bool(in.read((char*)&x,4).read((char*)&a,4).read((char*)&b,4).read((char*)&l,4).read((char*)&h,4))&&x>=0&&0<=a&&a<b&&b<=208&&0<=l&&l<h&&h<=208,"span");v.push_back({x,a,b});}
   sort(v.begin(),v.end(),[](auto a,auto b){return tie(a.row,a.lo,a.hi)<tie(b.row,b.lo,b.hi);});vector<Span> m;
   for(auto x:v)if(!m.empty()&&m.back().row==x.row&&x.lo<=m.back().hi)m.back().hi=max(m.back().hi,x.hi);else m.push_back(x);
   int k=m.size();out.write((char*)&r,4).write((char*)&k,4);for(auto x:m)out.write((char*)&x.row,4).write((char*)&x.lo,4).write((char*)&x.hi,4);
   rows++;inputs+=n;outputs+=k;
  }ck(in.eof()&&in.gcount()==0&&bool(out),"complete");
 }cerr<<"rows "<<rows<<" atom spans "<<inputs<<" merged row spans "<<outputs<<"\n";return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
