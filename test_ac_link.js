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

const u=child(ac,131096,'H')
check(count(8,...u),27999)
const rows=[
 [1,'H',7],[262152,'M',7],[16,'M',7],[294944,'H',8],
 [131136,'H',8,131584,135168],[786496,'M',0,786944,790528],
 [163840,'M',7],[1966080,'M',7],[8126464,'H',7]]
const expected=[]
for(const [q,t,d,...others] of rows){
 expected.push(q,...others)
 const w=child(u,q,t)
 for(const a of others)check(iso(w,child(u,a,t)),true)
 if(d===7)check(fail(8,w,14,7),true)
 else if(d===8)check(screen(8,w,14,7),[])
 else{
  check(w[1].filter(x=>x&192),[192])
  const small=child([w[0]-1,w[1].filter(x=>x!==192)],0,'M')
  check(small,[22,[3,13,50,448,3584,12292,16408]])
  check(count(7,...small),7113)
  check(screen(7,small,13,7),[])
 }
 cache.clear()
}
const sort=a=>a.sort((x,y)=>x-y)
check(sort(screen(8,u,15,6)),sort(expected))
