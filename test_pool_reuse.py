"""Unreviewed local research tests for POOL_REUSE.md."""
from fractions import Fraction as F
from test_reuse_witness import z, s, law, m, lo, hi
from unittest import TestCase

def tables():
    for i in m:
        p=1-m[i]
        for mask in range(1,16):
            a=sum(w for x,w in law.items() if not (x & mask))/sum(law.values())
            b=sum(w for x,w in law.items() if not (x & mask) and x & i)/(p*sum(law.values()))
            yield i,mask,p,a,b

def prune(n,threshold,extra=1):
    rows=[row for row in tables() if row[3]>row[4]]
    trace=[]
    while rows:
        cap=max(row[3] for row in rows)
        trace.append((len(rows),cap))
        t=cap**(n-1)*extra
        keep=[row for row in rows if row[2]*(1-row[4]*t)>=threshold*(1-row[3]*t)]
        if len(keep)==len(rows):
            return trace,rows
        rows=keep
    return trace,[]

class PoolReuse(TestCase):
    def test_hit(self):
        for i in m:
            q=lo[i]/m[i]
            self.assertGreater(z*q/(1-q), F(415 if i==2 else 665,1000))
        cut=F(415,1000)
        rows=prune(3,cut)[1]
        self.assertEqual([(i,j) for i,j,*_ in rows],
                         [(2,2),(8,6),(8,8),(8,10),(8,12),(8,14)])
        self.assertFalse(prune(2,cut,F(595,1000)**3)[1])
        for i,j,p,a,b in rows:
            if i==2:
                t=m[2]*m[8]
                self.assertLess(p/(1-a*t),cut)
            elif j==6:
                t=m[8]**2
                self.assertLess(p*(1-b*t)/(1-a*t),cut)
            else:
                self.assertEqual(b,0)
                self.assertLessEqual(a,m[8])
        for i in m:
            p=1-m[i]
            cap=p/(p+z)
            r=F(639,1000)
            self.assertLess(cap,r)
            self.assertLess(cap*(1-(2-cap)*r*m[i]**3),r*(1-m[i]**3))
        self.assertFalse(prune(2,F(665,1000))[1])

    def test_miss(self):
        rows=[(i,j,a,b) for i,j,p,a,b in tables() if a and p*b/a>F(415,1000)]
        self.assertEqual([(i,j) for i,j,a,b in rows],[(2,1),(2,5),(8,1),(8,3),(8,5)])
        for i,j,a,b in rows:
            self.assertLess(a,b)
            self.assertLess(b,F(595,1000))
        self.assertLess(2*F(595,1000)**3,1)
        self.assertLess(F(3,2)*F(595,1000),1)

    def test_examples(self):
        self.assertTrue(lo[8]<s*m[8]<hi[8])
        q=s*(1-m[8])/(1-s*m[8])
        f=(1-s)*m[8]/(1-s*m[8])
        self.assertLess(q*m[2],lo[2])
        self.assertTrue(lo[2]<q*m[2]/(1-f*f)<hi[2])
        # At q0=.76, a negative center test forces the pendant.
        q0=F(76,100)
        self.assertTrue(lo[8]<q0*m[8]<hi[8])
        self.assertLess(q0*(1-m[8])/(1-q0*m[8])*m[2],lo[2])
