// Research tests for PAIR_EIGHTH.md. Run node test_pair_eighth.js.
'use strict'
const {screen,fail,child,count,cache,check,z}=require('./test_pair_seventh.js')
// Cross-check capacities from exact occupied supports, independently
// of the recursive query generator and its inclusion-exclusion counts.
function capacity(parent){
 const [n,p]=parent
 const width=Math.max(...p.map(x=>32-Math.clz32(x)))
 const free=n-width
 function binom(n,k){
  if(k<0||n<k)return 0
  let a=1
  for(let i=1;i<=k;i++)a=a*(n-i+1)/i
  return a
 }
 const hist=Array.from({length:free+1},()=>new Int32Array(2**width))
 for(let s=0;s<2**width;s++){
  if(!p.every(x=>x&s))continue
  const k=8-s.toString(2).replace(/0/g,'').length
  for(let f=0;f<=free;f++)hist[f][s]=binom(free-f,k)
 }
 // Sum over all submasks of the complement of an occupied query.
 for(const h of hist)for(let b=1;b<h.length;b*=2)
  for(let i=b;i<h.length;i++)if(i&b)h[i]+=h[i-b]
 const full=2**width-1,total=hist[0][full]
 check(total,count(8,...parent))
 const splits=[]
 for(let q=0;q<=full;q++){
  let duplicate=false
  for(let i=1;i<=full&&!duplicate;i*=2)if(q&i)
   for(let j=1;j<i;j*=2)
    if(!(q&j)&&p.every(x=>!!(x&i)===!!(x&j))){duplicate=true;break}
  if(duplicate)continue
  for(let f=0;f<=free;f++){
   const m=hist[f][full^q]
   if(Math.max(m,total-m)>32768)continue
   const mask=q+(2**f-1)*2**width
   check(m,count(8,...child(parent,mask,'M')))
   splits.push(mask)
  }
 }
 const filtered=splits.filter(q=>!['M','H'].some(t=>fail(8,child(parent,q,t),15,0)))
 check(filtered.sort((a,b)=>a-b),screen(8,parent,16,0).sort((a,b)=>a-b))
 return [splits.length,filtered.length]
}
const rows={
 12320:{272:'M',16400:'M',4160:'h',49216:'project',768:'H',4352:'M',49408:'m'},
 12352:{16392:'M',272:'M',16400:'M',4128:'M',49184:'m',49280:'m',49408:'M'},
 12544:{16400:'m',96:'h',4128:'h',49184:'project',4160:'H',49216:'path',16640:'H',53248:'H',245760:'four'}
}
for(const [q,answers] of Object.entries(rows)){
 const parent=child(z,+q,'H')
 check(capacity(parent),[+q===12352?25:26,25])
 check(screen(8,parent,16,6).sort((a,b)=>a-b),Object.keys(answers).map(Number))
 for(const [a,t] of Object.entries(answers)){
  if(t==='four'){
   const u=child(parent,+a,'H')
   check(count(8,...u),29758)
   check(screen(8,u,15,6),[4128,790528])
   for(const b of [4128,790528]){
    check(fail(8,child(u,b,'M'),14,7),true)
    cache.clear()
   }
   continue
  }
  if(t==='path'){
   const u=child(parent,+a,'M')
   check(count(8,...u),25318)
   check(screen(8,u,15,7),[8200,8256,8448,57344])
   for(const [b,s,total] of [[8200,'H',13827],[57344,'M',12421]]){
    const v=child(u,b,s)
    check(count(8,...v),total)
    check(screen(8,v,14,7),[])
    cache.clear()
   }
   for(const [b,mask,h,total] of [[8256,2,14,12233],[8448,768,13,6699]]){
    const [n,p]=child(u,b,'M')
    check(n,21)
    check(p.filter(x=>x&mask),[mask])
    check(h,15-mask.toString(2).replace(/0/g,'').length)
    // Relabel the remaining constrained bits densely.
    const live=p.filter(x=>x!==mask)
    const dense=child([20,live],0,'M')
    check(count(7,...dense),total)
    check(screen(7,dense,h,7),[])
    cache.clear()
   }
   continue
  }
  if(t==='project'){
   const miss=child(parent,+a,'M')
   check(screen(8,miss,15,7),[57344])
   const step=child(miss,57344,'M')
   check(count(8,...step),+q===12320?12652:12615)
   check(screen(8,step,14,7),[])
   cache.clear()
   continue
  }
  const u=child(parent,+a,t.toUpperCase())
  if(t===t.toUpperCase())check(fail(8,u,15,7),true)
  else check(screen(8,u,15,7),[])
  cache.clear()
 }
}
