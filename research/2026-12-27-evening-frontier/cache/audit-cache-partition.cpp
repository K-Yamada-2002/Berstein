#include <algorithm>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <vector>
using namespace std;
void ck(bool b,const char*p){if(!b)throw runtime_error(p);}
vector<int> rows(const char*p){ifstream f(p);ck(bool(f),"rows input");vector<int> out;string line;while(getline(f,line)){istringstream s(line);int r;ck(bool(s>>r)&&r>=0,"row");out.push_back(r);}ck(f.eof(),"EOF");sort(out.begin(),out.end());ck(adjacent_find(out.begin(),out.end())==out.end(),"duplicate rows");return out;}
int main(int argc,char**argv)try{
 ck(argc==5,"targets unfinished delta depdir");auto target=rows(argv[1]),unfinished=rows(argv[2]),delta=rows(argv[3]);vector<int> done;long long spans=0;
 for(auto p:filesystem::directory_iterator(argv[4]))if(p.path().filename().string().starts_with("dep.")){
  ifstream f(p.path(),ios::binary);ck(bool(f),"dep");int r,n;uint64_t pos=0,size=filesystem::file_size(p.path());
  while(pos<size){ck(bool(f.read((char*)&r,4).read((char*)&n,4))&&r>=0&&n>=0&&n<=10000000,"dep header");done.push_back(r);spans+=n;pos+=8+20ULL*n;ck(pos<=size,"dep extent");f.seekg(pos);ck(bool(f),"seek");}
 }
 sort(done.begin(),done.end());ck(adjacent_find(done.begin(),done.end())==done.end(),"duplicate completed");vector<int> join;set_union(done.begin(),done.end(),unfinished.begin(),unfinished.end(),back_inserter(join));
 ck(join==target&&done.size()+unfinished.size()==target.size(),"target partition");
 ck(includes(done.begin(),done.end(),delta.begin(),delta.end()),"delta outside completed");
 cout<<"{\"targets\":"<<target.size()<<",\"completed\":"<<done.size()<<",\"unfinished\":"<<unfinished.size()<<",\"trimmed\":"<<delta.size()<<",\"captured_atom_spans\":"<<spans<<",\"partition_exact\":true}\n";return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
