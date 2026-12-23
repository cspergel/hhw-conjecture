// Unreviewed research tests for ONE_SEVENTH.md.
'use strict'
const {screen,fail,child,count,cache,check}=require('./test_pair_seventh.js')
const one=[26,[3,13,50,448,3584,28672]]
const over=[26,[7,25,224,1792,14336,114688]]
const dis=[26,[7,56,448,3584,28672,229376]]
function menu(z){let result=[]
 for(let a of [0,4,20])for(let c of [0,64,576,4672])for(let f=0;f<=11;f++){
 let q=a+c+(2**f-1)*32768,m=count(8,...child(z,q,'M'))
 if(m<=65536&&m>=91125-65536)result.push([q,m,91125-m])
 }return result}

// Compare all item membership classes under width-preserving pool
// permutations. The sorted columns include all unused positions.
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
for(const [q,z,r] of [[229376,dis,9],[98368,over,288],[98308,over,34],
                       [491520,[26,[7,56,448,3584,28672,491520]],9]]){
 const u=child(one,q,'H'),v=child(z,r,'H')
 check(count(8,...u),count(8,...v))
 check(iso(u,v),true)
}
check(iso(child(one,98308,'H'),child(one,98368,'H')),false)
check(count(8,...one),91125)
const rows=menu(one)
check(rows.length,19)
const direct={4:['M',2],98304:['M',4],1015808:['H',6],64:['M',2],
 229440:['H',6],32836:['H',6],32788:['H',6],229380:['H',6],576:['H',7],32772:['M',7]}
for(const [q,[side,d]] of Object.entries(direct)){
 check(fail(8,child(one,+q,side),16,d),true)
 cache.clear()
}
for(const a of [17,6]){
 check([3,13,50,20].every(x=>!!(a&x)),true)
 check([448,3584,28672].every(x=>!(a&x)),true)
}
check(rows.map(r=>r[0]).filter(q=>!(q in direct)&&(q&20)!==20&&(q&576)!==576),
 [229376,491520,32832,98368,98308,68])

const earlier=[26,[3,20,41,194,268,3584]]
const old=child(child(earlier,12544,'H'),16400,'M')
check(old,[24,[4,3,25,98,1792,6272]])
check(child(one,32832,'M'),[24,[3,192,13,50,1792,14336]])
check(iso([23,[3,25,98,1792,6272]],[23,[3,13,50,1792,14336]]),true)
const small=[23,[3,13,50,448,3584]]
check(count(7,...small),24834)
check(screen(7,small,15,7),[])
cache.clear()
const miss=child(one,229376,'M')
check(screen(8,miss,16,6),[32832,33280,36864,229376])
for(const q of [32832,33280,36864]){
 const [n,p]=child(miss,q,'M')
 check(n,21)
 const pair=p.filter(x=>x!==3 && x.toString(2).replace(/0/g,'').length===2)
 check(pair.length,1)
 check(p.filter(x=>x&pair[0]),pair)
 check(iso([20,p.filter(x=>x!==pair[0])],[20,small[1]]),true)
}
check(screen(7,[20,small[1]],14,6),[])
check(screen(8,child(miss,229376,'M'),15,6),[])
