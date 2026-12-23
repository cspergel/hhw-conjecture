// Research tests for AC_BRANCH.md.
'use strict'
const {child,screen,count,fail,cache,check}=require('./test_pair_seventh.js')
// Cross-check capacities from exact occupied supports, independently
// of the recursive query generator and its inclusion-exclusion counts.
function capacity(parent){
 const [n,p]=parent
 const width=Math.max(...p.map(x=>32-Math.clz32(x)))
 const free=n-width
 function binom(n,k){
  if(k<0||n<k)return 0
  let a=1
  for(let i=1;i<=k;i++)a=a*(n-i+1)/i
  return a
 }
 const hist=Array.from({length:free+1},()=>new Int32Array(2**width))
 for(let s=0;s<2**width;s++){
  if(!p.every(x=>x&s))continue
  const k=8-s.toString(2).replace(/0/g,'').length
  for(let f=0;f<=free;f++)hist[f][s]=binom(free-f,k)
 }
 // Sum over all submasks of the complement of an occupied query.
 for(const h of hist)for(let b=1;b<h.length;b*=2)
  for(let i=b;i<h.length;i++)if(i&b)h[i]+=h[i-b]
 const full=2**width-1,total=hist[0][full]
 check(total,count(8,...parent))
 const splits=[]
 for(let q=0;q<=full;q++){
  let duplicate=false
  for(let i=1;i<=full&&!duplicate;i*=2)if(q&i)
   for(let j=1;j<i;j*=2)
    if(!(q&j)&&p.every(x=>!!(x&i)===!!(x&j))){duplicate=true;break}
  if(duplicate)continue
  for(let f=0;f<=free;f++){
   const m=hist[f][full^q]
   if(Math.max(m,total-m)>32768)continue
   const mask=q+(2**f-1)*2**width
   check(m,count(8,...child(parent,mask,'M')))
   splits.push(mask)
  }
 }
 const filtered=splits.filter(q=>!['M','H'].some(t=>fail(8,child(parent,q,t),15,0)))
 check(filtered.sort((a,b)=>a-b),screen(8,parent,16,0).sort((a,b)=>a-b))
 return [splits.length,filtered.length]
}
const one=[26,[3,13,50,448,3584,28672]]
const u=child(one,98308,'H')
check(count(8,...u),50058)
check(capacity(u),[64,61])

function sort(a){return a.slice().sort((x,y)=>x-y)}
function verifyOrbit(state,query,expected,swaps){
 let orbit=new Set([query])
 for(const pairs of swaps){
  function image(x){
   for(const [a,b] of pairs)if(!!(x&a)!==!!(x&b))x^=a|b
   return x
  }
  check(sort(state[1].map(image)),sort(state[1]))
  for(const v of [...orbit])orbit.add(image(v))
 }
 check(sort([...orbit]),sort(expected))
 return expected
}
const ends=[[1,2],[4,16],[8,32]]
const triples=[[[64,512],[128,1024],[256,2048]],[[64,4096],[128,8192],[256,16384]]]

const reps=[24,131096,72,32776,163848,917512,80,32784,393232,917520,32832,393280,425984,1966080]
const menu=[1,48,163856,...verifyOrbit(u,131136,[131136,131584,135168],triples)]
for(const q of reps){
 if(q&64)menu.push(...verifyOrbit(u,q,[q,q-64+512,q-64+4096],triples))
 else menu.push(q)
}
check(menu.length,28)
check(sort(screen(8,u,16,6)),sort(menu))
check(child(u,1,'H')[1].includes(1),true)
check(count(7,25,[50,448,3584,28672,98308]),25920)
check(fail(8,child(u,163856,'H'),15,7),true)
cache.clear()
check(fail(8,child(u,131136,'M'),15,7),true)
cache.clear()
const p=child(u,48,'H')[1]
check(p,[3,48,13,448,3584,28672,98308])
check(p.filter(x=>x&48),[48])
const v=[25,p.filter(x=>x!==48)]
check(count(7,...v),13824)
check(screen(7,v,14,7),[])
for(const q of reps){
 check(q&7,0)
 for(const x of u[1])check((q&x).toString(2).replace(/0/g,'').length<=1,true)
}
