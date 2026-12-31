"""Finite checks for FRESH_POOLS.md."""
from fractions import Fraction as Q
from math import comb, exp, sqrt
from random import Random
from unittest import TestCase


class FreshPools(TestCase):
    def test_local(self):
        for w in range(2,65):
            tau = Q(1,4*w)
            k = 12*w
            t = tau*tau/(128*k)
            c = t/4**(w-1)
            x = tau/8
            b = 1-x*tau/2
            self.assertLessEqual((1+x)*(Q(1,2)-tau/4)
                                 +(1-x)*(Q(1,2)+tau/4),b)
            self.assertLess(t*k-x*tau/4+x*x,0)
            self.assertLess((1-tau)**k,Q(1,8))
            self.assertLess((1.25+2/3)/2,1)
            self.assertLess(exp(t*k)*sqrt(b)*(1/sqrt(1+x)+1/sqrt(1-x))/2,1)
            self.assertLess(exp(c)*(1/sqrt(.73)+1/sqrt(1.8))/2,1)
            self.assertLess(exp(t*k)+exp(-3*t*k),2)
            self.assertLessEqual(.73+.25*(1.8-.73),1)
            self.assertLess(.64+2.25/8,1)

    def test_conditioning(self):
        for f in range(1,65):
            for h in range(f+1):
                self.assertGreaterEqual((f+1)*comb(f,h)*h**h*(f-h)**(f-h),f**f)
        for m in range(2,10):
            for p in (Q(1,36), Q(1,4), Q(1,2), Q(3,4)):
                q = 1-p
                self.assertGreaterEqual((q-q**m)/(1-q**m),q/(1+q))
                for s in range(1,m):
                    miss = (q**s-q**m)/(1-q**m)
                    self.assertLessEqual(miss,q**s)
                    if s==m-1:
                        self.assertLessEqual(miss,q/(1+q))

    def test_large_batch(self):
        # Check the relaxed-hit update on actual large batches.
        for w in (2,3,5,8):
            K = 12*w
            tau = 1/(4*w)
            t = tau**2/(128*K)
            for k in (K,K+1,40000,10**7):
                # Use logarithms to avoid overflow in the big batch.
                self.assertLess(.64+2.25*exp((2*t-tau)*k),1)
                self.assertLess((1.25+2/3*exp(t*k-t*k))/2,1)
            if w == 2:
                self.assertGreater((1.25+2/3*exp(t*40000))/2,1)

    def test_adaptive(self):
        rng = Random(723)
        seen = set()
        for f in range(5,11):
            universe = (1<<f)-1
            for h in range(1,f):
                for w in (2,3,4):
                    tau = 1/(4*w)
                    t = tau*tau/(128*12*w)
                    c = t/4**(w-1)
                    p = h/f
                    def walk(words,used,goods,blocks,B,n,depth):
                        if len(words)==1:
                            P = sum(4**(2-b.bit_count()) for b in blocks)
                            return (B*exp(2*t*P),2**(-depth)*exp(c*n-t*P)/sqrt(B))
                        def splits(q):
                            return any(x&q for x in words) and any(not x&q for x in words)
                        fresh = universe & ~used
                        q = 0
                        if fresh.bit_count()>=w:
                            q = sum(1<<i for i in [j for j in range(f)
                                                   if fresh>>j&1][:w])
                        if not splits(q) and len(blocks)>1:
                            q = sum(b&-b for b in blocks)
                        while not splits(q):
                            q = rng.randrange(1,universe+1)
                        reduced = q&~goods
                        op = 2<=reduced.bit_count()<=w and not reduced&used
                        partial = [b for b in blocks if b&q and b&~q]
                        singleton = any((b&~q).bit_count()==1 for b in partial)
                        seen.add((len(partial),singleton))
                        total = fair = 0.
                        for hit in (False,True):
                            child = [x for x in words if bool(x&q)==hit]
                            new = [b for b in blocks if b not in partial]
                            factor = 1.
                            if p<tau or p>.75:
                                if op:
                                    factor = 1.8 if hit==(p<tau) else .73
                            elif op and hit:
                                new.append(reduced)
                            elif singleton:
                                lam = tau/8
                                factor = (1-lam if hit else 1+lam)/(1-lam*tau/2)
                            elif not hit:
                                new.extend(b&~q for b in partial)
                            x,y = walk(child,used|q,goods if hit else goods|q,
                                       new,B*factor,n+op,depth+1)
                            total += x
                            fair += y
                        return total,fair
                    layer = [x for x in range(1<<f) if x.bit_count()==h]
                    total,fair = walk(layer,0,0,[],1.,0,0)
                    self.assertLessEqual(total,len(layer)*(f+1)+1e-10)
                    self.assertLessEqual(fair,1+1e-10)
        self.assertTrue({(1,True),(1,False),(2,False),(2,True)}<=seen)
