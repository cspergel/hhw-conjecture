"""Rational checks for the independent-padding extension of MASKS."""
from itertools import product, combinations, combinations_with_replacement
from unittest import TestCase
from math import prod
from fractions import Fraction as F
from test_tree_packets import deficit, bonus
from test_masks import cap, miss, z
g=F(403,100000)

rules = {'G':['xab','xy','yw'], 'H':['xb','xy','yw'],
         'J':['xab','xy','auv'], 'K':['xab','xy','av'], 'T':['xab']}
shapes = {
    'O':(585,177,85788), 'D':(241,0,85788),
    'M':(731,0,4030), 'X':(220,0,50000), 'R':(448,0,4030),
    'T':(610,88,43300), 'H':(336,0,43300),
    'G':(657,43.3,17400), 'K':(776,43.3,17400), 'L':(360,0,17400),
    'J':(758,17.4,5330), 'N':(350,0,5330)}
rates={k:(F(a,1000),F(str(b))/1000,F(c,10**6)) for k,(a,b,c) in shapes.items()}
def subs(items):
    for n in range(len(items)+1):
        for tup in combinations(items,n):
            yield frozenset(tup)

def distribution(clauses,odds):
    tot=0
    legal={}
    for s in subs(list(odds)):
        if all(s.intersection(c) for c in clauses):
            legal[s]=prod(odds[b] for b in s)
            tot+=legal[s]
    return {s:t/tot for s,t in legal.items()}

def check_group(case,name,cs,odds):
    law=distribution(cs,odds)
    for pool in subs(list(odds)):
        if not pool:
            continue
        p=sum(t for s,t in law.items() if s.isdisjoint(pool))
        if not p:
            continue
        left=[set(c)-pool for c in cs]
        fixed=set.union(set(),*(c for c in left if len(c)==1))
        left=[c for c in left if c.isdisjoint(fixed)]
        # A small miss probability needs no successor.
        if name in 'HT':
            low,high='H','T'
        elif name=='J':
            low,high='N','J'
            if p>F(64,100):
                case.assertEqual(pool,{'b'})
                case.assertGreater(p,F(756,1000))
        else:
            low,high='L',name
        if p<=rates[low][0]:
            continue
        case.assertLessEqual(p,rates[high][0],(name,pool,odds,float(p)))
        if name=='J' and pool in [{'b'},{'u'},{'v'}]:
            case.assertEqual(sorted(map(len,left)),[2,2,3])
            continue
        if (name in 'GK' and pool in [{'a'},{'b'}] and len(left)==3) or (name=='J' and pool in [{'b','u'},{'b','v'}]):
            case.assertEqual(sorted(map(len,left)),[2,2,2])
            continue
        if len(left)==1 and len(left[0])==3:
            case.assertIn(name,'GJ')
            continue
        pairs=[c for c in left if len(c)==2 and all(c.isdisjoint(d) for d in left if d!=c)]
        case.assertTrue(pairs,(name,pool,left,p))

def lower(u,v):
    # f(p) >= sum_{i=1}^4 (1-2p)^(2i)/(2i(2i-1)ln2).
    # Minimize the quadratic exactly, use the full sum when u is below
    # its minimizer, and the quadratic alone otherwise.
    ln=F(694,1000)
    opt=F(1,2)-v*ln/4
    if u>=opt:
        return v/2-v*v*ln/8
    t=1-2*u
    return v*u+sum(t**(2*i)/(2*i*(2*i-1)) for i in range(1,5))/ln

class Continuations(TestCase):
    def test_children(self):
        for name,cs in rules.items():
            bits=sorted(set(''.join(cs)))
            variable=[x for x in bits if x in {'T':'xab','G':'abw','H':'bw','J':'uv','K':'v'}[name]]
            for choices in product((z,F(1,4)),repeat=len(variable)):
                odds=dict.fromkeys(bits,z)
                odds.update(zip(variable,choices))
                check_group(self,name,cs,odds)
        self.assertGreater(z/(2+z),F(105,1000))
        self.assertGreater(bonus(F(17,1000)),2*g)

    def test_entry(self):
        self.assertGreater(g,F(362,100000)+F(3,10000)*F(1308,1000))
        for a,b in product([z,F(1,4)],repeat=2):
            u=miss(2)/((1+a)*(1+b))
            self.assertGreater(deficit(u)+(1-u)*F(533,100000),g)
            u=miss(8)/(1+a)
            self.assertGreater(deficit(u)+(1-u)*F(174,10000),g)
            self.assertGreater(deficit(miss(2)/(1+a)),g)

    def test_exception(self):
        v=F(174,10000)
        for y in [F(758,1000)*miss(8),F(64,100)*miss(2),F(758,1000)*miss(2)*cap,
                  F(756,1000)*miss(2)]:
            self.assertGreater(deficit(y)+v*y,F(936,100000))
        self.assertGreater(bonus(v+F(17,1000)),F(1,100))

    def test_mixed(self):
        for count in range(1,8):
            for keys in combinations_with_replacement(shapes,count):
                if not set(keys).intersection('THGKLJN') or keys==('M','J'):
                    continue
                u=prod(rates[c][0] for c in keys)
                v=sum(rates[c][1] for c in keys)
                if count==7:
                    v=-1
                need=sum(rates[c][2] for c in keys)
                self.assertGreater(lower(u,v),need,(keys,float(lower(u,v)-need)))
