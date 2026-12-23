// Research tests for CD_BRANCH.md.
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
const u=child(one,98368,'H')
check(count(8,...u),54750)
check(capacity(u),[37,35])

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

const edge=[[128,32768],[256,65536]]
const expected=[20,1966080,
 ...verifyOrbit(u,132,[132,144,32772,32784],[edge,ends]),
 ...verifyOrbit(u,393220,[393220,393232],[ends]),
 ...verifyOrbit(u,393344,[393344,425984],[edge])]
check(sort(screen(8,u,16,6)),sort(expected))
check(count(8,...child(u,20,'H')),29283)
check(fail(8,child(u,20,'H'),15,7),true)
cache.clear()
check(screen(8,child(u,132,'M'),15,7),[])
cache.clear()
check(screen(8,child(u,1966080,'M'),15,7),[])
cache.clear()
const target=[21,[3,5,96,8224,26,896,7168]]
for(const [a,b,options] of [[393220,16448,[16448]],[393344,16388,[16388,16400]]]){
 const v=child(u,a,'M')
 check(screen(8,v,15,7),options)
 if(options.length>1)verifyOrbit(v,b,options,[ends])
 check(child(v,b,'M'),target)
 cache.clear()
}
check(count(8,...target),12705)
check(screen(8,target,14,7),[])
