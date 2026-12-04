from pathlib import Path
s=Path('dense.cpp').read_text()
def sub(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y)
s='#include <cstring>\n#include <fcntl.h>\n#include <sys/mman.h>\n#include <sys/stat.h>\n#include <unistd.h>\n'+s
sub('class DirectDependencyMap {',r'''
class CheckpointRead {
public:
    explicit CheckpointRead(const char* path) {
        int f=open(path,O_RDONLY);
        audit::require(f>=0,"cannot open scope checkpoint");
        struct stat st{};
        int status=fstat(f,&st);
        if(status||st.st_size<1){close(f);throw std::runtime_error("checkpoint stat failed");}
        length=st.st_size;
        void* v=mmap(nullptr,length,PROT_READ,MAP_PRIVATE,f,0);
        close(f);audit::require(v!=MAP_FAILED,"cannot map checkpoint");
        p=static_cast<unsigned char*>(v);
        (void)madvise(p,length,MADV_SEQUENTIAL);
    }
    CheckpointRead(const CheckpointRead&)=delete;
    ~CheckpointRead(){if(p)munmap(p,length);}
    void bytes(void* buffer,size_t n){
        audit::require(n<=length-off,"truncated checkpoint");
        std::memcpy(buffer,p+off,n);off+=n;
    }
    uint64_t number(){
        uint64_t z;
        if(sizeof(z)>length-off)throw std::runtime_error("truncated checkpoint integer");
        std::memcpy(&z,p+off,sizeof(z));off+=sizeof(z);
        return z;
    }
    bool end()const{return off==length;}
private:
    unsigned char* p=nullptr;size_t length=0,off=0;
};
class DirectDependencyMap {''')
sub('auto read_int=[](std::istream& in){uint64_t a;in.read(reinterpret_cast<char*>(&a),sizeof(a));audit::require(bool(in),"truncated checkpoint");return a;};','auto read_int=[](CheckpointRead& in){return in.number();};')
sub('    std::ifstream in(resume,std::ios::binary);','    CheckpointRead in(resume);')
sub('auto buf=[&](auto& x){in.read(reinterpret_cast<char*>(x.data()),x.size());audit::require(bool(in),"incomplete mask");};','auto buf=[&](auto& x){in.bytes(x.data(),x.size());};')
sub('&&in.peek()==std::char_traits<char>::eof(),"trailing or missing witnesses"','&&in.end(),"trailing or missing witnesses"')
Path('mapped.cpp').write_text(s)
