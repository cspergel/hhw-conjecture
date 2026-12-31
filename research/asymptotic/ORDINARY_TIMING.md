# Ordinary timing at every wide miss

Unreviewed AI-assisted research draft with a finite certificate.
This removes the correction term in [Wide cost](WIDE_COST.md)
for widths at least ten. It does not bound all savings once
the strategy has accumulated many positive answers.

## 1. Result

Use the pruned tree, hypotheses and notation of
[Paid misses](PAID_MISSES.md) and [Wide timing](WIDE_TIMING.md).
For d defectives on 3d items, height at most 3d-S and sufficiently
large S, one path retains those conclusions and satisfies

    d + X - h <= (2^(1/w)-1) g                              (1)

at every negative test of reduced width w>=10. Here h counts
earlier hits and g counts goods still uncovered by earlier
misses. For example at width at least ten one needs more than
.856 d + X earlier hits, since g<=2d and 1.072^10>2.

There is also a cumulative charge. In the forward simulation
after the marked cut, count in A the exterior tests of width
at least ten taken while marks remain and the miss mass is
less than 200/401 of the total. Count in I the first such
wide exterior test with marks remaining and miss fraction
at least 200/401, if any. Then I is zero or one and

    2.78 M - S - .14 N >= .003 A + .06 I.                    (2)

At a crossing stop use A=I=0. These counts are bookkeeping
in the simulation. In particular A does not count arbitrary
positive tests on the original tree. The key is to change
counting rules before choosing the answer at I. That spends
the remaining marks once and prevents even a single miss
with a positive correction to (1).

## 2. Comparison at the proposed switch

At a state of the marked induction let b>=1 and K be the
active triple count and remaining defective count. For each
exterior word satisfying the positive exterior clauses put
r=K-b-|word|. Use U from Wide timing and let

    V(b,r) = 2^(.834 b) U(b,r),
    T(b,r) = [z^r](3+3z+z^2)^b.

T is the true completion count. Let Z be the total U mass,
Z0 its part missing the proposed exterior pool and F0 the
ordinary number of inputs missing it. Put C=401/200. We prove

    Z0 >= Z/C > 0  implies  F0 >= (21/20) 2^(1.834 b) Z0.    (3)

Condition on missing with probabilities proportional to U.
For each supported miss word, add any subset of ten fixed
pool items as defectives on the exterior. This preserves
all exterior clauses, and removing the intersection with
the pool recovers the source. As in Wide cost we get

    E[L(r)] <= Z/Z0 <= C,
    L(r) = sum_{j=0}^{10} binom(10,j) V(b,r-j)/V(b,r).       (4)

Unsupported indices have zero V. It suffices to prove
E[T(b,r)/(2^b V(b,r))] >= 21/20, since zero-mass words
only increase the ordinary count.

### All b>=100

By the adjacent inequality of Wide timing (3), L(r) is
at least

    f(r) = sum_{j=0}^6 binom(10,j) binom(r,j)/binom(4b,j).

Use linear interpolation between nonnegative integers.
This is increasing and convex by Pascal's identity applied
twice. At x=.292 b-.04 each interpolated binomial is at
least its falling product divided by j!, since that product
is convex on the containing interval (all factors there
are nonnegative and increasing). Bounding each denominator
factor by 4b gives

    f(x) >= sum_{j=0}^6 binom(10,j)
              product_{i=0}^{j-1} [(.292-(.04+i)/100)/4]
         > 401/200.

Thus E[r]<x by Jensen. Wide cost (3) gives
T/(2^b V)>=(3/2)^b 4^(-r). A second Jensen bound gives
the desired mean, since log2(3/2)>.584 and 2^.08>21/20.

### The finite certificate for 1<=b<=99

For each b it suffices to exhibit a single lambda>=0 such
that for every supported r,

    T(b,r)/2^b - (21/20) V(b,r)
      >= lambda [(C-1)V(b,r)
                  - sum_{j=1}^{10} binom(10,j) V(b,r-j)].    (5)

Divide by V and average. The right side becomes
lambda (C-E[L])>=0, as required.

[test_ordinary_timing.py](test_ordinary_timing.py) checks
(5) with rational intervals. In the V recurrence the first
three discounts become 2^.834, 2^.3892 and 2^(-1.132).
All other discounts become one. Integer bisection brackets
each irrational coefficient between consecutive multiples
of 10^(-6). Both the convolutions and their minimum are
monotone in the nonnegative entries. Run the recurrence
at both endpoints. Use upper V for the unshifted term
on each side of (5), lower V for shifted terms. Each row
now gives a rational half-line for lambda or a constant
check. Intersect these with [0,infinity). All 99 intervals
are nonempty. This finite computation is part of the proof.

## 3. Choosing the branch and carrying the credit

Follow Wide timing except at exterior tests of width at
least ten with b>0. If Z0<Z/C, take the hit as usual.
The retained fraction exceeds 201/401. Beyond the ordinary
half-mass step this earns log2(402/401)>.003. Repeat as
long as applicable.

Otherwise convert all b marks to ordinary positive exterior
clauses and take the child with the larger **actual count**.
Even if that child is positive, its count is at least F0.
Thus the test plus the logarithm of its child count exceeds
1.834 b + log2 Z by at least

    log2(2 (21/20)/C) > .06.

This is a single combined step. We do not claim that the
ordinary count at the parent alone pays the score potential.
Run the b=0 continuation of Paid misses, including the free
pair rule, from the chosen child. There are no new assignments
after conversion. Place a switching miss in R. Released
openings require no excess-hit credit.

The score induction now adds .003 A + .06 I to the lower
bound on L_path + 2.78 J. The local gains just proved add
along the selected branch. Other steps carry the accumulated
credits as in Paid misses. On lifting, inserted hits cost no
credit. A last-miss exchange cannot delete an A hit or change
a switching miss, since a supported miss word at the switch
has at least three actual triple completions. A switching hit
is retained as well. The marked cut comparison therefore gives
(2), using 1.778 X + 2.78 J <= 2.78 M.

For timing, converting b marks into b exterior clauses keeps
the ledger h>=d-K+e+b+X intact. Already at the switching
query any chosen miss retains at least half the ordinary
family. With all marks now counted as clauses, Wide timing
(4) at b=0 gives K-e<=beta g for beta=2^(1/w)-1, using
the updated e. This proves (1) there and at later wide misses.
Before conversion every exterior test this wide with marks
remaining hits. If marks ran out earlier, or the crossing
stop occurred, the ordinary rule already applies. No prefix
or marked-touch miss has width ten. The previous bounds at
smaller widths are unchanged. On lifting, inserted hits
only improve (1), and appended wide misses have h>=d+X
by the terminal argument in Wide timing.

## 4. What still escapes the charge

Consider a local state with d-1 singleton positives and
one defective among 2^k remaining positions, X=0. Balanced
binary search can take consecutive misses of widths
2^(k-1),...,1, each retaining exactly half the ordinary
count. Here g=2w-1 and beta g>=1 by
(1-1/(2w))^w>=1/2. Thus (1) allows the whole sequence.
The excess width sums to 2^k-1-k with no gain over
half-mass counting. This local example makes no claim
about the cost of reaching the state from the HHW root.
Controlling that cost is still necessary for this approach.

Run python -B -m unittest test_ordinary_timing. Besides the
finite certificate the tests check the large-b constants,
local gains and small binary-search examples. They do not
formally verify the general argument or its dependencies.
