// Unreviewed research checks. Run with Node beside test_pair_seventh.js.
'use strict'
const {fail,screen,child,check,count,cache}=require('./test_pair_seventh.js')
const ac=[26,[3,13,50,448,3584,28672,98308]]
function iso([n,p],[m,r]){
 if(n!==m||p.length!==r.length)return false
 function cols(a){
  return Array.from({length:n},(_,i)=>a.reduce((v,x)=>v*2+((x>>i)&1),0)).sort((x,y)=>x-y).join(',')
 }
 const key=cols(p)
 const weight=x=>x.toString(2).replace(/0/g,'').length
 function match(a,left){
  if(!left.length)return cols(a)===key
  return left.some(x=>weight(x)===weight(p[a.length])&&match([...a,x],left.filter(y=>x!==y)))
 }
 return match([],r)
}


const tri=child(ac,163848,'H')
check(count(8,...tri),27999)
function menu(k,u,h,d,list){
 const sort=a=>a.slice().sort((x,y)=>x-y)
 check(sort(screen(k,u,h,d)),sort(list))
 cache.clear()
}
function equiv(u,a,t,others){
 for(const b of others)check(iso(child(u,a,t),child(u,b,t)),true)
 return [a,...others]
}
const direct=[
 [1,'H'],[262148,'M',262152],[458752,'H'],[8126464,'M']]
const deeper=[[327696,393232],[1835024],[1900544,1966080]]
menu(8,tri,15,6,[
 ...direct.flatMap(([a,t,...b])=>equiv(tri,a,t,b)),
 ...deeper.flatMap(([a,...b])=>equiv(tri,a,'M',b)),
 ...equiv(tri,786496,'M',[786944,790528]),
 ...equiv(tri,80,'H',[528,4112]),
 ...equiv(tri,65600,'H',[131136,66048,131584,69632,135168])
])
for(const [q,t] of direct){
 check(fail(8,child(tri,q,t),14,7),true)
 cache.clear()
}
for(const [q] of deeper)menu(8,child(tri,q,'M'),14,7,[])
function project(z,q,mask){
 const [n,p]=child(z,q,'M')
 check(p.filter(x=>x&mask),[mask])
 return child([n-1,p.filter(x=>x!==mask)],0,'M')
}
const small=project(tri,786496,192)
check(count(7,...small),7113)
menu(7,small,13,7,[])

for(const [q,answers] of [
 [65600,[[393232,'M'],[393344,'M']]],
 [80,[[131076,'M'],[65544,'M'],[640,'H',4224],[327808,'M'],[393344,'M'],[458752,'M']]]
]){
 const u=child(tri,q,'H')
 menu(8,u,14,6,answers.flatMap(([a,t,...b])=>equiv(u,a,t,b)))
 for(const [a,t] of answers)menu(8,child(u,a,t),13,7,[])
}
