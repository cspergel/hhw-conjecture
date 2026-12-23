"""Direct replay of EDGE_TREE.md. No search code or lower-bound checker."""
from itertools import combinations
from pathlib import Path
from unittest import TestCase

def assignments(n,k,pools):
    for positions in combinations(range(n), k):
        x = sum(1 << j for j in positions)
        if all(x & q for q in pools):
            yield x


class Certificate(TestCase):
    def test_full_tree(self):
        stream = iter(map(int, Path(__file__).with_name("edge_6903.txt").read_text().split()))

        def parse(h):
            q = next(stream)
            self.assertTrue(0 <= q < 1 << 23)
            if not q:
                return None
            self.assertGreater(h,0)
            return (q,parse(h-1),parse(h-1))

        root = parse(13)
        self.assertIsNone(next(stream,None))
        self.assertEqual(root[0],196736)
        self.assertEqual(root[2][0],49408)

        def route(x):
            node = root
            path = ""
            while node:
                hit = bool(node[0] & x)
                path += "H" if hit else "M"
                node = node[1+hit]
            return path

        pools = [96,7,28,896,7168,8201,49184]
        paths = {}
        for x in assignments(23,7,pools):
            path = route(x)
            self.assertNotIn(path,paths)
            paths[path] = x
        self.assertEqual((len(paths),max(map(len,paths))), (6903,13))
        self.assertEqual(sum(p.startswith("H") for p in paths),3666)
        self.assertEqual(max(len(p)-1 for p in paths if p.startswith("H")),12)

        # Physical (8,26) labels. Mask 320 misses items 6 and 8
        # (zero based), leaving 9 and 10 as a positive pair.
        before = [7,28,224,1792,14336,114688,131081,786464]
        visits = set()
        alternate = set()
        ninth_hits = 0
        for x in assignments(26,8,before):
            if x & 320:
                ninth_hits += 1
                # The tenth miss on 1048640 clears 6 and 20, forcing
                # position 8. Positions 9 and 10 are now free.
                if not x & 1048640:
                    self.assertTrue(x & 256)
                    order = [*range(6),7,*range(11,20),9,10,*range(21,26)]
                    y = sum(1<<i for i,j in enumerate(order) if x & (1<<j))
                    self.assertEqual(paths[route(y)],y)
                    self.assertNotIn(y,alternate)
                    alternate.add(y)
                continue
            hit = bool(x & 512)
            removed,spare = (9,10) if hit else (10,9)
            self.assertTrue(x & (1 << removed))
            order = [j for j in range(26) if j not in (6,8,removed,spare)]
            order.insert(16,spare)
            y = sum(1<<i for i,j in enumerate(order) if x & (1<<j))
            path = route(y)
            self.assertEqual(paths[path],y)
            code = ("H" if hit else "M") + path
            self.assertNotIn(code,visits)
            visits.add(code)
        self.assertEqual((len(visits),max(map(len,visits))), (12951,14))
        self.assertEqual(ninth_hits,14535)
        self.assertEqual(alternate,set(paths.values()))
