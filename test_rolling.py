"""Finite scalar tests for ROLLING and the reservoir shortage bound."""
from decimal import Decimal as D, localcontext
from unittest import TestCase


def lg(z):
    return z.ln()/D(2).ln()


def deficit(y):
    return 1+y*lg(y)+(1-y)*lg(1-y)


class Rolling(TestCase):
    def test_mark_groups(self):
        with localcontext() as ctx:
            ctx.prec = 50
            p = (3-D(5).sqrt())/4
            v = p/(2-p)
            for k in range(1, 8):
                y = min(D('.595')**k, 1/(1+D(2)**(k*v)))
                self.assertGreater(deficit(y)+k*v*y, k*D('.0518'))
                y = D('.266')*D('.595')**(k-1)
                self.assertGreater(deficit(y), k*D('.0518'))
            y = D('.595')**7
            self.assertGreater(deficit(y)-y, 7*D('.0518'))

    def test_mask_floors(self):
        with localcontext() as ctx:
            ctx.prec = 50
            p = (3-D(5).sqrt())/4
            q, v, x = 1-p, p/(2-p), (2-p)/(4-p)
            self.assertLess((1-v)**8, D('.46'))
            n, m = (q+q*q)/(1+q+q*q), q*q/(1+q+q*q)
            h, e, b = q*(1-n), 1-x/n, (1-x)/2
            w = D('.0518')
            for rho, target in [(v, '.054918'), (p, '.057358')]:
                j = rho*(n*e+h*(1-e)-b)/(h+(n-h)*rho)
                z = ((q-D('.5'))*b-(q*n-m)*(e-j))/(m+q*h*(1-rho)/rho)
                self.assertGreater(deficit(x)+v*x+min(w*e, w*j+v*n*z), D(target))

    def test_shortage(self):
        with localcontext() as ctx:
            ctx.prec = 50
            p = (3-D(5).sqrt())/4
            v = p/(2-p)

            def gain(r, f):
                s = (v*r+p*f)/(r+f)
                return r*lg(2/(2-p))-(r+f)*(s*lg(s/p)+(1-s)*lg((1-s)/(1-p)))
            q, x = 1-p, (2-p)/(4-p)
            n, m = q*(1-q*q)/(1-q**3), q*q*p/(1-q**3)
            h, b, e = p*q/(1-q**3), (1-x)/2, 1-x/n
            j = p*(n*e+h*(1-e)-b)/(h+(n-h)*p)
            z = ((q-D('.5'))*b-(q*n-m)*(e-j))/(m+q*q*h/p)
            w = D('.0518')
            for k, target in [(2, '.0709674'), (3, '.0724818')]:
                g = gain(1, k)
                score = deficit(x)+g*x+min(w*e, w*j+g*n*z)
                self.assertGreater(score, D(target))
                self.assertGreater(D(target), lg(4/(4-p)))
                if k == 2:
                    self.assertLess(score-lg(4/(4-p)), D('.00039'))
            gamma = gain(1, 3)
            self.assertGreater(D('.0716535')-(gamma-v)/30, D('.07063'))
            for r in range(1, 16):
                for f in range(3*r+1):
                    self.assertGreaterEqual(gain(r, f)+D('1e-45'),
                                            gamma*r-(gamma-v)*(3*r-f)/3)

    def test_three_payment_ceiling(self):
        with localcontext() as ctx:
            ctx.prec = 50
            p = (3-D(5).sqrt())/4
            q = 1-p
            n = (q+q*q)/(1+q+q*q)
            h = q*(1-n)
            x = (2-p)/(4-p)
            e = 1-x/n
            j = p*(n*e+h*(1-e)-(1-x)/2)/(h+(n-h)*p)
            delta = lg(2/(2-p))
            target = -lg(2*(1-q**3))
            for w, cap in [(D('.0518'), D('.085780')), (lg(4/(4-p)), D('.086907'))]:
                self.assertLess(w, delta*n)
                self.assertLess(deficit(x)+delta*(x+n*(e-j))+w*j, cap)
                self.assertLess(cap, target)
