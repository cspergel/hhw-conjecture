"""Checks for POSTERIOR_PAIRS.md."""
from fractions import Fraction as F
from itertools import combinations
from math import log, sqrt
from random import Random
from unittest import TestCase
from test_layer_replay import tree,subsets

class Posterior(TestCase):
    def test_threshold(self):
        for w in range(1,5):
            self.assertGreater(F(1495,1000)**w*(1+F(665,1000)*F(54,100)),
                               F(1501,1000)*w+F(3,100))
        self.assertGreater(1-F(67,100)**2,F(54,100))

    def test_overlap(self):
        # Query contains x=1, omits y=2. The positive pair is obligatory.
        q=F(2,3)
        for size in range(4):
            for extra in combinations([r for r in range(1,16) if r!=3],size):
                words={x:2**(4-x.bit_count()) for x in range(16)
                       if x&3 and all(x&r for r in extra)}
                ell=F(1)
                for r in extra:
                    if (r&3)==2:
                        ell*=1-q**(r.bit_count()-1)
                for pool in (1,5,9,13):
                    miss=sum(v for x,v in words.items() if not x&pool)
                    self.assertLessEqual(miss*(1+q*ell),sum(words.values())*q**pool.bit_count())

    def test_likelihood(self):
        rng=Random(61)
        for n in range(5,10):
            mask=(1<<n)-1
            allwords=[x for x in subsets(mask) if x&7]
            k=n//2
            exact=[x for x in allwords if x.bit_count()==k]
            nodes={}
            tree(exact,mask,rng,nodes)
            weights={x:2**(n-x.bit_count()) for x in allwords}
            alpha=sum(weights[x] for x in exact)/sum(weights.values())
            def visit(hist,words,layer,covered):
                if hist not in nodes:
                    self.assertEqual(len(layer),1)
                    u=n-k-covered.bit_count()
                    return 1.,u*log(1.5)
                test=nodes[hist]
                p=lambda x:bool(x&test)
                b=sum(p(x) for x in layer)/len(layer)
                c=sum(weights[x] for x in words if p(x))/sum(weights[x] for x in words)
                aff=sqrt(b*c)+sqrt((1-b)*(1-c))
                self.assertLessEqual((b-c)**2,-2*log(aff)+1e-12)
                mean=kl=0.
                for a,h,j in [(True,b,c),(False,1-b,1-c)]:
                    if h:
                        sub,val=visit(hist+(a,),[x for x in words if p(x)==a],
                                      [x for x in layer if p(x)==a],covered if a else covered|test)
                        mean+=sqrt(h*j)*sub/aff
                        kl+=h*(val+log(h/j))
                return mean,kl
            mean,kl=visit((),allwords,exact,0)
            self.assertLessEqual(mean,1+1e-12)
            self.assertLessEqual(kl,-log(alpha)+1e-12)
