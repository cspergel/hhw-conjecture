// Unreviewed research tests for AC_PATH.md.
'use strict'
const {screen,count,child,check,cache,fail}=require('./test_pair_seventh.js')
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

const ac=[26,[3,13,50,448,3584,28672,98308]]
const path=child(ac,32832,'H')
check(count(8,...path),29253)
const rows=[
 [24,'M',5,65664],
 [144,'M',5],
 [393232,'M',5,393344],
 [1966080,'M',5],
 [196616,'M',7],
 [131208,'H',5,196624],
 [917512,'H',5,983040],
 [393728,'H',5,397312]
]
const sort=a=>a.sort((x,y)=>x-y)
check(sort(screen(8,path,15,4)),sort(rows.flatMap(([q,t,d,...rest])=>[q,...rest])))
for(const [q,t,d,...others] of rows){
 const v=child(path,q,t)
 for(const a of others)check(iso(v,child(path,a,t)),true)
 check(fail(8,v,14,d),true)
 cache.clear()
}
