# Arbitrarily long chains starting at a fresh triple

Unreviewed research draft with AI assistance. This extends
[Joint draws](JOINT_DRAW.md) at the exception in section 4.
There is no fixed limit on the number of successive pair tests.
The argument uses the same earlier exterior, contraction and
prefix lemmas. It does not control general overlapping tests.

## 1. Statement and selection

Let x,b,c be a fresh positive triple. Inspect the proposed tests
on a sequence of hits, always re-optimizing on the full restricted
family in the same deterministic manner. Suppose they start

    x+y1, y1+y2, y2+y3, ... , y_(m-1)+y_m

with distinct fresh free items y_i in the sense of Joint draws.
The displayed tests must be exact. The group can be selected
if either of the following happens.

* After m>=2 edges the next test is an exit covered in section 2.
  Every nonempty exit using only the displayed items and fresh
  free items is covered. The exact test y_m plus one fresh free
  item extends the chain instead.
* The chain reaches H=max(6,ceil(n^(1/4))) edges. Stop the
  inspection there without needing any condition on the next
  test. Here n is the original instance size.

Use the first applicable stopping rule. There is no need for
the inspected outcomes to have high probability. A missing
continuation before H or an uncovered exit does not license this
selection. Keep the previous selections if already covered by
Joint draws, then try this extension before falling back to
Split width. Use the previous bound without any new running
charge, including the same O(sqrt(n)) remainder. Count L only
as in Joint draws. All reserved group positions and their spares
are excluded from later K and packet accounting. This can
weaken later credits.

This removes the specific extension exception, subject to the
condition on eventual exit or reaching H. It does not cover,
for example, an exit consisting just of y_m and a previously
examined exterior item. It also leaves the distinct R_3 case
at m=1 open in this comparison.

## 2. The two classes

Use p=(3-sqrt(5))/4, q=1-p. Let j be the number of fresh
extra positions used at exit, zero at the cap. The group has
m+3+j slots and target mean M=1/2+(m+4+j)p. Reserve the entire
group even on a first miss. Class 0 misses x+y1 and contracts
b,c as before. Class 1 hits every path edge, then takes the
indicated exit answer, if any. Both classes require x+b+c
positive. Use tilt one in both.

These are the exit rules. Private hits require only containment
of the indicated subset. Re-optimize immediately after a private
observation, including on a miss in the deterministic tail.
Exact misses require equality. Write R_j for j extra fresh free
items and e=y_m. Either name b or c can be used for b.

| Subset or query | Preferred answer |
|---|---|
| x or a single y_i with 1<=i<m | private hit |
| any two distinct members of b,c,e | private hit |
| one of b,c,e together with R_2 | private hit |
| R_4 | private hit |
| a singleton b,c or e | exact miss |
| b together with R_1 | exact miss |
| R_1, R_2 or R_3 | exact miss |

Use the first matching row. If m=3 and the private hit is on
y1, contract y2,y3 as a positive pair. Indeed y1 alone implies
the first two path clauses and the remaining pair is isolated.
This special credit matters. No other class 1 contraction is
needed. When multiple internal positions are present choose
a deterministic singleton. Ignored padding need not be fresh.

For a local query without internal positions, two of b,c,e
suffice for a hit, and with just one of those positions two
extra free items suffice. With no such position four fresh
items suffice. The smaller queries are exactly the miss rows
or the extension e+R_1. This proves coverage without a bound
on query width.

As in Joint draws, the class mass Z is the product probability
summed with factor 2^(1+d+h), where d is earned observation
depth and h the contraction double credit. Draw proportionally
to those weights inside the class. Class 0 has Z_0=1 and
M_0=M-(mu-1), mu=7/2-sqrt(5). We prove Z_1>=1 for every exit
and M_1>M. Thus the mixture weight

    lambda = (mu-1)/(M_1-M_0)

is in (0,1) and the entropy comparison earns lambda log2 Z_1
above the unit-price target. The cap without exit is treated
separately in section 5.

## 3. Mass for all lengths

Let A_m be 2^(m+1) times the joint probability of the original
triple and all m edge hits. Let B_m be 2^m times the probability
of m consecutive edge hits on a free path of m+1 items. Both
sequences satisfy the convex recurrence

    U_m = 2p U_(m-1) + 4pq U_(m-2),    2p+4pq=1.

One can condition on the last site, which either hits the
last edge itself or requires the preceding site defective.
Equivalently the transition, with entries for a defective and
a good path end in that order, is

    [ 2p  2p ]
    [ 2q   0 ].

