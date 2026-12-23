// Unreviewed research test for PAIR_ORDERS.md. No external dependencies.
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
const states={
'011234':[5,3584,25,98,386],'0203123435':[17,3,100,392,14],
'011223':[5,448,3584,50,11],'02031234':[9,3,896,100,22],
'02031245':[9,3,50,196,772],'02031424':[3,68,896,50,13],
'0112':[3,112,896,7168,13],'020312':[3,5,224,1792,26]}

function check(actual,expected){
 if(JSON.stringify(actual)!==JSON.stringify(expected))
  throw Error(JSON.stringify({actual,expected}))
}
const rows={
 '011234':{},'0203123435':{},'011223':{4112:'H'},
 '02031234':{1056:'H',1152:'H'},'02031245':{1088:'H',1280:'H'},
 '02031424':{1040:'M',1152:'H',7168:'H'}
}
for(let [code,answers] of Object.entries(rows)){
 let z=[24,states[code]]
 check(screen(8,z,17,6).sort((a,b)=>a-b),Object.keys(answers).map(Number))
 for(let [q,t] of Object.entries(answers))
  check(screen(8,child(z,+q,t),16,6),[])
 cache.clear()
}
let z=[24,states['020312']]
check(screen(8,z,17,6),[2052,2056,2080,2304,14336])
check(child(z,2052,'M'),[22,[1,14,112,896]])
check(screen(8,child(z,2056,'M'),16,6),[])
check(screen(8,child(z,14336,'H'),16,6),[])
let u=child(z,2080,'M')
check(u,[22,[3,5,96,26,896]])
check(child(z,2304,'M'),[22,[3,5,768,26,224]])
check(count(8,...u),39594)
check(screen(8,u,16,6),[32])
check(fail(8,child(u,32,'H'),15,7),true)
let prefix=[3,20,41,194,268]
check(count(8,26,prefix),177727)
check(count(8,26,[...prefix,31<<9]),135411)
