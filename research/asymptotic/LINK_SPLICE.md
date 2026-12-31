# Removing the extra test at excess three

Unreviewed AI-assisted research draft. This resolves the surviving
link in [Descent](DESCENT.md). The asymptotic cutoff remains open.

**Theorem.** A failure of the fixed-ratio cutoff implies that at
arbitrarily large base weights there exists a tight list of excess
three. In particular, for one of (5), (4,3), (3,3,3), the required
height is exactly F(K,G)+q on K+q defectives and G goods with q
disjoint positive pools of the listed sizes. Here F(K,G)=M(K,K+G).
The base can lie above the diagonal. We neither exclude such
lists nor assert that all three shapes occur.

## 1. The link that survives

Use the affine minimizers, first three units of excess and five-row
descent in [Affine](AFFINE.md) and [Descent, sections 1 and
2](DESCENT.md). If an exact list is found we are done. Otherwise
Descent (1) is available on all the bounded offsets used here:

    F(d-x,g-y) >= t-3x+floor((2x-y)/3)+1
    for x>=1, 0<=y<=2x,  t=F(d,g).

If the projected terminal list is tight we are again done.
In the remaining case Descent shows that the terminal counters
obey J=1, T=b+3, y=2b. Since E=T-b=3, every miss shortened
a core. The surviving link joined two triples, at excess two.
After this link was added a shortening miss would have deleted
the link in the cleanup of Affine. The two linked triples are
one component and cannot take another link. Thus the very next
step was the final triple hit.

Put K=d-T and G=g-2b. Just before the linking pair was tested
we had disjoint triples P and S at (K+1,G) with budget H+2,
where

    H=t-2(T-1)-b=F(K+1,G).

Equality holds by the representative argument in Affine. The
link tests one label x of P and one label y of S. Here x,y
now denote labels, not offsets. After a hit the next query
contains a selected triple Q. By the root rule it avoids x,y
and meets P union S in at most one label.

## 2. What the link miss implies

The link miss leaves two disjoint positive pairs with budget
H+1. Contracting both gives F(K+1,G-2)<=H-1. At offsets
(T-1,2b+4) the lower bound above is H-1. Hence

    F(K+1,G-4)=F(K+1,G-2)=H-1.

An ordinary optimal opening at (K+1,G-2) must therefore have
at least three labels. Require three of them to hit. This
constructs a positive-triple strategy at (K,G-2) of height
at most H-2. Also

    F(K,G)=H-2

by the lower bound at (T,2b) and downward transfer from the
saving instance (K+1,G).

## 3. Use the pair as an opening again

We now construct a new strategy. It starts with the link test
on x,y, this time with the final positive pool constraints
already imposed. The two branches need not come from one
projection of an earlier tree.

**Q disjoint from both triples.** Use the list P,S,Q at
(K,G), with budget H+1. On a hit use the strategy after the
two old hits, which costs at most H. Indeed positivity of Q
guarantees the second hit even if its original query had
other labels. On a miss P and S become positive pairs while
Q remains a triple. Section 2 solves the triple at (K,G-2)
in H-2 tests. Introducing the two pairs costs at most two
more tests by [List transfer, section 1](LIST_TRANSFER.md).
Both branches fit.

**Q meets P at one label w.** Exchange P and S if necessary.
Replace P,Q by the four-pool U=(P union Q) minus w. Now
use U,S at (K,G), with budget H. On a hit the old two-hit
family with P,S,Q and the link has height at most H.
[Star lift](STAR_LIFT.md) at w gives a strategy for U,S
with the link in at most H-1 tests. The link is unaffected
since w differs from both endpoints. This is a height
comparison confined to the hit branch. On a miss U shrinks
to a triple and S to a pair. Use the H-2 triple strategy
and one pair insertion, again at most H-1 tests.

Thus both cases achieve F(K,G)+q. The reverse bound follows
by requiring a pair in each pool and contracting. The new
strategy has base K, **one higher** than the earlier projection
that merged the link. It does not establish tightness for the
same list at that earlier base.

Run python -B -m unittest test_restart test_descent. The checks
include both branch shapes, budget identities and the integer
offsets. The proof uses the general Star lift and pair results,
not a finite exhaustive search.
