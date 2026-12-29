"""Check CROSS_ARMS.md with a separate instance of the Pending verifier."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from pathlib import Path
from types import SimpleNamespace
from unittest import TestCase
import runpy

t=SimpleNamespace(**runpy.run_path(str(Path(__file__).with_name("test_pending.py"))))
A=t.arm(1)
P2=t.path(2)
U=(7,9,112,144,130)
TWO=(3,6,24,48)
AA=(7,9,112,144)
AAA=AA+(1792,2304)
t.data[A]=(F('1.742'),F(2))
t.data[P2]=(F('1.542'),F('2.126'))
t.data[U]=(F('3.75'),F('4.942'))
t.data[TWO]=tuple(2*x for x in t.data[P2])


def extra_check(state,i,j,private,margin=F(0)):
    copies=t.dim(state)//4
    opts=t.small(state,i,j,private)
    # AA and AAA are only input keys. Do not offer them as successors.
    assert state not in t.data
    t.data[state]=tuple(copies*x for x in t.data[A])
    try:
        return t.check(state,j,opts,-margin)
    finally:
        del t.data[state]


class Cross(TestCase):
    def test_original(self):
        # Replay every inherited move with the modified constants.
        old=t.Pending()
        old.test_constants()
        old.test_counts()
        old.test_extend()
        old.test_small()
        old.test_long()

    def test_discharge(self):
        for s in t.data:
            if s in (t.TRI,TWO):
                continue
            if s==U:
                c=t.weights(s,8)
                cost=26
            elif s[0]==7:
                c=t.chain_counts(True,len(s)-1,0,0)[0]
                cost=96 if s==t.arm(0) else 38 if s==A else 70
            elif s==t.path(len(s)):
                c=t.chain_counts(False,len(s),0,0)[0]
                cost=165 if s==t.path(3) else 69 if s==P2 else 105
            else:
                c=t.weights(s,t.dim(s))
                cost=177 if s==t.BOW else 25
            self.assertTrue(t.check(s,0,[(0,0,0,c,())],F(cost,1000)-1),s)

    def test_bridge(self):
        count=0
        for i in range(1,256):
            if any(i&x==x for x in U):
                continue
            for j in range(8):
                if t.check(U,j,t.small(U,i,j,True)):
                    break
                self.assertTrue(t.check(U,j,t.small(U,i,j,False)),(i,j))
                count+=1
        print("Bridge rows using both-answer menu",count)

    def test_cross(self):
        self.assertTrue(t.check(A,0,t.small(A,1,0,True)))
        # Side-only, root-only, both sides, side and root, all three.
        for a,b in combinations_with_replacement((2,8,6,10,14),2):
            i=a+16*b
            limit={(2,2):2,(2,8):1}.get((a,b),0)
            for j in range(limit):
                self.assertTrue(extra_check(AA,i,j,False,F('.0001')),(i,j))
            self.assertTrue(extra_check(AA,i,limit,True),(i,limit))
        for a,b,c in combinations_with_replacement((2,8),3):
            i=a+16*b+256*c
            self.assertTrue(extra_check(AAA,i,0,True),i)

    def test_tight_rows(self):
        for i,held in ((34,TWO),(130,U)):
            opts=t.small(AA,i,0,False)
            pair=t.proposed_pair(opts,float(2*t.data[A][0]))
            self.assertIn(held,[r[2][-1] for r in pair])
            expected=([(0,2,0,(1,),TWO), (0,0,0,(0,0,0,4,22,36,25,8,1),())]
                      if i==34 else [(1,2,0,(1,2,1),P2), (0,0,0,(1,),U)])
            tilts=(1000000,1259921) if i==34 else (865537,1000000)
            self.assertTrue(all(opt in opts for opt in expected))
            (l,x),(h,y)=[t.exact(opt,F(r,1000000)) for opt,r in zip(expected,tilts)]
            m=F('3.484')
            price=F('3.9999')
            self.assertTrue(l+F('1e-8')<m<h-F('1e-8'))
            self.assertGreater((h-m)*(x+price)+(m-l)*(y+price),F('1e-7'))
            # Independent word counts for the positive branch.
            counts=[0]*9
            for word in range(256):
                if all(word&c for c in AA+(i,)):
                    counts[word.bit_count()]+=1
            self.assertIn((0,0,0,tuple(counts),()),opts)
            if held==TWO:
                self.assertIn((0,2,0,(1,),TWO),opts)
            else:
                self.assertIn((0,0,0,(1,),U),opts)


S=t.arm(0)
classes=(S,A,P2,U)

def mixed(parts,j,private,cost=0):
    n=0
    state=()
    i=0
    for s,mask in parts:
        state+=tuple(c<<n for c in s)
        i+=mask<<n
        n+=t.dim(s)
    opts=t.small(state,i,j,private)
    assert state not in t.data or state==TWO
    save=t.data.get(state)
    t.data[state]=tuple(map(sum,zip(*(t.data[s] for s,_ in parts))))
    try:
        return t.check(state,j,opts,F(cost,1000))
    finally:
        if save:
            t.data[state]=save
        else:
            del t.data[state]

def singles(s):
    return [i for i in range(1,1<<t.dim(s)) if not any(i&x==x for x in s)
            and not t.check(s,0,t.small(s,i,0,True))]


def mul(x,y):
    out=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            out[i+j]+=a*b
    return tuple(out)


def private_parts(parts):
    a=b=(1,)
    state=()
    for s,mask in parts:
        n=t.dim(s)
        a=mul(a,t.weights(s,n))
        b=mul(b,t.weights(tuple(c&~mask for c in s),n-mask.bit_count())+(0,)*mask.bit_count())
        shift=t.dim(state)
        state+=tuple(c<<shift for c in s)
    c=tuple(x-y for x,y in zip(a,b))
    assert state not in t.data
    t.data[state]=tuple(map(sum,zip(*(t.data[s] for s,_ in parts))))
    try:
        return t.check(state,0,[(0,0,0,c,())])
    finally:
        del t.data[state]

class Frontier(TestCase):
    def test_pairs(self):
        for s in (S,A):
            for i in t.bits(7):
                for j in t.bits((1<<t.dim(s))-1):
                    self.assertTrue(mixed(((S,i),(s,j)),0,True))
        # If a private singleton-component hit is possible, ignore extras.
        # Otherwise check every mask, including unions of several labels.
        costs={(0,3):(19,0),(1,2):(70,0),(1,3):(48,28),
               (2,2):(80,0),(2,3):(53,22),(3,3):(34,50)}
        for x,y in combinations_with_replacement(range(4),2):
            s,r=classes[x],classes[y]
            for i in singles(s):
                for j in singles(r):
                    parts=((s,i),(r,j))
                    for free in range(3):
                        if mixed(parts,free,True):
                            break
                        self.assertLess(free,2,parts)
                        allowance=costs.get((x,y),(0,0))[free]
                        if i.bit_count()+j.bit_count()>2 and (x,y,i,j,free)!=(2,3,5,4,0):
                            allowance=0
                        self.assertTrue(mixed(parts,free,False,allowance),(parts,free))

    def test_triples(self):
        labels=[(s,i) for s in classes for i in singles(s) if i.bit_count()==1]
        exceptions={(A,2):13,(A,4):13,(P2,1):6,(P2,4):6,(U,4):64}
        for parts in combinations_with_replacement(labels,3):
            if private_parts(parts):
                continue
            self.assertEqual(parts[1:],((U,4),(U,4)))
            self.assertIn(parts[0],exceptions)
            self.assertTrue(mixed(parts,0,False,exceptions[parts[0]]))
            self.assertTrue(mixed(parts,1,True))
            # Every proper local enlargement either admits a private
            # one-component hit or is in the following list.
            for k,(s,i) in enumerate(parts):
                for mask in singles(s):
                    if i&mask==i and mask!=i:
                        enlarged=list(parts)
                        enlarged[k]=s,mask
                        self.assertTrue(private_parts(enlarged),enlarged)
            self.assertTrue(private_parts(parts+((U,4),)))
