// Checkpoints keep the old byte format. Only the live representation changes.
class PackedWitness {
  std::unique_ptr<uint8_t[]> data;
  uint32_t n=0;
  static uint32_t read(const uint8_t*& p) {
    uint32_t z=0;unsigned sh=0;
    for(;;){uint8_t b=*p++;z|=uint32_t(b&127)<<sh;if(!(b&128))return z;sh+=7;}
  }
 public:
  PackedWitness()=default;
  template<class I> PackedWitness(I first,I last){
    uint32_t prev=0;std::vector<uint8_t> temp;
    for(auto i=first;i!=last;++i){auto v=uint32_t(*i);uint32_t d=v-prev;prev=v;
      while(d>127){temp.push_back(uint8_t(d&127)|128);d>>=7;}
      temp.push_back(uint8_t(d));++n;
    }
    data=std::make_unique<uint8_t[]>(temp.size());
    std::copy(temp.begin(),temp.end(),data.get());
  }
  class It {
    const uint8_t* p=nullptr;uint32_t left=0,pos=0;
   public:
    It()=default;
    It(const uint8_t* s,uint32_t n):p(s),left(n){if(left)pos=read(p);}
    uint32_t operator*()const{return pos;}
    bool operator!=(const It& x)const{return left!=x.left;}
    It& operator++(){if(--left)pos+=read(p);return *this;}
  };
  It begin()const{return It(data.get(),n);}
  It end()const{return It();}
  size_t size()const{return n;}
  bool contains(uint32_t x)const{for(auto z:*this){if(z==x)return true;if(z>x)break;}return false;}
};
