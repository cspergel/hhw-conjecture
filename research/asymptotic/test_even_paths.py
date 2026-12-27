"""Rational local margins, full finite graphs, and lifetime accounting."""
from itertools import product
from collections import Counter
from unittest import TestCase
from test_network import Q,p,q,f,g,cs,low,y,unit
from test_history import census

tau=p+p*p*q
class Even(TestCase):
    def test_margins(self):
        self.assertGreater(Q('.091')+low(4*tau)/2,0)
        vals=[]
        for i in range(3):
            for e in range(1,4-i):
                for j,a in product(range(4-i-e),range(i+1)):
                    # p/tau=1/(1+pq) decreases on this interval.
                    fail=y(i,j)*(p/tau)**e
                    def lg(c,r):return low(1-fail/c**r)
                    if not i or (i==1 and a): term=lg(1,0)
                    elif i==1:
                        term=min(lg(Q('.77'),1),(lg(1,0)+lg(cs[1],1))/2)
                    else:term=lg(cs[2],2-a)
                    base=1+Q(i+a,2)*low(2*f)+Q(e,2)*low(4*tau)+j*low(2*g)
                    vals.append(((base+term+Q(260*a-34*bool(a),1000))/(1+j),(i,e,j,a)))
        self.assertEqual(len(vals),15)
        self.assertGreater(min(vals)[0],Q('.0092'))
        print('even local minimum',float(min(vals)[0]),min(vals)[1])

    def test_graphs(self):
        # Compare against the actual product mass by complete enumeration.
        # Paths are given as ordered sequences of real labels.
        graphs=[
         ([(0,1,2)],[(0,3,4),(1,5,6),(2,7,8)]),
         ([(0,1,2),(3,4,5)],[(0,6,3),(1,4),(2,5)]),
         ([(0,1,2),(3,4,5)],[(0,6,3),(1,7,4),(2,8,5)]),
         ([(0,1,2),(2,3,4)],[(0,5,3),(1,6),(4,7,8)]),
         ([(0,1,2),(3,4,5),(6,7,8)],[(0,9,3),(4,10,6),(7,1),(2,5),(8,11)]),
         ([(0,1,2),(3,4,5)],[(0,6,3),(1,7,8,4),(2,9,10)])]
        for triples,paths in graphs:
            T=list(map(set,triples))
            c,h,u=census(T,[{a[0],a[-1]} for a in paths])
            self.assertEqual(h,0)
            edges=T+[{b,d} for a in paths for b,d in zip(a,a[1:])]
            self.assertLessEqual(max(Counter(x for a in edges for x in a).values()),2)
            mask=[sum(1<<x for x in a) for a in edges]
            n=max(mask).bit_length()
            hist=Counter(x.bit_count() for x in range(1<<n) if all(x&m for m in mask))
            mass=sum(v*p**k*q**(n-k) for k,v in hist.items())
            price=0
            for a in paths:
                if len(a)==4:price+=182
                if not c[a[0]] or not c[a[-1]]:
                    price+=91 if len(a)==3 else 226
            self.assertGreater(len(edges)+low(mass)+Q(price,1000),Q(3*len(T),1000))

    def test_restrictions(self):
        # Fresh extension and reset with the port either good or defective.
        for x in (0,1):
            b,y,t=1,0,0
            self.assertTrue((x or b) and (b or y) and not(y or t))
            for d in (0,1):
                if not (x or d):continue
                self.assertTrue((x or d) and (d or b) and (b or y) and not(y or t))
        # Interior hit, outside singleton miss, port hit and outside reversion.
        for x,b,y in product((0,1),repeat=3):
            for condition in (b,not y and b,x and (b or y),y and (x or b)):
                if condition:self.assertTrue((x or b) and (b or y))
        self.assertEqual(1-2-1+2,0)
        self.assertEqual(3-2-1,0)
        self.assertLess(2*(1-3*p)/(1-p-Q(1,unit)),Q('1.1'))

    def test_flow(self):
        # Before, after, R, cleanup, z, births, detachments.
        for before,after,R,c,z,P,s in [
            (1,1,0,0,0,0,0), # extension or reversion
            (1,0,0,0,1,0,0), # promotion, middle hit or fresh miss
            (2,0,0,0,2,0,0), # join
            (0,1,0,0,0,0,1), # attached hit or detachment
            (1,0,0,1,0,0,1), # attached hit with immediate cleanup
            (0,0,0,1,0,0,2), # double detachment
            (1,0,1,0,0,0,0), # old R
            (0,1,0,0,0,1,0)]:
            self.assertEqual(after-before+R+2*c+z,P+s)
        for J,M,X,V,cut,G in product(range(4),repeat=6):
            if V+X+cut+G==2*J+M:
                self.assertEqual(390*X+182*V-650*J-540*cut+M,
                                 65*X-143*V-865*cut-325*G+326*M)
        self.assertLess(326,2*226)
        self.assertGreater(70*(Q(1,3)-p-Q(1,unit)),9)

    def test_return_cycles(self):
        for i,j in product(range(4),repeat=2):
            if not i+j:continue
            m=i+j+2
            r=(m+1)//2
            self.assertEqual(2+m%2+m-1-Q(7*r,3),1-Q(r,3))
            self.assertLessEqual(390*(r-2)-160-325*((i==3)+(j==3))-226*((i>0)+(j>0)),0)
            for s in [0,1]:
                self.assertGreater(1-Q(r,3)-Q('.083')*2*r/3-Q('.0225')*(1-s),
                                   Q('.165')+Q('.022')*s-Q('.390')*(r-2))
            # Enumerate all lifted spares and all choices of first touch.
            for bits in product([0,1],repeat=m):
                hit=lambda b:all(b[k] or b[(k+1)%m] for k in range(m))
                if hit(bits) and not all(bits):
                    self.assertNotEqual(bits,bits[1:]+bits[:1])
                    self.assertTrue(hit(bits[1:]+bits[:1]))
                if all(bits[::2]):
                    self.assertTrue(hit(bits))
                if all(bits[k] for k in range(0,m-m%2,2)):
                    self.assertEqual(hit(bits),bool(not m%2 or bits[-1] or bits[-2]))
                    if hit(bits):
                        for k in range(m):
                            shifted=bits[-k:]+bits[:-k]
                            self.assertTrue(shifted[k] and hit(shifted))

