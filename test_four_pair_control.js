// Research test for FOUR_PAIR_CONTROL.md.
'use strict'
const {check,child,screen,cache,count,fail}=require('./test_pair_seventh.js')
const u=[20,[3,5,10,8196,112,896,7168]]
check(count(8,...u),9720)
check(9720>2**13,true)
// Construct an unrestricted tree. Replay against literal item labels.
// Each bit in labels is zero (known good) or a single original item.
function verifyTree(first){
 const start=[20,[3,5,10,8196,112,896,7168]]
 const family=[]
 for(let m=0;m<2**20;m++){
  let j=m,k=0
  while(j){k++;j&=j-1}
  if(k===8&&start[1].every(x=>x&m))family.push(m)
 }
 check(family.length,9720)
 let leaves=0,worst=0
 function play(state,k,h,labels,list,depth){
  if(!list.length)return
  if(list.length===1){leaves++;worst=Math.max(worst,depth);return}
  if(h===0)throw Error('unresolved')
  const [n,p]=state
  const project=q=>labels.reduce((x,y,i)=>q>>i&1?x|y:x,0)
  function pack(q,t){
   const old=t==='H'?[...p,q]:p.map(x=>x&~q)
   const live=old.filter(x=>!old.some(y=>x!==y&&(x&y)===y)).reduce((x,y)=>x|y,0)
   const active=labels.filter((_,i)=>live>>i&1)
   const free=labels.filter((_,i)=>!(live>>i&1)&&(t==='H'||!(q>>i&1)))
   return active.concat(free)
  }
  for(const x of p){
   const low=x&-x,rest=x^low
   if((rest&(rest-1))||p.some(y=>x!==y&&(x&y)))continue
   const rem=p.filter(y=>y!==x)
   const live=rem.reduce((a,b)=>a|b,0)
   const next=child([n-1,rem],0,'M')
   const head=labels.filter((_,i)=>live>>i&1)
   const free=labels.filter((_,i)=>!((live|x)>>i&1))
   if(!rest){
    check(list.every(m=>!!(m&project(low))),true)
    play(next,k-1,h,head.concat(free),list,depth)
   }else{
    const bit=project(low)
    const plus=list.filter(m=>m&bit),minus=list.filter(m=>!(m&bit))
    check(minus.every(m=>!!(m&project(rest))),true)
    play(next,k-1,h-1,head.concat(free,project(rest)),plus,depth+1)
    play(next,k-1,h-1,head.concat(free,0),minus,depth+1)
   }
   return
  }
  const q=depth===0?first:screen(k,state,h,h-1,true)[0]
  if(!q)throw Error('no full-depth witness')
  const mask=project(q)
  for(const t of 'MH'){
   const sub=list.filter(m=>!!(m&mask)===(t==='H'))
   play(child(state,q,t),k,h-1,pack(q,t),sub,depth+1)
  }
 }
 play(start,8,14,Array.from({length:20},(_,i)=>2**i),family,0)
 check([leaves,worst],[9720,14])
}
verifyTree(16392)
cache.clear()
verifyTree(16400)
