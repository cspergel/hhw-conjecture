"""Finite checks for PENDING_OPENINGS.md."""
from functools import lru_cache
from unittest import TestCase
from test_forest_clocks import Q, log, entropy
from test_star_returns import P


class Pending(TestCase):
    def test_constants(self):
        h=-P*log(P)-(1-P)*log(1-P)
        self.assertGreater(3*entropy(Q(46,100))-h,Q(2028,1000))
        for i,m in ((40,3),(54,357)):
            c=Q(i,100)
            margin=c*(Q(29,10)+entropy(P))+3*(1-c)*entropy((1-c*(1+P))/(3*(1-c)))-3
            self.assertGreater(margin,Q(m,10000))
        self.assertGreater(Q(69,100)+Q(357,4360),Q(7718,10000))
        self.assertGreater(Q(9,10)+Q(3,4360),Q(9006,10000))

    def test_accounting(self):
        # Verify every abstract scanner history through seven triples.
        for d in range(1,8):
            for k in range(1,d+1):
                start=3*(d-k)
                @lru_cache(None)
                def visit(p,room,h,pairs,drops):
                    if not p:
                        if pairs+drops:
                            self.assertGreaterEqual(2*h,start+3*pairs+4*drops-2)
                        return
                    visit(p-1,room,h,pairs,drops)
                    for i in (1,2):
                        if room>=i:
                            visit(p,room-i,h+1,pairs,drops)
                        elif i==2:
                            visit(p-1,room+1,h+1,pairs+1,drops)
                        else:
                            visit(p-1,2,h+1,pairs,drops+1)
                visit(k,start,0,0,0)

    def test_adaptive(self):
        kinds=set()
        for d in (2,3):
            n=3*d
            full=(1<<n)-1
            inputs=[w for w in range(1<<n) if w.bit_count()==d]
            for salt in range(6):
                @lru_cache(None)
                def query(words):
                    order=sorted(range(1,full),key=lambda u:(
                        abs(u.bit_count()-1-(len(words)+salt)%5),u^salt))
                    return next(u for u in order if 0<sum(bool(w&u) for w in words)<len(words))
                for k in range(1,d+1):
                    out=set()
                    for word in inputs:
                        words=tuple(inputs)
                        perm={}
                        p=k
                        free=list(range(3*k,n))
                        while len(words)>1:
                            q=query(words)
                            new=[i for i in range(n) if q>>i&1 and i not in perm]
                            if p and (len(new)>=3 or len(new)>len(free)):
                                p-=1
                                slot=3*p
                                width=min(3,len(new))
                                kinds.add(width)
                                if width>=2:
                                    for j,i in enumerate(new[:width]):
                                        perm[i]=slot+j
                                    if not word&(((1<<width)-1)<<slot):
                                        break  # Forbidden issue branch.
                                    hit=True
                                    if width==2:
                                        free.append(slot+2)
                                else:
                                    free.extend(range(slot,slot+3))
                                    perm[new[0]]=free.pop()
                                    hit=any(q>>i&1 and word>>j&1 for i,j in perm.items())
                            else:
                                for i in new:
                                    perm[i]=free.pop()
                                hit=any(q>>i&1 and word>>j&1 for i,j in perm.items())
                            words=tuple(w for w in words if bool(q&w)==hit)
                        else:
                            for i,j in zip(sorted(set(range(n))-set(perm)),
                                           sorted(set(range(n))-set(perm.values()))):
                                perm[i]=j
                            actual=sum(((word>>j)&1)<<i for i,j in perm.items())
                            self.assertEqual(words,(actual,))
                            self.assertNotIn(actual,out)
                            out.add(actual)
                    self.assertTrue(out)
        self.assertEqual(kinds,{1,2,3})
