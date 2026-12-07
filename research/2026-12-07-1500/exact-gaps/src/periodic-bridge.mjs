import fs from 'node:fs'
import assert from 'node:assert/strict'
const S=10n**55n,J=[S/4n,4n*S/5n],V=S*S
const divup=(a,b)=>(a+b-1n)/b
const rev=w=>[...w].reverse().join('')
const phase=(w,k)=>w.slice(k)+w.slice(0,k)
function bridge(P) {
  for(let k=0;k<P.length;k++)if(phase(P,k)===rev(P))return P.slice(0,k)
  return null
}
function pred(w,i,n){let p=w.length;return Array.from({length:n},(_,k)=>w[(i+(p-1-(k%p)))%p]).join('')}
function succ(w,i,n){let p=w.length;return Array.from({length:n},(_,k)=>w[(i+k+1)%p]).join('')}
function box(w){
 let [x,y]=J
 for(let i=w.length-1;i>=0;i--){let d=BigInt(w[i])*S;[x,y]=[V/(d+y),divup(V,d+x)]}
 return [x,y]
}
function maximum(w,n){
 let lo=0n,hi=0n
 for(let i=0;i<w.length;i++){
  let a=box(pred(w,i,n)), b=box(succ(w,i,n)), c=BigInt(w[i])*S
  lo=lo>a[0]+b[0]+c?lo:a[0]+b[0]+c; hi=hi>a[1]+b[1]+c?hi:a[1]+b[1]+c
 }
 return [lo,hi]
}
let results=[]
for(const f of process.argv.slice(2)) {
 let data=JSON.parse(fs.readFileSync(f,'utf8'))
 let endpoints=data.map(side=>side.map(o=>{
  if(!o.certified)return {certified:false}
  let [[p,P],[q,Q]]=o.exact_arms
  let a=bridge(P),b=bridge(Q)
  if(a===null||b===null)return {certified:false,reason:'a period is not reversible'}
  let U=box(p+P.repeat(80)),V=box(q+Q.repeat(80)),bounds=[U[0]+V[0]+3n*S,U[1]+V[1]+3n*S]
  let checks=[]
  for(let n of [4,8,16]){
   let w=rev(p+P.repeat(n))+'3'+q+Q.repeat(n), cy=w+b+rev(w)+a
   // Include enough complete periods at either splice so that any fixed
   // radius around the inserted bridge is eventually entirely periodic.
   assert((Q.repeat(n)+b+rev(Q).repeat(n))===Q.repeat(2*n+1).slice(0,2*n*Q.length+b.length))
   assert((P.repeat(n)+a+rev(P).repeat(n))===P.repeat(2*n+1).slice(0,2*n*P.length+a.length))
   let [l,h]=maximum(cy,90)
   let diff=[l-bounds[1],h-bounds[0]].map(x=>x<0n?-x:x)
   let absBound=diff[0]>diff[1]?diff[0]:diff[1]
   assert(absBound<S/10n**8n)
   let eps=Number(absBound)/Number(S)
   checks.push({copies:n,cycle_length:cy.length,delta_bound:eps})
  }
  return {certified:true,left_splice:a,right_splice:b,periods:[P,Q],checks}
 }))
 results.push({file:f,endpoints})
}
console.log(JSON.stringify(results,null,2))
