// Unreviewed research checks. Run with Node beside test_pair_seventh.js.
'use strict'
const {fail,screen,child,check,count,cache}=require('./test_pair_seventh.js')
const one=[26,[7,28,224,1792,14336,114688]],queries={A1:131073,C1:131104,AB0:9,AB1:131081,A2:393217,A3:917505,C2:393248,F3:917504,F4:1966080,F5:4063232};

const w=child(one,queries.F3,'M')
check(count(8,...w),49221)
check(screen(8,w,16,5),[9])
const tri=child(w,9,'H')
check(count(8,...tri),26460)
check(screen(8,tri,15,6),[])
