import test_third_arm as t
import test_smooth_paths as b
from itertools import product
X=('X',)
def C(w):
 if len(w)==1:return b.path(w[0])
 if len(w)==2 and min(w)==0:return b.arm(sum(w))
 return (w,)
def price(k,B):
 if isinstance(k,complex):return 1000*int(k.real)+1324*int(k.imag),400*int(k.real)+500*int(k.imag)
 if isinstance(k,tuple):return 1000*sum(k)+1324*(len(k)-1),400*sum(k)+(200 if len(k)==2 else 500)*(len(k)-1)
 return t.revised(k,B)


def check(name,w,*opts):
 before=C(w)
 if not b.covers(before,opts):
  raise AssertionError((name,w,opts))
def run(w):
 i=w[0]
 if i:
  check('leaf',w,(0,X+C((i-1,)+w[1:])),(1,X+C((i-2,)+w[1:] if i>=2 else w[1:])))
  check('extend',w,(0,C((i+1,)+w[1:])))
 for a,m in enumerate(w):
  if m and a<len(w)-1:check('junction',w,(0,X+C(w[:a]+(m-1,))+C(w[a+1:])))
  for x in range(m-1):check('cut',w,(0,X+C(w[:a]+(x,))+C((m-2-x,)+w[a+1:])))
  if a<len(w)-1:
   check('private',w,(0,X+C(w[:a+1])+C(w[a+1:])),(1,C(w[:a]+(m+w[a+1]+1,)+w[a+2:])))

from unittest import TestCase
from unittest.mock import patch

def ring(m,h):
 # Encode total edges and triples separately.
 return (complex(m,h),) if h else ('C'+str(m),)

class Linked(TestCase):
 @patch.object(b,'price',price)
 def test_words(self):
  words=[]
  for h in range(1,6):
   for w in product(range(5),repeat=h+1):
    if all(w[1:-1]) and (h>1 or min(w)):
     run(w)
     if min(w[0],w[-1]):
      words.append(w)
      self.assertTrue(b.covers(C(w),[(0,ring(sum(w)+1,h))]))
  for i,j in product(range(1,9),repeat=2):
   run((i,j))
  for w in [(1,1),(2,8),(1,1,0),(8,6,7,0),(9,)*21]:
   run(w)
   for v in words[::101]:
    joined=(w[0]+v[0]+1,)
    out=w[:0:-1]+joined+v[1:]
    self.assertTrue(b.covers(C(w)+C(v),[(0,C(out))]))
   for m in range(2,11):
    self.assertTrue(b.covers(C(w)+b.path(m),[(0,C((w[0]+m+1,)+w[1:]))]))

 @patch.object(b,'price',price)
 def test_rings(self):
  for h in range(1,6):
   for w in product(range(1,6),repeat=h):
    m=sum(w)
    if h==1 and m<3:continue
    a=ring(m,h)
    self.assertTrue(b.covers(a,[(0,X+C(w)),(1,ring(m+1,h-1))]))
    self.assertTrue(b.covers(a,[(0,X+C((w[0]-1,)+w[1:]))]))
    for i in range(w[0]-1):
     self.assertTrue(b.covers(a,[(0,X+C((i,)+w[1:]+(w[0]-2-i,)))]))

 def test_mass(self):
  from test_double_arms import mass,P0
  for i,j in product(range(3),repeat=2):
   self.assertGreater(mass(P0,i,j)**1000*2**(1324+1000*(i+j)),1)

 def test_labelled_rings(self):
  from test_double_arms import P0
  for lengths in [(3,), (4,), (1,1), (1,2), (2,2), (1,1,1), (1,2,2)]:
   h=len(lengths)
   n=3*h
   clauses=[7<<(3*i) for i in range(h)]
   for i,m in enumerate(lengths):
    vertices=[3*i+1]+list(range(n,n+m-1))+[3*((i+1)%h)]
    n+=m-1
    clauses.extend((1<<a)|(1<<b) for a,b in zip(vertices,vertices[1:]))
   weights=[P0**k*(1-P0)**(n-k) for k in range(n+1)]
   prob=sum(weights[x.bit_count()] for x in range(1<<n)
            if all(x&e for e in clauses))
   self.assertGreater(prob**1000*2**(1000*sum(lengths)+1324*h),1)
