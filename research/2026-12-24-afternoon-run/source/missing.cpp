#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
int main(int argc,char**argv){
 ifstream f(argv[1],ios::binary); auto rd=[&](){uint32_t u;f.read((char*)&u,4);if(!f)throw runtime_error("short");return(int)u;};
 if(rd()!=0x48475a31)throw runtime_error("magic");int N=rd(),W=rd(),D=rd(),S=rd(),dep=rd(),n=rd(),R=2*N*N*W,L=(D+63)/64;
 vector<U>A(size_t(R)*L),B(A.size());
 auto mark=[&](vector<U>&m,int r,int a,int b){if(r<0||r>=R||a<0||a>=b||b>D)throw runtime_error("band");for(int t=a;t<b;){int w=t/64,j=t%64,h=min(b,(w+1)*64)-w*64;U low=~U(0)<<j,high=h==64?~U(0):((U(1)<<h)-1);m[size_t(r)*L+w]|=low&high;t=w*64+h;}};
 for(int k=0;k<n;k++){int r=rd(),nt=rd(),nd=rd();for(int j=0;j<nt;j++){int a=rd(),b=rd();mark(A,r,a,b);mark(B,r,a,b);}for(int j=0;j<nd;j++){int rr=rd(),a=rd(),b=rd();mark(B,rr,a,b);}}
 if(f.peek()!=EOF)throw runtime_error("trailing");
 ofstream wanted(argv[2]),missing(argv[3]);long long ma=0,wa=0,rows=0;
 auto bit=[&](vector<U>&m,int r,int a){return(m[size_t(r)*L+a/64]>>(a%64))&1;};
 for(int r=0;r<R;r++){int start=-1;bool has=false;for(int a=0;a<=D;a++){bool w=a<D&&bit(B,r,a);if(w){wa++;if(!bit(A,r,a)){missing<<r<<" "<<a<<"\n";ma++;has=true;}if(start<0)start=a;}else if(start>=0){wanted<<start<<" "<<a<<" ";start=-1;}}wanted<<"\n";rows+=has;}
 cerr<<ma<<" missing atoms "<<rows<<" rows; "<<wa<<" wanted\n";
}
