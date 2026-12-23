// Unreviewed research checks. Run with Node beside test_pair_seventh.js.
'use strict'
const {fail,screen,child,check,count,cache}=require('./test_pair_seventh.js')
const one=[26,[7,28,224,1792,14336,114688]],queries={A1:131073,C1:131104,AB0:9,AB1:131081,A2:393217,A3:917505,C2:393248,F3:917504,F4:1966080,F5:4063232};
function iso([n,p],[m,r]){
 if(n!==m||p.length!==r.length)return false
 function cols(a){
  return Array.from({length:n},(_,i)=>a.reduce((v,x)=>v*2+((x>>i)&1),0)).sort((x,y)=>x-y).join(',')
 }
 const key=cols(p)
 const weight=x=>x.toString(2).replace(/0/g,'').length
 function match(a,left){
  if(!left.length)return cols(a)===key
  return left.some(x=>weight(x)===weight(p[a.length])&&p.filter(y=>y&p[a.length]).length===r.filter(y=>y&x).length&&a.every((y,i)=>weight(y&x)===weight(p[i]&p[a.length]))&&match([...a,x],left.filter(y=>x!==y)))
 }
 return match([],r)
}


function menu(k,u,h,d,list){
 const sort=a=>a.slice().sort((x,y)=>x-y)
 check(sort(screen(k,u,h,d)),sort(list))
 cache.clear()
}
function equiv(u,a,t,others){
 for(const b of others)check(iso(child(u,a,t),child(u,b,t)),true)
 return [a,...others]
}
function bits(x){let s=0;for(;x;x&=x-1)s++;return s}
function proj([n,r],h,k=8){
 for(let x of r)if(bits(x)<=2&&r.every(y=>y===x||!(x&y)))return proj([n-1,child([n-1,r.filter(y=>y!==x)],0,'M')[1]],h+1-bits(x),k-1)
 return [k,[n,r],h]
}
function reject(k,u,h,d){
 check(fail(k,u,h,d),true)
 cache.clear()
}

const u=child(one,queries.A1,'M')
check(count(8,...u),50247)
const rows=[[5,'H'],[65537,'H'],[20,'H',132,1028,8196],[65552,'M',65664,66560,73728],[458752,'M'],[196612,'H']]
menu(8,u,16,4,rows.flatMap(([a,t,...b])=>equiv(u,a,t,b)))
for(let [a,t] of rows)reject(8,child(u,a,t),15,7)

const five=child(one,queries.F5,'H')
check(count(8,...five),55620)
const direct=[[4194313,'M'],[33,'H',257,2049,16385,40,264,2056,16392],
 [4325377,'H',4325384],[29360129,'H',29360136],[29491200,'M'],[4587520,'H']]
const deep=[[131104,131328,133120,147456],[12582944,12583168,12584960,12599296]]
menu(8,five,16,4,[...direct.flatMap(([a,t,...b])=>equiv(five,a,t,b)),
 ...deep.flatMap(([a,...b])=>equiv(five,a,'M',b))])
for(const [a,t] of direct)reject(8,child(five,a,t),15,7)
for(const [a,n,z,q,b,c] of [[131104,23,13824,786464,786688,788480],[12582944,22,14040,16416,16640,18432]]){
 const [k,w,h]=proj(child(five,a,'M'),15)
 check([k,w[0],h,count(k,...w)],[7,n,14,z])
 menu(k,w,h,6,equiv(w,q,'M',[b,c]))
 reject(k,child(w,q,'M'),13,8)
}
