// Research tests for NO_SECOND_PAIR.md.
'use strict'
const {check,count,child,screen,fail,cache}=require('./test_pair_seventh.js')
const one=[26,[3,13,50,448,3584,28672]]
const u=child(one,68,'H')
check(count(8,...u),53628)
check(screen(8,u,16,6),[520,4104,98312,98320,98432,491520])
function swap(x,pairs){
 for(const [a,b] of pairs)if(!!(x&a)!==!!(x&b))x^=a|b
 return x
}
for(const [pairs,a,b] of [
 [[[512,4096],[1024,8192],[2048,16384]],520,4104],
 [[[1,4],[2,64],[16,128],[32,256]],98320,98432]
]){
 const sort=p=>p.slice().sort((x,y)=>x-y)
 check(sort(u[1].map(x=>swap(x,pairs))),sort(u[1]))
 check(swap(a,pairs),b)
}
for(const [a,t,total] of [[520,'H',29664],[98312,'M',26784],[98320,'M',25683],[491520,'H',29436]]){
 const v=child(u,a,t)
 check(count(8,...v),total)
 if(a===491520)check(fail(8,v,15,7),true)
 else check(screen(8,v,15,7),[])
 cache.clear()
}
check(child(u,491520,'H'),child(child(one,491520,'H'),68,'H'))
