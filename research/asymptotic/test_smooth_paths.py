"""Endpoint checks for SMOOTH_PATHS. All prices in thousandths."""
from unittest import TestCase
from fractions import Fraction as Q
from itertools import product
import test_smooth_inventory as old


def path(m):
    if m<=0:
        return ()
    return ('P'+str(m),)


def arm(m):
    return ('T',) if not m else ('D'+str(m),)


def price(tag,B):
    if tag=='P1':
        return 2000-2*B,0
    if tag=='X':
        return 3000-2*B,1000
    if tag=='P2':
        return 2302,450
    if tag.startswith('P'):
        m=int(tag[1:])
        return 1000*m+389,450*m-350
    if tag=='D1':
        return 2041,1000
    if tag=='D2':
        return 3067,1000
    if tag.startswith('D'):
        m=int(tag[1:])
        return 1000*m+1067,450*m+200
    if tag.startswith('C'):
        m=int(tag[1:])
        return 1000*m+140,450*m
    if tag=='Z':
        return 3322,1000
    return old.PRICE[tag]


def endpoints(before,move):
    g,after=move
    def diff(B,index):
        def total(names):
            return sum(price(name,B)[index] for name in names)
        return g*(B if index==0 else 1000)+total(after)-total(before)-1000
    return (diff(0,1),max(diff(B,0) for B in old.BOUNDS))


def covers(before,moves):
    left,right=Q(0),Q(1)
    for move in moves:
        a,b=endpoints(before,move)
        if max(a,b)<=0:
            return True
        if a<=0:
            left=max(left,Q(-a,b-a))
        if b<=0:
            right=min(right,Q(a,a-b))
    return left>=right


class Paths(TestCase):
    def paid(self,before,*moves):
        self.assertTrue(covers(before,moves),(before,moves,[endpoints(before,m) for m in moves]))

    def test_old(self):
        for name in old.PRICE:
            E=old.SHAPE[name]
            for x in old.bits(old.union(E)):
                self.assertTrue(covers((name,),old.actions(E,x)),(name,x))
                hit,=old.actions(E,x,False)
                low,high=endpoints((name,),hit)
                self.assertLessEqual(low,0)
                self.assertLessEqual(high,844)
                if sum(bool(x&e) for e in E)==2:
                    self.assertLessEqual(high,0)
        for name,positions in dict(Y=[2],D1=[1,8]).items():
            E=old.SHAPE[name]
            for x in positions:
                pool=x|(1<<old.union(E).bit_length())
                self.assertTrue(covers((name,),old.actions(E,pool)))
        for name in ('T','Q'):
            E=old.SHAPE[name]
            fresh=1<<old.union(E).bit_length()
            self.assertTrue(covers((name,),old.actions(E,1|fresh)))
            self.assertTrue(covers((name,),old.actions(E,3,False)))
            self.assertTrue(covers((name,),old.actions((7,),1|fresh|2*fresh,False)))
            for other in ('T','Q'):
                self.paid((name,other),(0,('A',)))

    def test_mass(self):
        p=Q(190983,10**6)
        q=1-p
        # T, Q, A, Y unchanged. Check Z, path and arm bases.
        for name in ('Z','P2','P3','P4','D1','D2','D3'):
            E=old.SHAPE[name]
            n=old.union(E).bit_count()
            mass=sum(p**x.bit_count()*q**(n-x.bit_count()) for x in range(1<<n)
                     if all(e&x for e in E))
            self.assertGreater(mass**1000 * 2**price(name,0)[0],1,name)
        self.assertGreater((1-Q(619,1000)**5)**1000*2**140,1)
        self.assertLess(1-2*p,Q(619,1000))

    def test_endpoints(self):
        X=('X',)
        for m in range(2,25):
            self.paid(path(m),(0,X+path(m-1)),(1,X+path(m-2)))
            self.paid(path(m),(0,path(m+1)),(2,X+path(m-2)))
            if m==2:
                self.paid(path(m),(0,arm(2)))
                self.paid(path(m),(0,('P1','P1')))  # price of hidden triangle
            else:
                self.paid(path(m),(0,path(m+1)))
                self.paid(path(m),(0,('C'+str(m+1),)))
                self.paid(('C'+str(m+1),),(0,X+path(m-1)))
            for other in ('T','Q'):
                self.paid(path(m)+(other,),(0,arm(m+1)),(0,X+path(m-1)+(other,)))
            self.paid(arm(m),(0,arm(m+1)))
            self.paid(arm(m),(0,X+arm(m-1)),(1,X+arm(m-2)))
            self.paid(arm(m),(0,X+path(m)),(1,path(m+1)))
            self.paid(arm(m),(0,X+path(m-1)))
            for before,after in ((path(m),path(m-1)),(arm(m),arm(m-1)),(arm(m),path(m))):
                a,b=endpoints(before,(0,X+after))
                self.assertLessEqual(a,0)
                self.assertLessEqual(b,844)

    def test_joins_cuts(self):
        for i,j in product(range(2,13),repeat=2):
            self.paid(path(i)+path(j),(0,path(i+j+1)))
        for i,j in product(range(1,13),range(2,13)):
            self.paid(arm(i)+path(j),(0,arm(i+j+1)))
        for i,j in product(range(13),repeat=2):
            self.paid(path(i+j+2),(0,('X',)+path(i)+path(j)))
            self.paid(arm(i+j+2),(0,('X',)+arm(i)+path(j)))

    def test_gap(self):
        # Z's final private triple item with a fresh label.
        opts=list(old.actions(old.SHAPE['Z'],4|32))
        self.assertFalse(covers(('Z',),opts))
