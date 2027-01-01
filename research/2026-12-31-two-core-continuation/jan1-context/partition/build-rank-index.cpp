#include <fstream>
#include <vector>
#include <string>
#include <iostream>
#include <cstdint>
#include <cstdlib>
#include <filesystem>
#include <cassert>
using namespace std;
int main(){
 const string root="../rescache/state/",out="rank-index/";
 std::filesystem::create_directory(out);
 auto write=[](string p,const vector<uint32_t>&v){ofstream f(p,ios::binary);f.write(reinterpret_cast<const char*>(v.data()),v.size()*4);assert(f.good());};
 vector<uint32_t> r;string s;uint64_t off=0;ifstream f(root+"rows");
 while(getline(f,s)){assert(off<UINT32_MAX);r.push_back(off);off+=s.size()+1;}
 assert(r.size()==1478232&&off==std::filesystem::file_size(root+"rows"));
 write(out+"rows.idx",r);
 for(string name:{"lowres","bres"}){
  vector<uint32_t> ids[19],offs[19];ifstream file(root+name);off=0;
  while(getline(file,s)){
   char *end;int p=strtol(s.c_str(),&end,10),i=strtol(end,&end,10);
   assert(p>=1&&p<=18&&i>=0&&i<1478232&&off<UINT32_MAX);
   assert(ids[p].empty()||ids[p].back()<unsigned(i));ids[p].push_back(i);offs[p].push_back(off);off+=s.size()+1;
  }
  assert(off==std::filesystem::file_size(root+name));
  for(int p=1;p<=18;++p) if(!ids[p].empty()){
   write(out+to_string(p)+".ids",ids[p]);write(out+to_string(p)+".offs",offs[p]);
  }
  ofstream f(out+name+".done");f<<"complete\n";
 }
}
