from pathlib import Path
s=Path('cow.cpp').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('int main(int argc,char**argv) {',r'''
class RankIndex {
public:
  explicit RankIndex(size_t n=0):bits((n+63)/64,0),prefix(bits.size()+1,0){}
  void set(size_t k) {bits[k/64]|=uint64_t(1)<<(k%64);}
  void seal(){for(size_t k=0;k<bits.size();k++)prefix[k+1]=prefix[k]+__builtin_popcountll(bits[k]);}
  uint32_t position(size_t k)const {
    if(bits.empty())return UINT32_MAX;
    const size_t z=k/64,d=k%64;
    const uint64_t kind=uint64_t(1)<<d;
    if(!(bits[z]&kind))return UINT32_MAX;
    return prefix[z]+__builtin_popcountll(bits[z]&(kind-1));
  }
  size_t size()const{return prefix.back();}
private:
  std::vector<uint64_t> bits;
  std::vector<uint32_t> prefix;
};
int main(int argc,char**argv) {''')
sub('''  std::vector<uint32_t> start,static_parents;
  std::unique_ptr<CheckpointRead> origin;
  std::vector<uint32_t> origin_offset;''','''  std::vector<uint32_t> start;
  std::vector<unsigned char> static_parents;
  RankIndex back;
  std::unique_ptr<CheckpointRead> origin;
  RankIndex original;
  std::vector<uint32_t> origin_offset,origin_keys;''')
sub('''    if(!origin_offset.empty()&&origin_offset[a]){
      auto at=origin_offset[a];''','''    auto i=original.position(a);
    if(i!=UINT32_MAX&&origin_offset[i]){
      auto at=origin_offset[i];''')
sub('''    if(!origin_offset.empty()&&origin_offset[a]){
      origin_offset[a]=0;--origins;''','''    auto i=original.position(a);
    if(i!=UINT32_MAX&&origin_offset[i]){
      origin_offset[i]=0;--origins;''')
sub('    origin_offset.assign(N,0);','    original=RankIndex(N);back=RankIndex(N);')
sub('''    start.assign(N+1,0);''','''    std::vector<uint32_t> count_by_child(N,0);
    audit::require(m<(1u<<24),"too many archived parents for packed indices");
    origin_keys.reserve(m);origin_offset.reserve(m);''')
sub('''      audit::require(a<N&&done[a]&&d>0&&d<=N&&!origin_offset[a],"bad checkpoint witness");
      origin_offset[a]=pos;++origins;''','''      audit::require(a<N&&done[a]&&d>0&&d<=N&&(i==0||origin_keys.back()<a),"bad checkpoint witness");
      original.set(a);origin_keys.push_back(a);origin_offset.push_back(pos);++origins;''')
sub('''        prev=b;audit::require(start[b]<UINT32_MAX,"reverse degree overflow");++start[b];''','''        prev=b;audit::require(count_by_child[b]<UINT32_MAX,"reverse degree overflow");++count_by_child[b];''')
sub('''    uint64_t count=0;
    for(size_t a=0;a<N;a++){
      count+=start[a];audit::require(count<=UINT32_MAX,"reverse edge count exceeds compact range");start[a]=count;
    }
    start[N]=count;static_parents.resize(count);
    for(size_t a=0;a<N;a++)if(origin_offset[a]){
      const auto row=row_at(a);
      for(size_t j=0;j<row.count;j++)static_parents[--start[row.get(j)]]=a;
    }
    audit::require(start.front()==0,"invalid reverse base range");''','''    original.seal();
    audit::require(original.size()==origins,"incomplete archived ranks");
    uint64_t count=0;
    for(size_t a=0;a<N;a++)if(count_by_child[a]){
      count+=count_by_child[a];
      audit::require(count<=UINT32_MAX,"reverse edge count exceeds compact range");
      start.push_back(count);back.set(a);
    }
    std::vector<uint32_t>().swap(count_by_child);
    back.seal();
    audit::require(back.size()==start.size(),"incomplete reverse child ranks");
    start.push_back(count);static_parents.resize(3*count);
    for(uint32_t i=0;i<origin_keys.size();i++){
      const auto row=row_at(origin_keys[i]);
      for(size_t j=0;j<row.count;j++){
       auto q=back.position(row.get(j));audit::require(q!=UINT32_MAX,"missing reverse child rank");
       const size_t k=3ull*(--start[q]);
       static_parents[k]=i;static_parents[k+1]=i>>8;static_parents[k+2]=i>>16;
      }
    }
    audit::require(start.front()==0,"invalid reverse base range");''')
sub('''      const bool old=!start.empty()&&start[a]<start[a+1];''','''      auto r=back.position(a);
      const bool old=r!=UINT32_MAX;''')
sub('''       if(old)parents.insert(parents.end(),static_parents.begin()+start[a],static_parents.begin()+start[a+1]);''','''       if(old){
        parents.reserve(parents.size()+start[r+1]-start[r]);
        for(size_t k=3ull*start[r];k<3ull*start[r+1];k+=3){
         uint32_t v=uint32_t(static_parents[k])|(uint32_t(static_parents[k+1])<<8)|(uint32_t(static_parents[k+2])<<16);
         parents.push_back(origin_keys[v]);
        }
       }''')
Path('sparse.cpp').write_text(s)
