"""Joint draws in JOINT_DRAW.md. All bounds use rational endpoints."""
from fractions import Fraction as F
from unittest import TestCase
from test_padding_odds import log

# x,b,c,y use 1,2,4,8. Mask includes only the old four labels.
# k, preferred leaf (1=hit-miss, 2=hit-hit), tilt, private continuation
ROWS = [
    (1,0,2,1,True),
    (2,0,1,1,False),(2,1,1,2,False),(2,2,2,1,True),
    (6,0,2,1,False),(6,1,2,1,True),
    (10,1,2,1,True),(14,0,2,1,True),
    (8,0,1,F(3,2),False),(8,2,2,1,True),
    (0,1,1,1,False),(0,2,1,F(3,2),False),(0,4,2,1,True),
]
P0=F(19098300562,10**11)
P1=P0+F(1,10**11)



def outcomes(row):
    mask,k,pref,tilt,private=row
    for i in range(1<<(4+k)):
        if not i&7:
            continue
        leaf=0 if not i&9 else 1+int(bool(i&(mask|(~15))))
        pair=leaf==0 or (mask==6 and k==0 and leaf==2)
        credit=int(pair and i&6==6)
        depth=1+int(leaf!=0 and (not private or leaf==2))
        yield i,leaf,credit,depth


def interval(row,j):
    mask,k,pref,tilt,private=row
    t=tilt if pref==j else 1
    z0=z1=m0=m1=0
    for i,leaf,credit,depth in outcomes(row):
        if j!=leaf:
            continue
        w=i.bit_count()
        factor=2**(1+depth+credit)*t**w
        low=factor*P0**w*(1-P1)**(4+k-w)
        high=factor*P1**w*(1-P0)**(4+k-w)
        z0+=low
        z1+=high
        m0+=w*low
        m1+=w*high
    return m0/z1,m1/z0,log(z0)+m1/z0*log(F(1,t))


class Draw(TestCase):
    def test_joint(self):
        self.assertGreater((3-4*P0)**2,5)
        self.assertLess((3-4*P1)**2,5)
        for row in ROWS:
            mask,k,pref,tilt,private=row
            lo,hi,g=interval(row,0)
            a,b,h=interval(row,pref)

            # mu=1/2+4p
            target0=F(1,2)+(5+k)*P0
            target1=F(1,2)+(5+k)*P1
            l0=(target0-hi)/(b-lo)
            l1=(target1-lo)/(a-hi)
            self.assertTrue(hi<target0<target1<a,row)
            self.assertTrue(0<l0<=l1<1,row)
            self.assertGreater(h,0)
            self.assertGreater(min(0,g)+l0*h,F(7,1000),row)

    def test_pair_rules(self):
        for row in ROWS:
            for i,j,c,d in outcomes(row):
                if j==0:
                    self.assertFalse(i&9)
                    self.assertTrue(i&6)
                if row[:2]==(6,0) and j==2:
                    self.assertTrue(i&6 and i&9)
                if c:
                    self.assertEqual(i&6,6)
                self.assertEqual(d,1+int(j==2 or (j==1 and not row[4])))

    def test_second_member(self):
        for k in range(9):
            self.assertTrue(any(m==2 and (k==j or private and k>=j)
                                for m,j,_,_,private in ROWS))


def poly(k,mask,j,hit):
    # Distribution of total weight on the preferred third branch.
    n=4+k+j
    second=10 if k==0 else 24
    full=mask|(((1<<j)-1)<<(4+k))
    counts=[0]*(n+1)
    for i in range(1<<n):
        if i&7 and i&9 and i&second and bool(i&full)==hit:
            counts[i.bit_count()]+=1
    return counts


def pairmul(a,b):
    # polynomial in p with 4p^2=6p-1
    x,y=a
    z,w=b
    return x*z-F(y*w,4),x*w+y*z+F(3*y*w,2)


def exact(counts):
    z=m=(0,0)
    for i,c in enumerate(counts):
        val=(16*c,0)
        for j in range(len(counts)-1):
            val=pairmul(val,(0,1) if j<i else (1,-1))
        z=tuple(a+b for a,b in zip(z,val))
        m=tuple(a+i*b for a,b in zip(m,val))
    return z,m


class Third(TestCase):
    def test_all(self):
        checked=0
        for k in (0,1):
            for mask in range(16<<k):
                for j in range(5):
                    if not mask+j or not any(poly(k,mask,j,False)):
                        continue
                    if (k,mask,j)==(1,16,1):
                        continue
                    miss=(mask==0 and j<=3) or (j==0 and mask in ((4,) if not k else (2,4,16)))
                    equal=j==1 and mask in ((4,) if not k else (2,4))
                    counts=poly(k,mask,j,not (miss or equal))
                    mass,mean=exact(counts)
                    def bounds(ab):
                        a,b=ab
                        return sorted([a+P0*b,a+P1*b])
                    lo,hi=bounds(mass)
                    target=F(1,2)+(5+k+j)*P1
                    self.assertGreater(bounds(mean)[0],hi*target,(k,mask,j))
                    if equal:
                        self.assertEqual(mass,(1,0))
                    else:
                        self.assertGreater(lo,1,(k,mask,j))
                    checked+=1
        print("Certified third masks",checked)
