"""Exact arithmetic for FIVE_LABELS.md."""
import unittest
from fractions import Fraction as Q
from itertools import product
from test_rational_pairs import Poly, power


def checks():
    # Only in these checks y=(4x)^(1/30).
    one = Poly({0:1})
    x = Poly({30:Q(1,4)})
    u = one+x
    lo, hi = Q('1.259921'), Q('1.259922')
    assert lo**3 < 2 < hi**3
    w, W = Poly({10:lo}), Poly({10:hi})
    T = Poly({39:1})
    A = Poly({73:Q('.273')})
    D = Poly({75:Q('.396851')})
    B = u*u-one
    P = u*u*u-one
    Z = x*x*(3*one+x)*u
    H = x*P*u+x*x*u*u
    yield 'center P4', 2*x*u*B-A
    yield 'both P4', 2*(Z-x*x)-A
    yield 'center a', 2*x*B*u*u-D
    yield 'center d', 2*x*P*u-D
    yield 'two leaves', 2*(H-x*B)-D
    yield 'e good bound', Z-x*P
    for name,R,M,L in [('P4',Z,x*B,A),('D5',H,Z,D)]:
        yield name+' with T', 2*(R*P-M*B)-L*T
        yield name+' with waiting forced', 2*(R*u-M)-Q('.899')*W*L
        yield name+' with waiting both', 2*(R*(u+one)-M)-Q('1.792')*W*L
    yield 'two P4', 2*(Z*Z-x*x*B*B)-A*A
    yield 'two D5', 2*(H*H-Z*Z)-D*D
    yield 'P4 and D5', 2*(Z*H-x*B*Z)-A*D
    # name, raw, leaf good, price, residual price, single, old, fresh
    for name,R,M,L,V,s,o,f in [
            ('P4',Z,x*B,A,2*x*x*w,'.194','.83','1'),
            ('bc',H,Z,D,A,'.2','.53','.59'),
            ('e',H,x*P,D,x*T,'.4','.6','1')]:
        for label,i,j,p in [('single',0,0,s),('old',0,1,o),('fresh',1,0,f)]:
            p = Q(p)
            yield name+label, (2*p*(R*power(u,i+j)-M)+2*(1-p)*V
                                -L*power(W,i)*power(u,j))
            if i+j and not (name=='bc' and i):
                yield name+label+' forced', 2*p*R-L*power(W,i)
    yield 'bc fresh old', 2*(H*u*u-Z)-D*W*u
    yield 'bc two fresh', 2*(H*u*u-Z)-D*W*W

def words(size, clauses):
    return [v for v in product((0,1),repeat=size)
            if all(any(v[i] for i in clause) for clause in clauses)]


def enumerator(vs):
    result = Poly()
    for v in vs:
        j = sum(v)
        result[j] = result.get(j,0)+1
    return result


class FiveLabels(unittest.TestCase):
    def test_entrance(self):
        self.assertGreater((4*Q('.396851'))**3, 4)
        self.assertEqual(36*16, 64*9)

    def test_contacts(self):
        for name, poly in checks():
            with self.subTest(case=name):
                self.assertTrue(poly.certified())

    def test_layers(self):
        x = Poly({1:1})
        u = Poly({0:1})+x
        B = 2*x+x*x
        P = B+x*u*u
        Z = x*x*(3*Poly({0:1})+x)*u
        H = x*P*u+x*x*u*u
        for n,edges,price,leaves,miss in [
                (4,[(0,1),(0,2),(2,3)],Z,[1,3],x*x),
                (5,[(0,1,2),(0,3),(3,4)],H,[1,2,4],x*B)]:
            vs = words(n,edges)
            self.assertEqual(enumerator(vs),price)
            self.assertEqual(set(price), set(range(2,n+1)))
            self.assertGreater(price[2],1)
            for i in leaves:
                good = [v for v in vs if not v[i]]
                expected = x*B if n==4 else (x*P if i==4 else Z)
                self.assertEqual(enumerator(good),expected)
                for j in leaves:
                    if j != i:
                        self.assertEqual(enumerator([v for v in good if not v[j]]),miss)

    def test_terminal(self):
        for c,j,k in [(Q('.396851'),75,5),(Q('.273'),73,4)]:
            self.assertLess(c**30*4**j, 2**(26*k))
            self.assertGreaterEqual(j-60,3*k)
            self.assertGreaterEqual(30*k-j,3*k)


if __name__ == '__main__':
    unittest.main()
