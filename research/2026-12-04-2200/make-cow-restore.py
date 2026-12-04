from pathlib import Path
s=Path('csr.cpp').read_text()
m=Path('mapped.cpp').read_text().split('class CheckpointRead {',1)[1].split('class DirectDependencyMap {',1)[0]
m=m.replace('    bool end()const{return off==length;}', '''    bool end()const{return off==length;}
    size_t position() const {return off;}
    size_t size() const {return length;}
    uint64_t fixed(size_t offset) const {
        uint64_t out;
        if(sizeof(out)>length||offset>length-sizeof(out))
            throw std::runtime_error("truncated original dependency");
        std::memcpy(&out,p+offset,sizeof(out));return out;
    }''')
s='#include <cstring>\n#include <fcntl.h>\n#include <sys/mman.h>\n#include <sys/stat.h>\n#include <unistd.h>\n#include <memory>\n'+s
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('int main(int argc,char**argv) {','class CheckpointRead {'+m+'int main(int argc,char**argv) {')
sub('  std::vector<uint32_t> start,static_parents;', '''  std::vector<uint32_t> start,static_parents;
  std::unique_ptr<CheckpointRead> origin;
  std::vector<uint32_t> origin_offset;
  size_t origins=0;
  struct View {
   const W* live;
   const CheckpointRead* archive;
   size_t start,count;
   uint32_t get(size_t k)const {
      if(live)return (*live)[k];
      return archive->fixed(start+8*k);
   }
   bool contains(uint32_t x)const {
      size_t l=0,r=count;
      while(l<r){auto m=(l+r)/2;if(get(m)<x)l=m+1;else r=m;}
      return l<count&&get(l)==x;
   }
  };
  auto row_at=[&](size_t a)->View {
    if(!origin_offset.empty()&&origin_offset[a]){
      auto at=origin_offset[a];
      return {nullptr,origin.get(),size_t(at)+8,origin->fixed(at)};
    }
    const auto& q=children.at(a);
    return {&q,nullptr,0,q.size()};
  };
  auto row_remove=[&](size_t a){
    if(!origin_offset.empty()&&origin_offset[a]){
      origin_offset[a]=0;--origins;
    }else children.erase(a);
  };
  auto witness_count=[&](){return origins+children.size();};''')
sub('auto read_int=[](std::istream& in){uint64_t a;in.read(reinterpret_cast<char*>(&a),sizeof(a));audit::require(bool(in),"truncated checkpoint");return a;};','auto read_int=[](CheckpointRead& in){return in.number();};')
sub('    std::ifstream in(resume,std::ios::binary);','''    origin=std::make_unique<CheckpointRead>(resume);auto& in=*origin;
    audit::require(in.size()<UINT32_MAX,"archive too large for offset index");
    origin_offset.assign(N,0);''')
sub('auto buf=[&](auto& x){in.read(reinterpret_cast<char*>(x.data()),x.size());audit::require(bool(in),"incomplete mask");};','auto buf=[&](auto& x){in.bytes(x.data(),x.size());};')
sub('    for(size_t i=0;i<m;i++){\n      auto a=read_int(in),d=read_int(in);\n      audit::require(a<N&&done[a]&&d>0&&d<=N&&!children.count(a),"bad checkpoint witness");\n      auto& c=children[a];c.reserve(d);\n      for(size_t j=0;j<d;j++){auto b=read_int(in);audit::require(b<N&&v.alive[b]&&(!j||c.back()<b),"bad checkpoint dependency");c.push_back(b);audit::require(start[b]<UINT32_MAX,"reverse degree overflow");++start[b];}\n    }','''    for(size_t i=0;i<m;i++){
      auto a=read_int(in),pos=in.position(),d=read_int(in);
      audit::require(a<N&&done[a]&&d>0&&d<=N&&!origin_offset[a],"bad checkpoint witness");
      origin_offset[a]=pos;++origins;
      uint32_t prev=0;
      for(size_t j=0;j<d;j++){
        auto b=read_int(in);audit::require(b<N&&v.alive[b]&&(!j||prev<b),"bad checkpoint dependency");
        prev=b;audit::require(start[b]<UINT32_MAX,"reverse degree overflow");++start[b];
      }
    }''')
sub('&&in.peek()==std::char_traits<char>::eof(),"trailing or missing witnesses"','&&in.end(),"trailing or missing witnesses"')
sub('    for(const auto& [a,row]:children)for(auto b:row)static_parents[--start[b]]=a;','''    for(size_t a=0;a<N;a++)if(origin_offset[a]){
      const auto row=row_at(a);
      for(size_t j=0;j<row.count;j++)static_parents[--start[row.get(j)]]=a;
    }''')
sub('    std::vector<size_t> ordering;for(const auto& [a,_]:children)ordering.push_back(a);\n    std::sort(ordering.begin(),ordering.end());write_int(out,ordering.size());\n    for(auto a:ordering){const auto& c=children.at(a);write_int(out,a);write_int(out,c.size());for(auto b:c)write_int(out,b);}','''    write_int(out,witness_count());
    size_t rows=0;
    for(size_t a=0;a<N;a++)if(done[a]){
      auto c=row_at(a);++rows;
      write_int(out,a);write_int(out,c.count);
      for(size_t j=0;j<c.count;j++)write_int(out,c.get(j));
    }
    audit::require(rows==witness_count(),"incomplete archived witness serialization");''')
sub('<<",\\"witnesses\\":"<<children.size()', '<<",\\"witnesses\\":"<<witness_count()')
sub('''        auto j=children.find(p);audit::require(j!=children.end(),"missing witness");
        if(std::binary_search(j->second.begin(),j->second.end(),a)){
          done[p]=0;solved_prefer(p,false);children.erase(j);reopened++;add(p);''','''        if(row_at(p).contains(a)){
          done[p]=0;solved_prefer(p,false);row_remove(p);reopened++;add(p);''')
sub('    for(auto b:children.at(a))if(!used[b]){used[b]=1;reach.push_back(b);}', '''    auto c=row_at(a);
    for(size_t j=0;j<c.count;j++){auto b=c.get(j);if(!used[b]){used[b]=1;reach.push_back(b);}}''')
Path('cow.cpp').write_text(s)
