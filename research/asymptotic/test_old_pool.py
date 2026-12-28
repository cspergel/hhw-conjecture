"""Rational anchors and tail certificate for OLD_POOL.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_padding_odds import log

S=10**14
P=F(1909830056250525758,10**19)
U=P+F(1,10**19)
A=F(62,100)


def round_bound(x,up):
    return F(-((-x*S)//1) if up else (x*S)//1,S)


def trace(which,up):
    p,q=(U,1-P) if up else (P,1-U)
    # Initial T, with b unrestricted, defective, or good.
    if which=='all':
        a,b=2*p,2*q*p*(1+q)
        c,d=a*(1+2*p),4*q*p
    elif which=='b1':
        a,b=2*p*p,2*q*p
        c,d=a*(2+p),b*(1+p)
    else:
        a,b=2*p*q,2*p*q*q
        c,d=a*(1+p),b
    for i in range(1,101):
        a,b,c,d=[round_bound(t,up) for t in (
            2*p*(a+b),2*q*a,2*p*(a+b+c+d),2*q*c)]
        yield ((2*a,2*c),(2*b,2*d),(2*(a+b),2*(c+d)))


def ranges():
    seq={(b,u):list(trace(b,u)) for b in ('all','b1','b0') for u in [0,1]}
    for name in ('e1','e0','all','b1','b0'):
        b=name if name[0]=='b' else 'all'
        col={'e1':0,'e0':1}.get(name,2)
        for m in range(2,101):
            z0,w0=seq[b,0][m-1][col]
            z1,w1=seq[b,1][m-1][col]
            yield name,m,(z0,z1,w0/z1,w1/z0)


def score(z,lo,hi,c,r,m):
    # lo and hi bound m lambda. Use a chi-square bound for the coding cost.
    loss=max((lo-c)**2,(hi-c)**2)*F(1443,1000)/(c*(1-c/m))
    return min(lo*log(z*r),hi*log(z*r))-loss


class OldPool(TestCase):
    def test_all(self):
        self.assertLess((3-4*U)**2,5)
        self.assertGreater((3-4*P)**2,5)
        tab={}
        for name,m,(z,Z,l,h) in ranges():
            self.assertGreater(l,F(1,2)+(m+4)*U)
            low=m*(4*P-F(1,2))/(h-1-m*P)
            high=m*(4*U-F(1,2))/(l-1-m*U)
            self.assertTrue(0<low<=high<m)
            tab[name,m]=(z,low,high)
            if m in (30,31):
                self.assertGreater(l,F(617,1000)*m+F(8,10))
                self.assertLess(h,F(619,1000)*m+F(16,10))
        for name in ('e1','e0','all','b1','b0'):
            a,b=tab[name,30][0],tab[name,31][0]
            lo=min(a,b)
            hi=max(a,b)+F(1,10**9)
            for key,m,(z,Z,l,h) in ranges():
                if key==name and m in (30,31):
                    self.assertLess(Z,hi)
            self.assertLess(F(617,1000)*(2-2*P*lo/hi),1)
            self.assertGreater(F(619,1000)*(2-2*U*hi/lo),1)
            tab[name,101]=(lo,F(606,1000),F(629,1000))
        self.assertGreater((4*P-F(1,2))/(F(619,1000)-P+F(6,1000)),F(606,1000))
        self.assertLess((4*U-F(1,2))/(F(617,1000)-U-F(2,1000)),F(629,1000))
        for m in range(2,102):
            def g(name,c=A,r=1):
                return score(*tab[name,m],c,r,m)
            for arm,h,t in [('e',F(33,100),F(4,100)),('b',F(45,100),F(5,100))]:
                hc=F([45,49,52,53,54,55,56,56,57][m-2],100) if m<=10 else F(59,100) if m<=30 else A
                for s in [h,1]:
                    self.assertGreater(s*g('all',hc)+(1-s)*g(arm+'1',hc),0,(arm,m,s))
                c=A
                for s in [0,t]:
                    self.assertGreater(s*g('all',c,t)+(1-s)*g(arm+'0',c,1-t),0,(arm,m,s))
            self.assertGreater(log(tab['all',m][0])+F(34,100)*log(F(34,100))
                               +F(66,100)*log(F(66,100)),0)
        self.assertGreater(1-(1-P)**2,F(34,100))
        self.assertGreater(1-(1-P)**3,F(46,100))

    def test_direct_assignments(self):
        from test_joint_draw import exact
        for name,m,(z,Z,l,h) in ranges():
            if m>6:
                continue
            which={'e':m+2,'b':1}.get(name[0])
            counts=[0]*(m+4)
            for i in range(1<<(m+3)):
                if not i&7 or not i&9 or any(not i&(3<<k) for k in range(3,m+2)):
                    continue
                if which is not None and (i>>which)&1!=int(name[1]):
                    continue
                counts[i.bit_count()]+=1<<(m-2)
            mass,moment=exact(counts)
            for p in [P,U]:
                v=mass[0]+p*mass[1]
                avg=(moment[0]+p*moment[1])/v
                self.assertTrue(z<=v<=Z and l<=avg<=h,(name,m))

    def test_first_miss(self):
        from test_joint_draw import exact
        for m in range(2,11):
            counts=[0]*(m+4)
            for i in range(1<<(m+3)):
                if not i&7 or i&9:
                    continue
                counts[i.bit_count()]+=2 if i&6==6 else 1
            # exact uses factor 16, a first miss uses 4.
            mass,moment=exact(counts)
            self.assertEqual(mass,(4,0))
            self.assertEqual(moment,(4,4*m))
