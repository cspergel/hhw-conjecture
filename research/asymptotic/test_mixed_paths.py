"""Fixed rational witnesses for MIXED_PATHS.md, using the Path crossings table."""
from fractions import Fraction as F
from unittest import TestCase
from test_path_crossings import t, singles

# m, mask, percentage, tilt/hold/prediction for the threshold, same
# for the uniform policy, uniform cost in thousandths of one test.
ROWS=[
    (2, 1, 57, 975, 0, 26332, 1870, 0, 50000, 118),
    (3, 1, 73, 935, 1, 9427, 1425, 1, 46371, 64),
    (4, 1, 65, 985, 0, 25703, 1330, 1, 48244, 43),
    (5, 1, 73, 1020, 1, 26014, 1425, 1, 47243, 27),
    (6, 1, 71, 1070, 1, 28398, 1630, 1, 48403, 46),
    (7, 1, 73, 1075, 1, 25488, 1510, 1, 48204, 35),
    (8, 1, 73, 1105, 1, 26999, 1540, 1, 48432, 42),
    (9, 1, 73, 1090, 1, 24708, 1480, 1, 48524, 40),
    (10, 1, 73, 1050, 1, 26941, 1365, 1, 48596, 33),
    (11, 1, 73, 1055, 1, 26089, 1345, 1, 48641, 30),
    (12, 1, 73, 1050, 1, 27079, 1320, 1, 48789, 29),
    (13, 1, 73, 1050, 1, 26726, 1300, 1, 48850, 27),
    (14, 1, 73, 1045, 1, 27008, 1285, 1, 48945, 25),
    (15, 1, 73, 1045, 1, 27017, 1270, 1, 49003, 24),
    (16, 1, 73, 1040, 1, 26935, 1255, 1, 49070, 23),
    (17, 1, 73, 1040, 1, 27082, 1245, 1, 49121, 22),
    (18, 1, 73, 1040, 1, 27435, 1230, 1, 49172, 21),
    (19, 1, 73, 1040, 1, 27652, 1220, 1, 49215, 20),
    (20, 1, 73, 1035, 1, 27248, 1210, 1, 49257, 19),
    (21, 1, 73, 1035, 1, 27464, 1205, 1, 49293, 18),
    (22, 1, 73, 1035, 1, 27713, 1195, 1, 49327, 17),
    (23, 1, 73, 1030, 1, 27132, 1190, 1, 49358, 16),
    (24, 1, 73, 1030, 1, 27344, 1180, 1, 49387, 16),
    (25, 1, 73, 1030, 1, 27544, 1175, 1, 49413, 15),
    (26, 1, 73, 1030, 1, 27748, 1170, 1, 49438, 15),
    (27, 1, 73, 1030, 1, 27947, 1165, 1, 49461, 14),
    (2, 5, 78, 915, 0, 28298, 1870, 0, 50000, 118),
    (4, 4, 79, 925, 0, 23827, 1560, 0, 50000, 93),
    (4, 5, 100, 840, 0, 23066, 840, 0, 23066, 0),
    (4, 17, 100, 840, 0, 23066, 840, 0, 23066, 0),
    (4, 21, 100, 625, 0, 15379, 625, 0, 15379, 0),
]


def mix(x,y,target):
    assert x[0]<target<y[0]
    a=(y[0]-target)/(y[0]-x[0])
    assert a*x[0]+(1-a)*y[0]==target
    return a,a*x[1]+(1-a)*y[1]


def full(c,target):
    # Private mixture of two tilts. Entropy concavity suffices.
    option=(0,0,0,c,())
    lo,hi=10,600
    while hi-lo>1:
        k=(lo+hi)//2
        if t.exact(option,F(k,100))[0]<target:
            lo=k
        else:
            hi=k
    return mix(t.exact(option,F(lo,100)),t.exact(option,F(hi,100)),target)[1]


