// Unreviewed research test. Independent occupied-subset count for AC_CLOSE.
'use strict'
const {count,screen,check}=require('./test_pair_seventh.js')
const p=[3,13,50,448,3584,28672,98308,393280]
const occupied=p.reduce((a,b)=>a|b,0)
check(occupied,2**19-1)
const bin=[[1]]
for(let i=1;i<=7;i++)bin.push(Array.from({length:i+1},(_,j)=>
 (bin[i-1][j-1]||0)+(bin[i-1][j]||0)))
const rows=[]
for(let x=0;x<=occupied;x++){
 if(!p.every(y=>y&x))continue
 const r=8-x.toString(2).split('1').length+1
 if(r>=0&&r<=7)rows.push([x,r])
}
function misses(q){
 const free=7-(q>>>19).toString(2).split('1').length+1
 let z=0
 for(const [x,r] of rows)if(!(x&q))z+=bin[free][r]||0
 return z
}
check(misses(0),28236)
const capacity=screen(8,[26,p],15,0)
for(const q of capacity){
 const n=26-(q.toString(2).split('1').length-1)
 const z=misses(q)
 check(z,count(8,n,p,q))
 check(Math.max(z,28236-z)<=16384,true)
}
check([rows.length,capacity.length],[10848,58])
// List all counts per column explicitly. No capacity pruning.
const columns=[1,2,4,8,48,64,384,3584,28672,98304,393216]
const sums=Array.from({length:8},()=>new Uint32Array(occupied+1))
for(const [x,r] of rows)sums[r][x]++
for(const a of sums)for(let bit=1;bit<=occupied;bit*=2)
 for(let i=0;i<=occupied;i++)if(i&bit)a[i]+=a[i^bit]
const found=[]
function visit(i,q){
 if(i<columns.length){
  visit(i+1,q)
  for(let b=columns[i];b;b&=b-1){
   q|=b&-b
   visit(i+1,q)
  }
  return
 }
 for(let f=0;f<=7;f++){
  let z=0
  for(let r=0;r<=7-f;r++)z+=sums[r][occupied^q]*bin[7-f][r]
  if(z<=16384&&28236-z<=16384)found.push(q|((2**f-1)<<19))
 }
}
visit(0,0)
check(found.sort((a,b)=>a-b),[...capacity,98304].sort((a,b)=>a-b))
check(misses(98304),12129)
// On H, the new pair replaces 98308 and meets no remaining pool.
// Restrict to exactly one defective there, in either orientation.
const rest=p.filter(x=>x!==98308)
check(rest.some(x=>x&98304),false)
let exact=0
for(let x=0;x<=occupied;x++){
 if((x&98304)||!rest.every(y=>y&x))continue
 const r=7-x.toString(2).split('1').length+1
 exact+=bin[7][r]||0
}
// Contraction permits one free item, including the both-defective case.
const both=28236-12129-2*exact
check([exact,both,exact+both],[7608,891,8499])
check(exact+both>2**13,true)
