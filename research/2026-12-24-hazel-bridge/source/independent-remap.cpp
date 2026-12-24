#include <bits/stdc++.h>
using namespace std;using U=uint32_t;
int main(int argc,char**argv){if(argc!=3)return 1;ifstream x(argv[1],ios::binary),y(argv[2],ios::binary);
 auto read=[](istream&f){U z;f.read((char*)&z,4);if(!f)throw runtime_error("short");return z;};
 auto eq=[](U x,U y){if(x!=y)throw runtime_error("mismatch");};
 vector<U>a(7),b(7);for(auto&v:a)v=read(x);for(auto&v:b)v=read(y);
 eq(a[0],0x48475a31);eq(b[0],a[0]);eq(a[1],53);eq(b[1],57);for(int i=2;i<7;i++)eq(a[i],b[i]);U W=a[2];
 auto ref=[&](U r){U g=r/W,k=r%W;U s=g%2,i=(g/2)/53,j=(g/2)%53;if(i>=53)throw runtime_error("row");return (2*(i*57+j)+s)*W+k;};
 uint64_t target=0,donors=0;
 for(U k=0;k<a[6];k++){eq(ref(read(x)),read(y));U nt=read(x),nd=read(x);eq(nt,read(y));eq(nd,read(y));target+=nt;donors+=nd;
  for(U j=0;j<2*nt;j++)eq(read(x),read(y));
  for(U j=0;j<nd;j++){eq(ref(read(x)),read(y));eq(read(x),read(y));eq(read(x),read(y));}
 }
 if(x.peek()!=EOF||y.peek()!=EOF)throw runtime_error("trailing");
 cout<<a[6]<<" blocks, "<<target<<" target ranges, "<<donors<<" donor ranges mapped exactly; D="<<a[3]<<endl;
}
