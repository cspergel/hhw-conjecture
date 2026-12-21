"""Checks for GATE.md. All masses are under the pre-count reference."""
from itertools import product
from math import comb, fsum
from unittest import TestCase
from test_moment import p, q, nu, g, h, e

x = (2-p)/(4-p)
E = 1-x/nu
A = 1-(1-x)/(2*(E*nu+(1-E)*q*g))
H = (1-x)/2
D = p*p+2*p*q*g+q*q*h
alpha, beta = E*q/(p*(1-E)), A*q/(p*(1-A))
b = (1-E)*(1-A)*D/(q*q*H)


def bound(k, multiplier=beta):
    return min(b**k/.45, b**k*multiplier**(k-1)*(multiplier-1)*e**k/.55)


def gate(d, cutoff):
    masses = [comb(d,j)/2**d for j in range(d+1)]
    weights = [(p/q)**max(0,j-cutoff) for j in range(d+1)]
    return fsum(masses[:cutoff+1]), fsum(w*z for w,z in zip(weights,masses))


def densities(i, j, k=7):
    return b**k*beta**i*alpha**j, .45+(.55/e**k if i==k else 0)


class GateTests(TestCase):
    def test_openings(self):
        self.assertAlmostEqual((1-E)*nu,x)
        self.assertAlmostEqual((1-A)*(E*nu+(1-E)*q*g),H)
        self.assertAlmostEqual(E*A+(E*(1-A)+A*(1-E))*g+(1-A)*(1-E)*h,H)
        self.assertAlmostEqual(e,(p*p+p*q*g)/D)
        self.assertGreater(min(alpha,beta),1)

    def test_normalization_and_edges(self):
        expectations = [0.,0.]
        for states in product(range(4), repeat=7):
            prob = 1.
            for s in states:
                prob *= (q*q*h,q*p*g,p*q*g,p*p)[s]/D
            for idx, value in enumerate(densities(sum(s>>1 for s in states),
                                                    sum(s&1 for s in states))):
                expectations[idx] += prob*value
        for z in expectations:
            self.assertAlmostEqual(z,1)
        limit = bound(7)
        self.assertAlmostEqual(limit,.02749833888,places=9)
        def remainder(i,j,mass):
            u,v = densities(i,j)
            return u-mass*v
        for i,j in product(range(8),repeat=2):
            w = remainder(i,j,limit)
            self.assertGreaterEqual(w,0)
            for di,dj in [(1,0),(0,1)]:
                if max(i+di,j+dj)<=7:
                    self.assertGreaterEqual(remainder(i+di,j+dj,limit)+1e-12,w)
        self.assertLess(remainder(7,0,limit+1e-6),remainder(6,0,limit+1e-6))

    def test_fair_auxiliaries(self):
        for d,cutoff in [(8,0),(50,17),(500,227)]:
            reach,avg = gate(d,cutoff)
            self.assertLess(avg,bound(7))
            self.assertLessEqual(avg-reach, max(comb(d,i)/2**d for i in range(d+1))*p/(q-p))
            for i,j in product(range(8),repeat=2):
                u,v = densities(i,j)
                other = (u-avg*v)/(1-avg)
                def likelihood(k):
                    w = (p/q)**max(0,k-cutoff)
                    return w*v+(1-w)*other
                self.assertTrue(all((q/p)*likelihood(k+1)>=likelihood(k)*(1-1e-12)
                                    for k in range(d)))
        self.assertAlmostEqual(gate(50,17)[0],.01641956878,places=9)
        self.assertLess(H**7*bound(7),.0000024)
