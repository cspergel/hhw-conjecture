// Independent first screen and counts only. See test_sixth_miss.cpp for deeper checks.
'use strict'
const {screen, count, child, check} = require('./test_pair_seventh.js')
const state = [23, [7, 28, 224, 1792, 14336]]
const free = 1 << 14
check(count(8, ...state), 84492)
const menu = screen(8, state, 17, 8).sort((x,y) => x-y)
check(menu, [1,8,32,256,2048].map(x => x + free))
for (const q of menu) {
  const hit = child(state, q, 'H')
  check(count(8, ...hit), q < free+32 ? 44388 : 47629)
  if (q === free+1) {
    for (const v of [34,258,2050]) check(count(8, ...child(hit,v,'H')),25413)
    check(count(8, ...child(hit,3*free,'H')),25380)
    check(count(8, ...child(hit,14*free,'M')),20952)
  }
  if (q === free+32) check(count(8, ...child(hit,3*free,'M')),21115)
}
for(const [size,n] of [[3,74358],[4,88803],[5,99495]]) {
  check(count(8,23,[7,56,448,3584,((1<<size)-1)<<12]),n)
}
console.log('First screen and counts passed')
