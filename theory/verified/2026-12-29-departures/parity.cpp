// Independent parity and strict descent check.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
using namespace std;
using Num=int64_t;
using Big=__int128;
constexpr Num D=Num(1)<<60;
constexpr Big Square=Big(D)*D;
struct I{
    Num l,h;
    I add(int k)const{
        return {Num(Square/(D*k+h)),1+Num((Square-1)/(D*k+l))};
    }
};
I twos;
int n;
array<int,32> d{};
array<I,16> lefts;
int single,both,closeCases,extra;
string word(){
    string s;
    for(int i=0;i<n;i++)s+=char('0'+d[i]);
    return s;
}
// Compare the last complete period and the optional inserted digit
// against an enclosure of the original maximum.
void descent(I maximum){
    Num excess=4*D;
    for(int digit:{0,1,3}){
        for(int j=0;j<n;j++){
            I right=twos;
            I peak{};
            if(digit!=0){
                if(digit==3)peak={3*D+lefts[j].l+right.l,3*D+lefts[j].h+right.h};
                right=right.add(digit);
            }
            for(int z=n+j-1;z>=j;z--){
                if(d[z]==3){
                    peak.l=max(peak.l,3*D+lefts[z%n].l+right.l);
                    peak.h=max(peak.h,3*D+lefts[z%n].h+right.h);
                }
                right=right.add(d[z]);
            }
            if(!digit)excess=min(excess,peak.l-maximum.h);
            if(peak.h<maximum.l){
                if(digit){
                    if(excess<=0)throw runtime_error("plain cut inconclusive");
                    extra++;
                    cout<<"extra "<<word()<<" position "<<j<<" digit "<<digit
                        <<" plain_excess "<<excess<<" slack "<<maximum.l-peak.h<<endl;
                }
                return;
            }
        }
    }
    throw runtime_error("no descent");
}
Num continuant(int j,int count){
    Num a=0,b=1;
    for(int i=0;i<count;i++){
        Num s=b;
        b=b*d[i+j]+a;
        a=s;
    }
    return b;
}
void consider(){
    for(int i=1;i<n;i++){
        int j=0;
        while(j<n&&d[i+j]==d[j])++j;
        if(j==n||d[i+j]>d[j])return;
    }
    Num denominators[2]={D,D};
    for(int i=0;i<n;i++)
        denominators[i%2]=min(denominators[i%2],continuant(i+1,n-1));
    Num q=min(denominators[0],denominators[1]);
    Num tr=continuant(0,n)+(n==1?0:continuant(1,n-2));
    Big disc=Big(tr)*tr+(n%2?4:-4);
    if(100*disc<1681*Big(q)*q || 1000000*disc>Big(4312)*4312*q*q)return;
    if(n%2||denominators[0]==denominators[1]){
        both++;
        return;
    }
    single++;
    int color=denominators[0]<denominators[1]?0:1;
    I r{0,D};
    for(int i=0;i<56;i+=n)
        for(int j=0;j<n;j++)r=r.add(d[j]);
    for(int j=0;j<n;j++){
        lefts[j]=r;
        r=r.add(d[j]);
    }
    r={0,D};
    for(int i=0;i<56;i+=n)
        for(int j=n-1;j>=0;j--)r=r.add(d[j]);
    I peaks[2]{};
    for(int j=n-1;j>=0;j--){
        peaks[j%2].l=max(peaks[j%2].l,d[j]*D+lefts[j].l+r.l);
        peaks[j%2].h=max(peaks[j%2].h,d[j]*D+lefts[j].h+r.h);
        r=r.add(d[j]);
    }
    auto b=peaks[color],a=peaks[1-color];
    Num small=b.l-a.h,big=b.h-a.l;
    if(small<=0)throw runtime_error("no separation");
    if(Big(10000)*big<=D)closeCases++;
    else if(Big(10000)*small<=D)throw runtime_error("ambiguous gap");
    descent(b);
}
int main(){
    twos={0,D};
    for(int i=0;i<56;i++)twos=twos.add(2);
    int count=1;
    for(n=1;n<=16;n++){
        single=both=closeCases=extra=0;
        d[0]=d[n]=3;
        for(int k=0;k<count;k++){
            int v=k;
            for(int j=1;j<n;j++){
                d[j]=d[j+n]=1+v%3;
                v/=3;
            }
            consider();
        }
        count*=3;
        cout<<"length "<<n<<" single "<<single<<" both "<<both<<" close "<<closeCases
            <<" extra "<<extra<<endl;
    }
}
