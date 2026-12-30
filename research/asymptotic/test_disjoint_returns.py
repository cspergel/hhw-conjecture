"""Explicit fixed-weight state checks for DISJOINT_RETURNS.md."""
from functools import lru_cache
from itertools import combinations, product
from unittest import TestCase


def bits(x):
    return [1<<i for i in range(x.bit_length()) if x>>i&1]


def low(x):
    return x & -x


# Each group mask is disjoint. State also stores fixed defectives.
# Labels in none of the masks are fixed good.
def value(s, mode):
    f,p,b,t,d,_ = s
    l = f.bit_count()+len(p)
    return max(0,min(l-1,(l+3*d-2)//2))+len(p)+len(b)+mode*len(t)


@lru_cache(None)
def candidates(s):
    f,p,b,t,d,h = s
    ans = set()
    for ones in combinations(bits(f)+list(p),d):
        base = h+sum(ones)
        groups = [a for a in p if a not in ones]+list(b)+list(t)
        for extra in product(*map(bits,groups)):
            ans.add(base+sum(extra))
    return ans


def move(s,q,mode):
    f,p,b,t,d,h = s
    l = f.bit_count()+len(p)
    if q&h:
        return s,1,0
    for a in p:
        if a&q:
            x = low(a&q)
            return (f|(a^x),tuple(j for j in p if j!=a),b,t,d,h|x),1,0
    for a in b:
        if a&q:
            return (f,p,tuple(j for j in b if j!=a),t,d,h|low(a&q)),1,0
    for a in t:
        if (a&q).bit_count()>=2:
            x = low(a&q)
            y = low((a&q)^x)
            return (f,p,b+(x|y,),tuple(j for j in t if j!=a),d,h),1,0
    u = q&f if d else 0
    if u and l == d+1:
        x = low(u)
        return (f^x,p,b,t,d-1,h|x),1,0
    touched = [a for a in t if a&q]
    if touched:
        a = touched[0]
        rem = tuple(j for j in t if j!=a)
        if len(touched)==1 and not u:
            return (f,p,b+(a^ (q&a),),rem,d,h),0,0
        if mode==1:
            return (f,p,b,rem,d,h|(a&q)),1,0
        if u:
            return (f^low(u),p,b,rem,d,h|(a&q)),1,2
        c = touched[1]
        return (f,p,b+(c^(c&q),),tuple(j for j in rem if j!=c),d,h|(a&q)),1,2
    if not u:
        return s,0,0
    if u.bit_count()==1:
        return (f^u,p,b,t,d,h),0,0
    a = low(u)
    a |= low(u^a)
    if l<=3*d:
        return (f^a,p+(a,),b,t,d-1,h),1,0
    if a==u:
        return (f^a,p,b,t,d,h),0,0
    a |= low(u^a)
    return (f^a,p,b,t+(a,),d-1,h),1,2-mode


def states(n):
    for p,b,t in product(range(n//2+1),range(n//2+1),range(n//3+1)):
        f = n-2*p-2*b-3*t
        if f<0:
            continue
        def masks(i,w,k):
            return tuple(((1<<w)-1)<<(i+w*j) for j in range(k))
        for d in range(f+p):
            if f+p<=3*d+2:
                yield ((1<<f)-1,masks(f,2,p),masks(f+2*p,2,b),
                       masks(f+2*p+2*b,3,t),d,0)


class Returns(TestCase):
    def test_states(self):
        count = 0
        for n in range(1,9):
            for s in states(n):
                old = candidates(s)
                self.assertTrue(old)
                if len(old)==1:
                    self.assertEqual(value(s,2),0)
                for q in range(1<<n):
                    for mode in (1,2):
                        r,hit,cost = move(s,q,mode)
                        f,p,b,t,d,_ = r
                        self.assertTrue(d<f.bit_count()+len(p)<=3*d+2)
                        self.assertLessEqual(value(s,mode)-value(r,mode),1+cost)
                        new = candidates(r)
                        self.assertTrue(new and new<=old)
                        self.assertTrue(all(bool(q&v)==hit for v in new))
                        if cost==2:
                            a = next(a for a in s[3] if a&q)
                            y = s[0]^f
                            if not y:
                                c = next(c for c in s[3] if c!=a and c&q)
                                y = c&q
                            self.assertEqual((a&q).bit_count(),1)
                            self.assertTrue(q&y and not a&y)
                            self.assertTrue(all(v&(a|y)==(a&q) for v in new))
                        count += 1
        print("local moves",count)

    def test_large_potential(self):
        def L(n,d):
            return max(0,min(n-1,(n+3*d-2)//2))
        for d in range(1,301):
            for n in range(d+1,3*d+3):
                if n==d+1:
                    self.assertEqual(L(n,d)-L(n-1,d-1),1)
                    continue
                self.assertLessEqual(L(n,d)-L(n-1,d),1)
                if n<=3*d:
                    self.assertLessEqual(L(n,d)-L(n-1,d-1),2)
                else:
                    self.assertLessEqual(L(n,d)-L(n-2,d),1)
                    self.assertLessEqual(L(n,d)-L(n-3,d-1),3)