def line(m,i,k,hold,r):
    target,price=t.data[t.path(m)]
    z=F(k,1000)
    r=F(r,100000)
    assert 0<r<1
    a,b=t.chain_counts(False,m,i,0)
    miss=(0,0,0,a,())
    if hold:
        assert i==1 and m>=3
        miss=(2,1,1,(1,1),()) if m==3 else (1,1,0,(1,),t.path(m-2))
    hit=(0,0,0,b,())
    s,g=mix(t.exact(miss,z),t.exact(hit,z),target)
    g+=price+s*t.lg(r/s)+(1-s)*t.lg((1-r)/(1-s))
    f=price+full(tuple(x+y for x,y in zip(a,b)),target)+t.lg(1-r)
    return f,g,s


class MixedPaths(TestCase):
    def test_affine(self):
        self.assertTrue(__debug__)
        for m,i,k,x,h,r,y,j,u,c in ROWS:
            for limit,z,keep,pred,floor in [(F(k,100),x,h,r,F('.0005')),
                                            (F(1),y,j,u,-F(c,1000))]:
                f,g,s=line(m,i,z,keep,pred)
                self.assertGreater(min(f,limit*g+(1-limit)*f),floor+F('1e-8'),(m,i,z))

    def test_coverage(self):
        masks={(m,i) for m,i,*_ in ROWS}
        self.assertEqual(len(masks),len(ROWS))
        for m in range(2,7):
            for j in range(1,m):
                if (m,j)!=(4,2):
                    s=t.path(m)
                    self.assertTrue(t.check(s,0,t.small(s,1<<j,0,True)))
            if m not in (2,4):
                s=t.path(m)
                self.assertTrue(t.check(s,0,t.small(s,1+(1<<m),0,True)))
            for i in singles(t.path(m)):
                rev=int(format(i,'0%db'%(m+1))[::-1],2)
                self.assertIn((m,min(i,rev)),masks)
        for m in range(7,28):
            self.assertIn((m,1),masks)
            for i in [1+(1<<m)]+[1<<j for j in range(1,m)]:
                self.assertTrue(t.check(t.path(m),0,t.large(False,m,i,0,True)))

    def test_counts(self):
        for m,i,*_ in ROWS:
            if m>10:
                continue
            rows=[[0]*(m+2) for _ in range(2)]
            for w in range(1<<(m+1)):
                if all(w&c for c in t.path(m)):
                    rows[int(bool(w&i))][w.bit_count()]+=1
            self.assertEqual(tuple(map(tuple,rows)),t.chain_counts(False,m,i,0))

    def test_miss_tail(self):
        for m in range(3,28):
            neg=t.chain_counts(False,m,1,0)[0]
            suffix=t.chain_counts(False,m-2,0,0)[0]
            self.assertEqual(neg,(0,)+suffix+(0,))


HIGH=[
    (10, 96, 1875, 1, 67377),
    (11, 96, 1840, 1, 68115),
    (12, 96, 1805, 1, 68845),
    (13, 96, 1775, 1, 69463),
    (14, 96, 1750, 1, 70110),
    (15, 96, 1725, 1, 70641),
    (16, 96, 1705, 1, 71203),
    (17, 92, 1495, 1, 64321),
    (18, 92, 1480, 1, 64728),
    (19, 92, 1465, 1, 65069),
    (20, 92, 1455, 1, 65515),
    (21, 92, 1440, 1, 65757),
    (22, 92, 1430, 1, 66115),
    (23, 92, 1420, 1, 66433),
    (24, 92, 1410, 1, 66717),
    (25, 92, 1400, 1, 66966),
    (26, 92, 1390, 1, 67184),
    (27, 92, 1380, 1, 67370),
]


def h_lower(z):
    return z*t.lg(1/z)+(1-z)*t.lg(1/(1-z))


