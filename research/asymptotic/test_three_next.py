"""Exact checks for THREE_NEXT.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_two_partners import power

names='xbcytu'
cases=['xb','xy','bc','by','bt','yt','xctu','c']
families=[[w for w in range(8) if f>>w&1] for f in range(1,256)
          if all(not f>>w&1 or all(f>>(w|v)&1 for v in range(8))
                 for w in range(8))]


def words():
    # Every polynomial is represented by coefficients of 1 through z^5.
    out={}
    for name in ['direct']+cases:
        mask=0 if name=='direct' else sum(1<<names.index(i) for i in name)
        data=[]
        for a in range(8):
            j=[0]*6
            k=[0]*6
            for v in range(1,8):
                w=a*8+v
                if not w&9:
                    continue
                deg=w.bit_count()-1
                if not w&50:
                    k[deg]+=1
                elif not mask:
                    j[deg]+=1
                elif bool(w&mask)!=(name=='c'):
                    j[deg]+=2
            data.append((j,k))
        out[name]=data
    return out


def endpoint(d,polys):
    z=power(d)
    A=power(F('2.828')+F('.35')*d)
    B=power(F('1.444')+F('.42')*d)
    p=[z**k for k in range(6)]
    # Convert all rational comparisons to integers with a common scale.
    import math
    costs=[(A if a&1 else B)*p[a.bit_count()]*F('1.001') for a in range(8)]
    scale=math.lcm(*(v.denominator for v in p+costs))
    q=[int(v*scale)*2 for v in p]
    cost=[int(v*scale) for v in costs]
    def mass(a):
        return sum(x*y for x,y in zip(a,q))
    out={}
    for tag,data in polys.items():
        rows=[(cost[a],mass(j),mass(k)) for a,(j,k) in enumerate(data)]
        low,high=(0,1),(1,1)
        for s in families:
            i,j,k=[sum(row) for row in zip(*(rows[a] for a in s))]
            if j>k:
                if (i-k)*low[1]>low[0]*(j-k):
                    low=i-k,j-k
            elif j<k:
                if (k-i)*high[1]<high[0]*(k-j):
                    high=k-i,k-j
            elif k<i:
                low=2,1
        out[tag]=F(*low),F(*high)
    return out


class ThreeNext(TestCase):
    def test_grid(self):
        assert __debug__
        self.assertEqual(len(families),19)
        p=words()
        old=endpoint(F(-24),p)
        for i in range(-24*64+1,4*64+1):
            new=endpoint(F(i,64),p)
            for tag in cases:
                assert any(max(old[t][0],new[t][0])<=min(old[t][1],new[t][1])
                           for t in (tag,'direct')),(i,tag)
            old=new
