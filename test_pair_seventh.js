// Unreviewed research test for PAIR_SEVENTH.md. No external dependencies.
'use strict'
const B=Array.from({length:28},(_,n)=>Array.from({length:10},(_,k)=>{let x=1;for(let i=1;i<=k;i++) x=x*(n-i+1)/i;return x}))
function bits(x){let s=0;for(;x;x&=x-1)s++;return s}
function count(k,n,p,q=0,i=p.length){if(n<k||k<0)return 0;if(!i)return B[n][k];const x=p[--i]&~q;return !x?0:count(k,n,p,q,i)-count(k,n-bits(x),p,q|x,i)}
function reduce(p){
 let a=[],b=0
 for(let x of p.slice().sort((x,y)=>bits(x)-bits(y)||x-y))if(!a.some(y=>(x&y)==y)){a.push(x);b|=x}
 return a.map(x=>{let v=0,j=1;for(let t=b;t;t&=t-1,j*=2)if(x&t&-t)v+=j;return v})
}
function child([n,p],q,t){return t=='M'?[n-bits(q),reduce(p.map(x=>x&~q))]:[n,reduce([...p,q])]}
let cache=new Map()
function fail(k,[n,p],h,d){
 const z=count(k,n,p)
 if(z<=1)return false
 if(z>2**h)return true
 for(let a of p)if(bits(a)<=2&&p.every(b=>a==b||!(a&b)))return fail(k-1,[n-1,reduce(p.filter(b=>b!=a))],h+1-bits(a),d)
 if(!d)return false
 let key=[k,n,h,d,...p].join(',')
 if(cache.has(key))return cache.get(key)
 let f=screen(k,[n,p],h,d-1,true).length==0
 if(cache.size>400000)cache.clear()
 cache.set(key,f);return f
}
function screen(k,[n,p],h,d,first=false){
 let cap=2**(h-1),total=count(k,n,p),res=[]
 if(total>2*cap)return []
 let groups=new Map()
 for(let i=1;i<2**n;i*=2){
 let c=0;for(let x of p)c=c*2+Number(!!(x&i))
 groups.set(c,(groups.get(c)||0)|i)
 }
 let a=[...groups.values()]
 function visit(j,q){
 for(;j<a.length;j++){
 let r=q
 for(let t=a[j];t;t&=t-1){
 r|=t&-t
 let m=n-bits(r),z=count(k,m,p,r)
 if(!z||total-z>cap)break
 if(z<=cap&&z<total){
 let u=child([n,p],r,'M'),v=child([n,p],r,'H')
 if(!fail(k,u,h-1,Math.min(d,1))&&!fail(k,v,h-1,Math.min(d,1))&&!fail(k,u,h-1,d)&&!fail(k,v,h-1,d)){res.push(r);if(first)return true}
 }
 if(visit(j+1,r))return true
 }
 }
 }
 visit(0,0);return res
}
function check(actual,expected){
 if(JSON.stringify(actual)!==JSON.stringify(expected))
  throw Error(JSON.stringify({actual,expected}))
}

const z=[26,[3,20,41,194,268,3584]]
const path=[3,20,41,194,268]
const menu=[4104,272,4112,96,288,544,12320,320,576,4160,12352,768,12544,4608,28672]
const table={
  96:['H',{768:'H',12544:'M'}],
  288:['M',{1040:'H'}],
  320:['M',{1040:'M',1088:'M',1152:'M'}],
  544:['H',{4104:'M',4112:'M'}],
  576:['H',{4112:'H'}],
  768:['H',{4104:'M',96:'H',1056:'M',12320:'H',1088:'H',13312:'H'}],
  4160:['M',{}],
  28672:['M',{288:'M',320:'H',4160:'M',4608:'project'}]
}
function audit(){
 // Enumerate all occupied subsets. Keep the smallest representative
 // of each private choice by explicitly using the symmetry generators.
 const good=[]
 for(let s=0;s<4096;s++)if(bits(s)<=8&&z[1].every(x=>s&x))good.push(s)
 function miss(q,f){
  let n=0
  for(let s of good)if(!(q&s))n+=B[14-f][8-bits(s)]
  return n
 }
 check(miss(0,0),98618)
 const candidates=[]
 for(let q=0;q<4096;q++){
  if((q&128)&&!(q&64))continue
  if(![0,512,1536,3584].includes(q&3584))continue
  for(let f=0;f<=14;f++){
   const m=miss(q,f)
   if(m<98618-65536)break
   if(m>65536)continue
   const r=q+4096*(2**f-1)
   check(count(8,...child(z,r,'M')),m)
   candidates.push(r)
  }
 }
 check(count(7,25,[3,264,41,194,3584])>32768,true)
 check(candidates.filter(q=>q!==264).sort((a,b)=>a-b),screen(8,z,17,0).sort((a,b)=>a-b))
 return candidates.length
}
function run(){
 check(audit(),41)
 check(count(8,...z),98618)
 check(screen(8,z,17,6),menu)
 check(menu.filter(x=>!(x in table)),[4104,272,4112,12320,12352,12544,4608])
 check(4104&41&268,8) // shared contact
 for(const q of [272,4112]){
  const u=child(z,q,'M')
  check(u,[24,[4,3,25,98,896]])
  check(count(8,...u),44933)
 }
 check(child(z,4608,'M'),[24,[3,20,1536,41,194,268]])
 for(const [n,h,total,left] of [[23,15,26088,[3584]],[20,14,12376,[]]]){
  check(count(7,n,path),total)
  check(screen(7,[n,path],h,7),left)
  cache.clear()
 }
 check(child([23,path],3584,'M'),[20,path])
 for(const [q,[side,answers]] of Object.entries(table)){
  const u=child(z,+q,side)
  check(screen(8,u,16,6).sort((a,b)=>a-b),Object.keys(answers).map(Number))
  for(const [a,t] of Object.entries(answers)){
   if(t==='project'){
    check(child(u,+a,'M'),[21,[3,20,1536,41,194,268]])
   }else{
    const d=+q===768 && [1088,13312].includes(+a)?8:7
    check(fail(8,child(u,+a,t),15,d),true)
   }
   cache.clear()
  }
 }
}
if(typeof module!=='undefined')module.exports={screen,fail,count,child,cache,check,z}
if(typeof module==='undefined'||require.main===module)run()
