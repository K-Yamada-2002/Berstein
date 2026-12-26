#define main discovery_program_main
#include "compressed-opt.cpp"
#undef main
int main(){
 mt19937 rng(6142026);
 for(int i=0;i<1200;i++){
    int n=rng()%31; U key=0;string w;
    for(int j=0;j<n;j++){int d=1+rng()%3;w+='0'+d;key=(key<<2)+U(j%2?d-1:3-d);}
    auto z=grid_bounds(key,n);
    cout<<"{\"word\":\""<<w<<"\",\"grid\":["<<z.lowerFloor<<","<<z.lowerCeil<<","<<z.upperFloor<<","<<z.upperCeil<<"]}\n";
 }
}
