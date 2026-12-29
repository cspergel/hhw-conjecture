"""Local arithmetic and transition checks for HIDDEN_TRIPLES.md."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_anchor import margin, t

p,q=t.P,t.Q
alpha=2*p
mu=F(1,2)+4*p
tol=F('1e-10')


def entropy(probs):
    return sum(v*t.lg(1/v) for v in probs if v)


def binary(x):
    return entropy((x,1-x))


h=binary(p)
w=-mu*t.lg(p)-(3-mu)*t.lg(q)-1
full=7
bits=(1,2,4)


def subsets(s):
    return [u for u in range(8) if not u&~s]


def words(s):
    return [v for v in range(1,8) if v&s==s]


def records(history,v):
    """Evaluate the constraints on a private triple from earlier hits.
    The second coordinate of each hit is the old padding OR.
    """
    return v!=0 and all(e or v&i for i,e in history)


def triple(s):
    if not s:
        return mu,w
    return s.bit_count()+(3-s.bit_count())*p,(3-s.bit_count())*h


def pair(active,forced):
    if active:
        assert not forced
        return 1+p,1+h
    return forced.bit_count()+(2-forced.bit_count())*p,(2-forced.bit_count())*h


def pivot(s,i):
    # Probability, revealed bit, whether the two others must
    # still be positive, and remaining individually forced bits.
    t0=alpha if not s else F(1) if i&s else p
    return [(prob,b,not s and not b,s&~i)
            for b,prob in enumerate((1-t0,t0)) if prob]


class Ledger(TestCase):
    def test_constants(self):
        self.assertTrue((3-4*p)**2>5>(3-4*(p+F('1e-19')))**2)
        self.assertLess(abs(1-alpha-4*p*q),tol)
        self.assertLess(abs(mu-(1+p+2*p*p)),tol)
        self.assertLess(abs(w-(binary(alpha)+alpha*2*h+(1-alpha)*(1+h))),tol)
        self.assertLess(abs(1+h-p-entropy((p,q/2,q/2))),tol)

    def test_assignments(self):
        # margin = 1 plus a lower bound for entropy minus linear price.
        for clauses,n,bonus in [((7,),3,F('-.0951')),
                                ((7,3),3,F('.463')),
                                ((7,56,9),6,F('.195'))]:
            copies=n//3
            c=t.weights(clauses,n)
            self.assertGreater(margin(c,mu*copies)+copies-(1 if len(clauses)==1 else 0),
                               bonus+tol)
            self.assertEqual(c,tuple(sum(all(x&e for e in clauses)
                                         and x.bit_count()==k for x in range(1<<n))
                                     for k in range(n+1)))

    def test_repeated_hits(self):
        actions=list(product(bits,(0,1)))
        for length in range(5):
            for history in product(actions,repeat=length):
                s=d=0
                for i,e in history:
                    d|=i
                    if not e:
                        s|=i
                self.assertFalse(s&~d)
                self.assertEqual([v for v in range(8) if records(history,v)],words(s))

    def test_pivots(self):
        for d in subsets(full):
            for s in subsets(d):
                for i in bits:
                    moves=pivot(s,i)
                    m,u=triple(s)
                    self.assertEqual(sum(z[0] for z in moves),1)
                    total=0
                    gain=entropy([z[0] for z in moves])
                    for prob,b,active,forced in moves:
                        a,g=pair(active,forced)
                        total+=prob*(a+b)
                        gain+=prob*g
                        compatible={v for v in words(s) if bool(v&i)==bool(b)}
                        self.assertEqual(compatible,
                            {v+(i if b else 0) for v in subsets(full^i)
                             if (v or not active) and v&forced==forced})
                        if b:
                            a1,g1=triple(s|i)
                            self.assertLess(abs(a1-a-1),tol)
                            self.assertLess(abs(g1-g),tol)
                        else:
                            # Public miss. An old label in the remaining
                            # pair is a guaranteed payable pivot if it is
                            # the only old label there.
                            old=d&~i
                            for j in bits:
                                if j!=i and old&~j==0:
                                    self.assertTrue(active or forced&j)
                    self.assertLess(abs(total-m),tol)
                    self.assertLess(abs(gain-u),tol)

    def test_exception_classification(self):
        seen=set()
        for d in subsets(full):
            for mask in range(1,8):
                if mask.bit_count()>=2:
                    if not d&~mask:
                        self.assertTrue(all(s&mask for s in subsets(d) if s))
                    else:
                        self.assertEqual(d|mask,full)
                    continue
                if not d&~mask:
                    self.assertTrue(all(mask&s for s in subsets(d) if s))
                else:
                    # Silent split may leave a loose pair only
                    # after two distinct labels have occurred.
                    self.assertGreaterEqual((d|mask).bit_count(),2)
                    for nxt in subsets(full^mask)[1:]:
                        if d|mask|nxt!=full:
                            self.assertEqual(nxt,d&~mask)
                            seen.add((mask,nxt))
        self.assertEqual(len(seen),6)
