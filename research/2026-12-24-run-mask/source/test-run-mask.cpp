#include <bits/stdc++.h>
using namespace std;
struct Band {int a,b;}; using Row=vector<Band>;
#include "run-mask.hpp"
int main(){mt19937 rng(824716);for(int D:{1,36,208,416,3328,6656}){
 Row a,b;vector<bool>A(D),B(D);
 auto compare=[&](const Row& r,const vector<bool>& v){int last=-1;for(auto z:r){assert(z.a>=0&&z.a<z.b&&z.b<=D&&z.a>last);last=z.b;}for(int i=0;i<D;i++)assert(row_contains(r,i,i+1)==v[i]);};
 for(int n=0;n<25000;n++){
  int l=rng()%D,h=l+1+rng()%(D-l);int choice=rng()%2;
  Row&r=choice?a:b;auto &v=choice?A:B;
  int miss=0;for(int i=l;i<h;i++)miss+=!v[i];
  assert(row_missing(r,l,h)==miss);assert(row_overlaps(r,l,h)==(miss!=h-l));
  if(rng()%2){assert(row_add(r,l,h)==(miss!=0));for(int i=l;i<h;i++)v[i]=true;}
  else{row_subtract(r,l,h);for(int i=l;i<h;i++)v[i]=false;}
  if(n%17==0){compare(a,A);compare(b,B);vector<bool>I(D),X(D);bool subset=true;for(int i=0;i<D;i++){I[i]=A[i]&&B[i];X[i]=A[i]&&!B[i];if(X[i])subset=false;}compare(row_intersect(a,b),I);compare(row_difference(a,b),X);assert(row_subset(a,b)==subset);}
 }
 cout<<D<<" 25000 operations PASS"<<endl;
 }}
