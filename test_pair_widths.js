// Unreviewed research test for PAIR_WIDTHS.md. No external dependencies.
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
function row(z,h,total,answers){
 check(count(8,...z),total)
 check(screen(8,z,h,6).sort((a,b)=>a-b),Object.keys(answers).map(Number))
 for(const [q,t] of Object.entries(answers)){
  const sub=child(z,+q,t)
  check(count(8,...sub)>2**(h-2),true)
  check(screen(8,sub,h-1,6),[])
 }
}
row([26,[3,13,50,33216,3584,28672]],17,111321,{})
row([26,[3,20,41,194,268,7680]],17,119283,{})
row([26,[3,20,41,4290,268,3584]],17,111008,{8208:'H',57344:'M'})
row([24,[3,13,50,196]],18,184025,{272:'M',320:'H'})
