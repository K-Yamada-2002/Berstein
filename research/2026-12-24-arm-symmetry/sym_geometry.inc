// Exact involution on dyadic triangle keys: reflection for sign+, half-turn
// for sign-. In sign+ use opposite diagonals on swapped coarse cells,
// avoiding a four-triangle-per-rectangle blowup.
bool rise(int i,int j,int s,int q){return s||i<j||(i==j&&q<Q/2);}
Tri localtri(int q,int z,int t,bool rising){
 double a=q,b=z;
 if(rising)return triangle(q,z,t);
 if(!t)return {{{a,b},{a+1,b},{a,b+1}}};
 return {{{a+1,b},{a+1,b+1},{a,b+1}}};
}
Tri symtri(long g,int q,int z,int t){
 int s=g%2;g/=2;int j=g%A,i=g/A;return localtri(q,z,t,rise(i,j,s,q));
}
int mirrornode[2][2][2][1<<SHIFT];
bool sameTri(const Tri&T,const Tri&U){for(auto p:T)if(none_of(U.begin(),U.end(),[&](auto q){return p.x==q.x&&p.y==q.y;}))return false;return true;}
Tri swapLocal(Tri T,int s){for(auto&p:T){p.x=1-p.x;if(s)p.y=1-p.y;}return T;}
void fillnodes(int s,bool rising,int t,Tri T,Tri U,int n,int m){
 assert(sameTri(swapLocal(T,s),U));mirrornode[s][rising][t][n]=m;
 if(4*n+3>=(1<<SHIFT))return;
 auto V=divide(T),W=divide(U);
 for(int k=0;k<4;k++){
  Tri X=swapLocal(V[k],s);int j=0;for(;j<4;j++)if(sameTri(X,W[j]))break;assert(j<4);
  fillnodes(s,rising,t,V[k],W[j],4*n+k,4*m+j);
 }
}
void initnodes(){
 assert(Q%2==0);
 for(int s=0;s<2;s++)for(int r=0;r<2;r++)for(int t=0;t<2;t++){
  if(s&&!r)continue;
  fillnodes(s,r,t,localtri(0,0,t,r),localtri(0,0,s?1-t:t,s?true:!r),1,1);
 }
}
long mirror_actual(long b){
 Cell B=dec(b);return id(gid(B.j,B.i,B.s),Q-1-B.q,B.s?Z-1-B.z:B.z,B.s?1-B.t:B.t);
}
long mirror(long k){
 long b=base(k);Cell B=dec(actual(b));long mb=sb(mirror_actual(actual(b)),rb(b),lb(b));
 int n=mirrornode[B.s][rise(B.i,B.j,B.s,B.q)][B.t][node(k)];assert(n>0);
 return key(mb,n);
}
long canon(long k){long m=mirror(k);assert(mirror(m)==k);return min(k,m);}
