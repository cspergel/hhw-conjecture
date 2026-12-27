"""Reproduce FREE_FORKS.md with Python and rustc. No Cargo dependencies."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
from subprocess import run
from tempfile import TemporaryDirectory
from unittest import TestCase, main, skipUnless
import os
import shutil

from test_overlap_family import evaluator, search

prices = [2,13,24,35,46,57,68,79,90,101,111,122,133,144,154]
grid = [(1690+10*i,1700+10*i,m*36_000_000) for i,m in enumerate(prices)]
grid.append((1840,1842,14_200_000_000))

class Prices(TestCase):
    def test_prices(self):
        s = Q('.49046')
        R = (1-s)/s
        p = Q('.169')
        self.assertLess(1+p-p**3,R**4)
        self.assertEqual([i for i,j,c in grid],list(range(1690,1850,10)))
        for (i,j,c),m in zip(grid,prices+[250]):
            p = Q(j,10000)
            rate = Q(100,103)-Q('.003')
            if j<=1840:
                self.assertLess(((1+p-p**3)/R**4)**10000*s**m,1)
            else:
                rate -= 295*Q('.0012')
            self.assertGreater(rate*Q('2.88')*Q(c,10**12),Q(m,10000))

@skipUnless(shutil.which("rustc"),"rustc needed for the unrestricted fork search")
class ForkCertificate(TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.exe = Path(tmp.name)/("fork_check.exe" if os.name=="nt" else "fork_check")
        source = Path(__file__).with_name("fork_search.rs")
        run(["rustc","--edition=2021","-O","-C","overflow-checks=yes",
             str(source),"-o",str(cls.exe)],check=True)

    def test_masses(self):
        rng = Random(0)
        rows = []
        for n in range(13):
            for _ in range(24):
                d = rng.randrange(64)
                s = rng.randrange(64)&~d
                labels = [1<<i for i in range(16) if not d>>i&1]
                h = tuple(sum(rng.sample(labels,rng.randint(1,3))) for _ in range(n))
                rows.append((d,s,h))
        data = ''.join(' '.join(map(str,(d,s,*h)))+'\n' for d,s,h in rows)
        for lo,hi in [(1640,1690),(1730,1740),(1840,1842)]:
            exact = evaluator(lo,hi)
            result = run([str(self.exe),str(lo),str(hi),'mass'],input=data,
                         text=True,capture_output=True,check=True)
            lines = result.stdout.splitlines()
            self.assertEqual(len(rows),len(lines))
            for row,line in zip(rows,lines):
                l,u = map(int,line.split())
                a,b = exact(row)
                n = len(row[2])
                scale = 10000**(11+4*n)
                err = (800<<n)*scale
                self.assertTrue(0<=a*10**24-l*scale<=err)
                self.assertTrue(0<=u*scale-b*10**24<=err)
        print('exact mass comparisons',len(rows)*3)

    def test_bounded(self):
        for lo,hi,cut in [(1690,1700,1800000000),grid[-1]]:
            ok,(n,m) = search(lo,hi,cut,bound=2,fast=True,retirement=True,forks=True)
            self.assertTrue(ok)
            out = run([str(self.exe),str(lo),str(hi),str(cut),'2','100000'],
                      check=True,capture_output=True,text=True)
            self.assertEqual(out.stdout.strip(),f'BOUNDED {lo} {hi} states {n} peak {m}')

    def test_certificate(self):
        total = peak = 0
        for lo,hi,cut in grid:
            out = run([str(self.exe),str(lo),str(hi),str(cut),'full','3400000'],
                      capture_output=True,text=True)
            self.assertEqual(out.returncode,0,out.stdout+out.stderr)
            last = out.stdout.splitlines()[-1]
            print(last,flush=True)
            parts = last.split()
            self.assertEqual(parts[:4],['PASS',str(lo),str(hi),'states'])
            total += int(parts[4])
            peak = max(peak,int(parts[6]))
        print('total',total,'peak',peak)

if __name__ == '__main__':
    if not shutil.which('rustc'):
        raise SystemExit('rustc is required for the full certificate')
    main()

