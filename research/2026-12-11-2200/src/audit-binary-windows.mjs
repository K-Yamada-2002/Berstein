import assert from 'node:assert/strict';
const S=10n**30n;
// Uniform safe binary CF enclosure from the two periodic extremal formulas.
const J=[366n*S/1000n,733n*S/1000n];
const decimal=s=>{const [a,b='']=s.split('.');assert(b.length<=30);return BigInt(a)*S+BigInt(b.padEnd(30,'0'));};
function bounds([a,b,c,d,n]){
  const f=x=>[a*x+b*S,c*x+d*S];
  const [p,q]=f(J[n%2]); const [r,t]=f(J[1-n%2]);
  return [p*S/q,(r*S+t-1n)/t];
}
function extend([a,b,c,d,n],i){return [b,a+b*i,d,c+d*i,n+1];}
const identity=[1n,0n,0n,1n,0];
const cases=[
 ['4.174458','4.189354'],
 ['4.194998','4.195086'],
 ['4.201585','4.202690'],
 ['4.204981','4.205007'],
 ['4.214999979','4.215000637'],
 ['4.234739','4.235057'],
];
for(const [lower,upper] of cases){
 const L=decimal(lower)-3n*S,U=decimal(upper)-3n*S,todo=[[identity,identity]];
 let visited=0,leaves=0,depth=0;
 while(todo.length){
   const [x,y]=todo.pop();const [a,b]=bounds(x),[c,d]=bounds(y);++visited;
   if(b+d<L||a+c>U){++leaves;continue}
   assert(visited<100000 && Math.max(x[4],y[4])<32);
   // Alternate arm depth, unlike adaptive-width and surd-endpoint search.
   for(const i of [1n,2n])todo.push(x[4]<=y[4]?[extend(x,i),y]:[x,extend(y,i)]);
   depth=Math.max(depth,x[4]+y[4]+1);
 }
 assert(leaves*2===visited+1);
 console.log(JSON.stringify({lower,upper,visited,leaves,depth,excluded_closed_window_in_binary_tail_sum:true}));
}
