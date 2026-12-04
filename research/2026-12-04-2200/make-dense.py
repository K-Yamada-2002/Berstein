from pathlib import Path
s=Path('scope.cpp').read_text()
def sub(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y)
sub('int main(int argc,char**argv) {',r'''
class DirectDependencyMap {
public:
    using W=std::vector<uint32_t>;
    explicit DirectDependencyMap(size_t count):index(count,0) {
        pool.reserve(std::min<size_t>(count/8,3600000));
    }
    W& operator[](size_t a) {
        auto& at=index[a];
        if(!at){
            if(free.empty()){pool.emplace_back();at=pool.size();}
            else {at=free.back();free.pop_back();}
            ++active;
        }
        return pool[at-1];
    }
    W* find(size_t a) {
        return index[a]?&pool[index[a]-1]:nullptr;
    }
    const W& at(size_t a)const {
        audit::require(index[a]!=0,"missing direct dependency");
        return pool[index[a]-1];
    }
    bool count(size_t a)const {return index[a]!=0;}
    void erase(size_t a){
        auto& x=index[a];
        audit::require(x!=0,"missing direct dependency at erase");
        pool[x-1].clear();free.push_back(x);x=0;--active;
    }
    void emplace(size_t a,W data) {
        audit::require(index[a]==0,"duplicate installed witness");
        (*this)[a]=std::move(data);
    }
    size_t size()const{return active;}
private:
    std::vector<uint32_t> index,free;
    std::vector<W> pool;
    size_t active=0;
};
int main(int argc,char**argv) {''')
sub('  std::unordered_map<size_t,W> children,dependents;','  DirectDependencyMap children(N),dependents(N);')
sub('for(const auto& [a,_]:children)ordering.push_back(a);\n    std::sort(ordering.begin(),ordering.end());','''    for(size_t a=0;a<N;++a)if(done[a])ordering.push_back(a);
    audit::require(ordering.size()==children.size(),"incomplete witness ordering");''')
sub('      if(it!=dependents.end()){','      if(it){')
sub('       std::sort(it->second.begin(),it->second.end());','       std::sort(it->begin(),it->end());')
sub('       it->second.erase(std::unique(it->second.begin(),it->second.end()),it->second.end());','       it->erase(std::unique(it->begin(),it->end()),it->end());')
sub('       for(auto p:it->second)if(done[p]){','       for(auto p:*it)if(done[p]){')
sub('auto j=children.find(p);audit::require(j!=children.end(),"missing witness");','auto j=children.find(p);audit::require(j!=nullptr,"missing witness");')
sub('if(std::binary_search(j->second.begin(),j->second.end(),a)){','if(std::binary_search(j->begin(),j->end(),a)){')
sub('       dependents.erase(it);','       dependents.erase(a);')
sub("children.erase(j);","children.erase(p);")
Path('dense.cpp').write_text(s)
