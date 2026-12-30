"""Exact local checks for LINKED_PATH.md, standard library."""
from itertools import combinations, product
from functools import lru_cache
from unittest import TestCase
from math import comb
from test_disjoint_returns import move, states, value, bits, low


def union(a):
    u = 0
    for x in a:
        u |= x
    return u


# The first six fields are a Disjoint Returns state. Each link stores
# its remaining two-defective words. Its active labels are their union.
def price(s):
    return value(s[:6],2)+sum((len(a)-1).bit_length() for a in s[6])


def step(s,q):
    f,p,b,t,r,h,links = s
    u = f&q if r else 0
    if q&h or any(q&a for a in p+b):
        v,hit,c = move(s[:6],q,2)
        assert not c
        return v+(links,),hit,0
    live = [a for a in links if q&union(a)]
    if live:
        a = live[0]
        plus = tuple(w for w in a if w&q)
        minus = tuple(w for w in a if not w&q)
        if not minus:
            return s,1,0
        mixed = len(live)>1 or u or any(q&x for x in t)
        hit = bool(mixed or len(plus)>len(minus))
        keep = plus if hit else minus
        n = 3 if len(keep)>=3 else len(keep)
        rest = tuple(x for x in links if x!=a)
        if n==1:
            h |= keep[0]
        else:
            rest += (keep[:n],)
        charge = max(0,(len(a)-1).bit_length()-1-(n-1).bit_length())
        assert not charge or (mixed and hit)
        return (f,p,b,t,r,h,rest),hit,charge
    touched = [a for a in t if a&q]
    if any((a&q).bit_count()>=2 for a in touched) or (
            u and f.bit_count()+len(p)==r+1) or not touched or (
            len(touched)==1 and not u):
        v,hit,c = move(s[:6],q,2)
        assert not c
        return v+(links,),hit,0
    if len(touched)>=2:
        a,c = touched[:2]
        words = tuple(x|y for x,y in product(bits(a),bits(c)) if (x|y)&q)
        assert len(words)==5
        return (f,p,b,tuple(i for i in t if i not in (a,c)),r,h,links+(words,)),1,0
    a = touched[0]
    t = tuple(i for i in t if i!=a)
    if u.bit_count()==1:
        return (f^u,p+(a^ (a&q),),b,t,r,h,links),0,0
    excess = f.bit_count()+len(p)-3*r
    if excess <= 0 or u.bit_count()>=3:
        v,hit,c = move(s[:6],u,2)
        assert hit and not c
        return v+(links,),1,0
    if excess == 1:
        return (f|low(a^ (a&q)),p,b,t,r,h|(a&q),links),1,0
    assert u.bit_count()==2 and excess==2
    return (f,p,b,t,r,h|(a&q),links),1,1


def masks(x):
    y = x
    while y:
        yield y
        y = (y-1)&x
    yield 0


@lru_cache(None)
def words_and_count(s):
    f,p,b,t,r,h,links = s
    groups = tuple(tuple(bits(a)) for a in p+b+t)+links
    # Enumerate actual lifted assignments on active labels.
    active = f | union(union(a) for a in groups)
    d = r+len(p+b+t)+2*len(links)
    ans = set()
    for ones in combinations(bits(active),d):
        w = sum(ones)
        if all(any(w&x==x for x in a) for a in groups):
            ans.add(w|h)
    # Independently multiply the small local polynomials.
    v = [1]
    for g in groups+((0,),)*f.bit_count():
        labels = union(g) if g!=(0,) else 1
        u = [0]*(labels.bit_count()+1-g[0].bit_count())
        for j in masks(labels):
            if any(j&x==x for x in g):
                u[j.bit_count()-g[0].bit_count()] += 1
        v = mul(v,u)
    return ans,v[r]


def mul(a,b):
    v = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j] += x*y
    return v


def examples():
    for n in range(1,9):
        for s in states(n):
            yield n,s+((),)
    five = (9,17,33,10,12)
    for n in (1,2,3):
        for s in states(n):
            if n==3 and s[0]!=7:
                continue
            for k in (2,3,5):
                for a in combinations(five,k):
                    yield n+6,s+( (tuple(x<<n for x in a),), )
    yield 10,(1,(),(),(14,),0,0,(tuple(x<<4 for x in five),))
    yield 13,(1,(),(),(),0,0,(tuple(x<<1 for x in five),tuple(x<<7 for x in five)))


class Linked(TestCase):
    def test_lifted(self):
        count = 0
        for n,s in examples():
            old,num = words_and_count(s)
            self.assertEqual(len(old),num)
            self.assertTrue(old)
            for q in range(1<<n):
                new,hit,c = step(s,q)
                self.assertLessEqual(price(s)-price(new),1+c)
                ans,num = words_and_count(new)
                self.assertEqual(len(ans),num)
                self.assertTrue(ans and ans<=old)
                self.assertTrue(all(bool(w&q)==hit for w in ans))
                count += 1
        print("lifted moves",count)

    def test_window(self):
        H = [sum(v.bit_count()==i and bool(v&7) and bool(v&56) and
                 bool(v&9) for v in range(64)) for i in range(2,7)]
        self.assertEqual(H,[5,14,14,6,1])
        a = [1]
        checks = 0
        for m in range(1,120):
            a = mul(a,H)
            if m<60:
                continue
            b = a[:2*m+1]
            for r in range(1,2*m+1):
                for _ in range(3):
                    b = [x+y for x,y in zip(b,[0]+b)]
                if 3*r>=2*m:
                    self.assertGreater(b[r]**20,1<<(60*(m+r)+m))
                    checks += 1
        self.assertEqual(checks,7200)
        print("window coefficients",checks)

    def test_example(self):
        a = [1]
        for _ in range(60):
            a = mul(a,[5,14,14,6,1])
        lifted = sum(x*comb(242,80-j) for j,x in enumerate(a[:81]))
        self.assertEqual(182+(lifted-1).bit_length(),611)
        self.assertEqual(182+(5**60*comb(242,80)-1).bit_length(),539)