def coupled(m,i):
    unit=(1,)
    spare=(1,1)
    lowtilt=hightilt=F(1)
    if (m,i)==(2,5):
        # Immediate triangle reduction then assign the spare.
        low=(1,2,0,unit,())
        high=(2,0,2,spare,())
    elif (m,i)==(4,4):
        low=(2,1,0,(1,2,1),())
        high=(3,0,2,(1,2,1),())
        lowtilt=hightilt=F('.89')
    elif m==2:
        low=(1,1,0,spare,())
        high=(2,0,1,spare,())
        lowtilt=hightilt=F('2.118926')
    elif m==3:
        low=(2,1,1,spare,())
        lowtilt=F('2.181015')
        high=(1,0,0,unit,t.path(2))
    else:
        low=(1,1,0,unit,t.path(m-2))
        high=(1,0,0,unit,t.path(m-1))
    M,H=t.data[t.path(m)]
    s,g=mix(t.exact(low,lowtilt),t.exact(high,hightilt),M)
    return s,g+H


class HighMiss(TestCase):
    def test_high(self):
        self.assertEqual([m for m,*_ in HIGH],list(range(10,28)))
        for m,k,z,keep,r in HIGH:
            a=F(k,100)
            f,g,s=line(m,1,z,keep,r)
            self.assertGreater(min(g,a*g+(1-a)*f),F('.00051'))

    def test_coupled(self):
        for m,i,k in [(2,5,750),(4,4,890),(2,1,995),(3,1,990),
                      (4,1,955),(5,1,970),(6,1,995),(7,1,985),
                      (8,1,995),(9,1,985)]:
            s,g=coupled(m,i)
            a=F(k,1000)
            self.assertTrue(0<s<a<1)
            self.assertGreater(g+a*h_lower(s/a)-h_lower(s),F('.00051'),(m,i))
            self.assertEqual(a*(s/a),s)


def check_split(s,j,c,opts,margin):
    # The zero-depth option is proposed with a -1 offset. Recompute
    # it with a real assignment and explicitly remove the depth below.
    M,H=t.data[s]
    target=M+j*t.P
    zero=(0,0,-1,c,())
    pair=t.proposed_pair([zero]+opts,float(target))
    assert len(pair)==2
    vals=[]
    for _,_,o,k in pair:
        assert 100000<=k<=6000000
        if o==zero:
            l,v=t.exact((0,0,0,c,()),F(k,1000000))
            v-=1
        else:
            assert o in opts
            l,v=t.exact(o,F(k,1000000))
        vals.append((l,v))
    assert sum(o==zero for _,_,o,_ in pair)==1
    (a,x),(b,y)=vals
    assert a+F('1e-8')<target<b-F('1e-8')
    h=H-margin
    assert (b-target)*(x+h)+(target-a)*(y+h)>F('1e-7')


class Split(TestCase):
    def test_split(self):
        from test_path_crossings import TWO,A
        self.assertTrue(__debug__)
        for s,i,margin in [(t.path(2),5,'.122'),(t.path(4),4,'.0044'),
                           (t.path(4),17,'.031'),(TWO,9,'.012'),
                           (A,6,'.011'),(t.arm(3),6,'.061'),
                           (t.arm(3),8,'.048'),(t.arm(3),34,'.0008')]:
            c=t.weights(s,t.dim(s))
            check_split(s,0,c,t.small(s,i,0,True),F(margin))

    def test_free(self):
        from test_path_crossings import mul
        self.assertTrue(__debug__)
        for m in range(2,28):
            s=t.path(m)
            j=1 if m>=8 else 2
            opts=t.small(s,1,j,True) if m<=6 else t.large(False,m,1,j,True)
            if m>=8:
                c=mul(t.chain_counts(False,m,0,0)[0],(1,1))
                check_split(s,1,c,opts,F('.0048'))
            elif m in (2,4,6):
                c=mul(t.chain_counts(False,m,0,0)[0],t.binomial(2))
                check_split(s,2,c,opts,F('.001'))
            else:
                self.assertTrue(t.check(s,2,opts),m)
