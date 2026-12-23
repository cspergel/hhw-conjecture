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
 if(d===0){
  check([k,h],[8,14])
  check(iso(u,child(child(ac,80,'H'),393728,'H')),true)
  return
 }
 check(fail(k,u,h,d),true)
 cache.clear()
}
function cover(u,d,direct,rows){
 // Optional sections allow independent replay. Default checks everything.
 const section=process.argv[2]||'all'
 check(['all','base','joint','fresh','twins'].includes(section),true)
 if(section==='all'||section==='base'){
 menu(8,u,15,d,[
  ...direct.flatMap(([q,t,l,...b])=>equiv(u,q,t,b)),
  ...rows.flatMap(([q,t,l,opts,...b])=>equiv(u,q,t,b))
 ])
 for(const [q,t,l] of direct)reject(8,child(u,q,t),14,l)
 }
 for(const [q,t,l,opts] of rows){
  const group=({3670032:'joint',16252928:'fresh',1573376:'twins'})[q]||'base'
  if(section!=='all'&&section!==group)continue
  equiv(u,q,t,rows.find(row=>row[0]===q).slice(4))
  const [k,w,h]=proj(child(u,q,t),14)
  menu(k,w,h,l,opts.flatMap(([a,s,r,...b])=>equiv(w,a,s,b)))
  for(const [a,s,r] of opts)reject(k,child(w,a,s),h-1,r)
 }
}

const u=child(ac,393280,'H')
check(count(8,...u),28236)
cover(u,6,[
 [1,'H',7],[520,'M',7,4104],[32784,'M',7],[48,'M',7],
 [384,'M',7,393216],[1605632,'M',7],[528,'H',0,4112]
],[
 [524312,'M',7,[],557064],[524424,'M',7,[],655368],[3670024,'M',7,[]],
 [32896,'M',7,[],163840],[655488,'M',7,[]],
 [640,'H',6,[655368,525328,3670032,557312,3671040,163840].map(a=>[a,'M',8]),4224,131584,135168],
 [3670144,'H',6,[33032,524560,12583184,524800,528384,4751360].map(a=>[a,'M',8]),3801088],
 [524432,'H',6,[3145768,131336,3670024,15728648,3146016,3670048,15728672,3670272,524800,528384].map(a=>[a,'M',8]),655376],
 [3670032,'H',6,[
  ...[524424,655368,524448,655392].map(a=>[a,'H',8]),
  ...[168,32808,131112,12583048,12615688,12713992,131232,12583072,12714016,4227200,12714112,393344,131456,4194688,524800,528384,4358144,4751360,4587520,63438848,5767168].map(a=>[a,'M',8])
 ]],
 [16252928,'H',4,[
  ...[17,16777217,32792,524424].map(a=>[a,'H',8]),
  ...[50331672,16777736,16781320,50364424,655368,131216,50331792,528,4112,50462736,50855952,16810112,655488,50856064,524800,528384,16941056,17334272,50987008,18350080].map(a=>[a,'M',8])
 ]],
 [1573376,'H',6,[
  [131208,'H',8,525320],[2097296,'M',8,2098192,2228240,2621456],
  [4112,'H',8],[2129936,'M',8],[2098304,'M',8,2621568,2229248,2752512],
  [4224,'H',8,5120,135168,528384],[14680192,'M',8,14681088,14811136,15204352],
  [6295552,'M',8],[14712832,'M',8]
 ],1576960]
])
