"""Fifth-query matching certificates."""
from itertools import combinations
from collections import Counter
from unittest import TestCase


def inspect(s,width):
    old=dict(X='xab',Y='ycd',Z='zeu',L='xy',U='azw',S=s+'123')
    labels=''.join(old.values())
    groups=[set(v for v in labels if labels.count(v)==1)]
    if s=='4':
        groups=[groups[0]-set(old['S']),set(old['S'])]
    contacts=[()]
    for group in groups:
        contacts += [c+(p,) for c in contacts for p in sorted(group)]
    stats=Counter()
    for C in contacts:
        if width<4 and not set(C)&set(old['S']):continue
        rows=dict(old,V=''.join(C)+'56789'[:width-len(C)])
        labels=sorted(set(''.join(rows.values())))
        inc={a:{v for v in rows if a in rows[v]} for a in labels}
        adj={v:{w for w in rows if v!=w and set(rows[v])&set(rows[w])} for v in rows}
        def path(v,w,seen=''):
            if v==w:return v
            for u in sorted(adj[v]-set(seen)):
                p=path(u,w,seen+v)
                if p:return v+p
        def exclude(A,l):
            E=sum(len(rows[v])-2 for v in A)
            if l>=4 or (l==3 and E>=3) or (l==2 and E>=4):return True
            if s=='w' and width==3 and l==3 and all(not (adj[v]&A) for v in A) and sorted(len(rows[v]) for v in A)==[3,3]:
                return True
            return any(exclude(A-{a,b},l+1) for a,b in combinations(A,2) if a in adj[b])
        stats['states']+=1
        private=[]
        for a,T in inc.items():
            if len(T)==1:private.append(a)
            elif exclude(set(rows)-T,2):stats['shared']+=1
            else:stats['bad shared']+=1
        for a,b in combinations(private,2):
            p=path(next(iter(inc[a])),next(iter(inc[b])))
            if not p:continue
            c=len(p)+1
            if exclude(set(rows)-set(p),c//2):stats['excluded']+=1
            else:stats[c]+=1
    return stats

class Fifth(TestCase):
    def test_cover(self):
        for s in 'bcew4':
            for width in range(3 if s in 'w4' else 4,6):
                stats=inspect(s,width)
                print(s,width,stats)
                self.assertGreater(stats['states'],0)
                self.assertEqual(stats['bad shared'],0)
                self.assertEqual(sum(stats[n] for n in (2,4,6,8)),0)

    def test_limit(self):
        for s in 'w4':
            self.assertGreater(inspect(s,2)[2],0)
