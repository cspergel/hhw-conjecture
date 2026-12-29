"""Local arithmetic and deferred-label checks for SIDE_CREDIT.md."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_compensation import p,q
from test_pending import lg
from test_side_reset import lower_score,hist

a=F('.17')
s=F('.44')
r=F('.355')
mu=1+a


def entropy(probs):
    return sum(t*lg(1/t) for t in probs if t)


def kernel(old):
    # Answer, x, encoded bit, probability. A miss reserves one defective.
    if old:
        return [(1,0,1,(1-a)/2),(1,1,0,(1-a)/2),(1,1,1,a)]
    return [(ans,ans,b,t*u) for ans,t in [(0,s),(1,1-s)]
            for b,u in [(0,1-a),(1,a)]]


class SideCredit(TestCase):
    def test_pointwise(self):
        W=-mu*lg(p.interval()[0])-(3-mu)*lg(q.interval()[0])-1
        for old in (0,1):
            law=kernel(old)
            self.assertEqual(sum(t for h,x,v,t in law),1)
            self.assertEqual(sum(t*(x+v+1-h) for h,x,v,t in law),mu)
            for h,x,v,t in law:
                self.assertEqual(h,old|x)
                self.assertTrue(x or v or not h)
            score=entropy([t for h,x,v,t in law])+sum(
                t*((F('1.5') if h else 2)+lg(1-r if h else r))
                for h,x,v,t in law)-W
            self.assertGreater(score,F('.001'))
            for x in (0,1):
                prob=sum(t for h,i,v,t in law if h and i==x)
                both=sum(t for h,i,v,t in law if h and i==x and v)
                self.assertGreaterEqual(both,a*prob)

    def test_private(self):
        for shape,k,odds,gain in [((7,3),1,'.125','.41'),((7,56,9),2,'.134','.11')]:
            self.assertGreater(lower_score(hist(shape),k*mu,1+k,F(odds)),F(gain))

    def test_repeated_partner(self):
        # Three different triples opened against the same hidden bit.
        # Adaptively select one private side per hit. Verify that the
        # stored words lift, all selected positions miss, and a v=1
        # pair has two distinguishable orientations before first touch.
        for old in (0,1):
            for samples in product(kernel(old),repeat=3):
                for directions in product((0,1),repeat=3):
                    before=after=0
                    for (h,x,v,t),side in zip(samples,directions):
                        before+=x+v+1-h
                        if not h:
                            self.assertEqual((x,old),(0,0))
                            after+=1+v
                            continue
                        bc=(v,0) if side else (0,v)
                        self.assertEqual(bc[side],0)
                        self.assertEqual(old|x,1)
                        self.assertTrue(x or any(bc))
                        self.assertEqual(bc!=bc[::-1],bool(v))
                        after+=x+sum(bc)
                    self.assertEqual(before,after)

    def test_terminal_tail(self):
        # Under an auxiliary process with fixed stop guesses, conditioning
        # on the centers does not expose the side bits of untouched hits.
        for centers in product((0,1),repeat=4):
            for old in (0,1):
                all_hit=all_zero=1
                for x in centers:
                    all_hit*=sum(t for h,i,v,t in kernel(old) if h and i==x)
                    all_zero*=sum(t for h,i,v,t in kernel(old) if h and i==x and not v)
                self.assertLessEqual(all_zero,(1-a)**4*all_hit)

    def test_adaptive_orientation(self):
        # Four deferred draws, where selection depends on previous bits.
        # For |u|<.01 the exponential series is bounded by 1+u+.51u^2.
        lam=F('.008')
        target=F('.169')
        self.assertEqual(lam**2/8,(a-target)*lam)
        total=0
        for bits in product((0,1),repeat=4):
            prob=factor=1
            for j,v in enumerate(bits):
                prior=sum(bits[:j])
                rate=(a,2*a/(1+a),F(1))[(j+prior)%3]
                prob*=rate if v else 1-rate
                if prior%2==0:
                    labels={(v,0),(0,v)}
                    self.assertEqual(len(labels),2**v)
                    self.assertEqual({b|c for b,c in labels},{v})
                    u=lam*(target-v)
                    self.assertLess(abs(u),F('.01'))
                    factor*=1+u+F('.51')*u*u
            total+=prob*factor
        self.assertLessEqual(total,1)