Its square equals 2p times itself plus 4pq times the identity.
This matrix argument works even with an exit coupling the
first and last sites. Fix the initial triple and extra bits
and apply a terminal indicator to the end bit, then sum.
Thus for any one fixed endpoint rule in the table, with the
same j and choice of answer, Z_1 at length m is a convex
combination of its values at lengths 2 and 3 for all m>=2.
This includes the dependence on b,c and e simultaneously.
The exact anchor checks give Z_1>=1. In particular the miss
of b+R_1 at m=2 has equality.

For the internal hits use

    A_0=2(1-q^3),   A_1=4[p+pq(1-q^2)],
    B_0=1,          B_1=2(1-q^2),   B_2=4(p+qp^2).

The recurrence yields A_m>.94 for all m and A_m>.954 for
m>=1 by A_1,A_2. Also B_m>.69 for all m and B_m>.76 for
m>=2 by B_2,B_3.

* A hit of x gives Z_1=8p B_(m-1)>1.
* A hit of y_i gives 8p A_(i-1) B_(m-i-1) before any
  contraction credit. This is the product on the two sides
  after fixing y_i defective. For i>=2 it exceeds
  8p(.954)(.69)>1. For i=1 and m>=4 use 8p(.94)(.76)>1.
  For m=2 use B_0=1. For m=3 the uncorrected value is below
  one, but the pair contraction changes B_1 to
  2(2pq+2p^2)=4p. The corrected value exceeds one.

## 4. Mean

For m=2,3,4 enumerate the assignments for each row with the
same double credit. The weighted first moment exceeds M Z_1
in every case. The exact test reduces polynomials modulo
4p^2=6p-1, bounding the resulting affine expressions by rational
endpoints around p.

For m>=5, the original triple and the disjoint pairs
y1+y2, y3+y4, ... require at least 1+floor(m/2) defectives.
This exceeds even 1/2+(m+8)p because it does so for m=5,6
and the left side increases by one every two steps versus 2p.
This bound on every assignment also applies with no exit.

## 5. Long groups and the exact count

At m=H without exit, Z_1=A_H>.94. The minimum-weight estimate
gives M_1-M_0 bounded below by a positive constant times m
as m grows, so lambda=O(1/m). The possible loss per capped
selection is O(1/H). The selections use disjoint reserves of
at least H slots each. Their combined loss is O(n/H^2), hence
O(sqrt(n)). This is why no exit condition is needed there.

The bounded-size transfer of Joint draws needs modification.
Use the same online order of draws and stop random drawing
when the residual target first comes within H+10 of a feasible
endpoint. Each group uses at most H+7 slots. As before each
draw made before the cutoff admits completion. The upper and
lower endpoints here are the remaining slot count and the
remaining number of unassigned positive triples, respectively.

For a group of length m the conditional variance of its weight
is O(m+1), uniformly over the past. In class 0 the extra bits
and the path beyond y1 are independent ordinary bits and
the contracted pair contributes bounded variance. The class 0
mean differs from target by a constant. In class 1 the squared
deviation is at most (m+7)^2, but its probability is O(1/m)
by the same minimum-weight argument, also at exits. Bounded
m uses a constant. This estimate is conditional on all data
drawn before the group and before the random cutoff is reached.
The public choice of a group uses no undisclosed future bits.

Summing the conditional variances over disjoint groups and
ordinary draws gives O(n), even for this stopped martingale.
The expected absolute deviation at cutoff is O(sqrt(n)).
Consequently the expected number R of unassigned slots there
is O(H+sqrt(n))=O(sqrt(n)), by the same linear distance of
the target from the endpoints as in Joint draws section 5.
Fill deterministically as in that proof.

The before-cutoff comparison still has only two answer strings
per selected group. Use the same cutoff-index entropy argument.
After cutoff the **sum** of lengths of special blocks started
in the tail is O(R), since each is at most its reserved size.
No uniform constant per late block is required. In the reference
mixture of Joint draws section 6 the uniform fallback probability
for a late group of s slots costs at most s bits. Before the
cutoff the probabilities still cancel. Thus the relative entropy
bound remains O(sqrt(n)). For a fixed reference index all the
additional factors are internal to excluded groups. The ordinary
record estimates and transfer remain unchanged.

Run python -B -m unittest test_long_chain test_joint_draw.
The exact checks cover the anchors, short means and recurrence
bounds. Finite mask checks supplement the exit classification.
They do not establish the full adaptive proof.
