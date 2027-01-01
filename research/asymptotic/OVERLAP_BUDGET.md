# Counting overlapping positive tests after interleaved misses

Unreviewed AI-assisted research draft. Extends [Miss budget](MISS_BUDGET.md).
The asymptotic HHW question remains open. We bound the size of a
single branch and make no assumption about how the tree continues.

## Setup and results

Consider a prefix of a correct adaptive OR tree with 3m hits and t
misses, in any order. Remove the union of the missed pools (u items)
from every hit. Group the hits in threes. For each group, one can
select subpools of sizes 4,3,3 respectively whose union has size at
most six. Assume such selections exist. **Different groups can share
arbitrarily many items.** There is no condition on extra padding.
The groups and selections may be chosen after seeing the prefix.

At n=6m+3l, d=2m+l, with 0<=u<=3l, the worst depth is at least

    3m+t+ceil(log2 [x^l] A(x)^m (1+x)^(3l-u)),
    A(x) = 8+18x+15x^2+6x^3+x^4.

A zero coefficient gives no bound. Here the logarithm takes the
coefficient as its argument. For sufficiently large l the following
ratios m/l or larger already force depth at least n.

| Sharing requirement | No misses | u<=3l and u<=2t |
|---|---:|---:|
| None | .190 | .590 |
| Paired, j>=0 | .188 | .590 |
| Paired, j>=1 | .186 | .590 |
| Paired, j=2 | .181 | .589 |

In a paired row, the m groups must admit a perfect matching. For
each matched pair choose a label used by both groups in their
selected subpools. Count how many sides use it in at least one
selected three-item pool. That number must be at least the indicated
j. Distinct matched pairs may designate the very same label.
These are sufficient bounds, rounded up. The first row improves
the previous .25 no-miss sufficient ratio even without sharing.
All entries tolerate up to floor(l/25000) additional arbitrary
positive tests in the prefix, as shown below.

A separate result below allows fewer than 6m available labels and
uses the product projection rather than the full branch count.

## Splitting at fixed weight

Put N=n-u. Count assignments of weight d on these N labels meeting
all selected subpools. Every such assignment follows the actual
prefix by induction, since choices at each step depend only on
earlier answers. Binary counting on the continuation then gives
the asserted depth bound once we have the coefficient estimate.

Use the splitting argument of [Linear triples](LINEAR_TRIPLES.md).
For two families of clauses sharing a label, move the occurrences
in one family to an unused label. With other bits fixed, the number
of successes cannot increase at any weight. Clauses avoiding both
labels must already be met. At weight one on the two labels, let
a,b indicate whether each family already succeeds without them.
The original count is 1+ab and the new one a+b. Weights zero and
two are unchanged. The exact difference in the success polynomial
is x times the polynomial counting assignments where both sides
need the shared label.

With N>=6m, split until the groups are disjoint and pad to six
labels apiece. On six labels at least 8 pairs meet all the clauses
since at most 1+3+3 pairs fail. At least 18 triples work since at
most two fail. Every larger subset succeeds. This gives the local
lower polynomial x^2 A and proves the first bound on multiplying
and including the remaining unconstrained labels.

More generally if N<M and splitting would need M labels, append
M-N dummy labels first. For d<=N the unsplit success probability
under uniform weight d on M labels is at most that on N. Indeed
condition on the old weight and couple uniform subsets by initial
segments of one permutation. Hence a split count B at weight d
on M gives at least

    B binom(N,d) / binom(M,d)

actual words, even when no spare labels were available.

## Gain from keeping a shared label

Split between matched pairs, and within each pair split all
intersections except the designated one. This requires at most
12 slots per pair, including a spare dummy. Within a group no
identification is changed. In particular if several pairs designate
the same label we first give each pair its own copy.

The exact coefficientwise minimum on twelve slots for two groups
sharing one tested label as specified above is

    x^4 A(x)^2 + x^3 (1+x)^2 (2+x)^j.

Here is a finite proof, with full enumeration in test_miss_budget_overlap.py.
For each side label its six slots from zero to five with four-pool
0123. Enumerate both triples among all twenty choices and mark
any used slot. For each of the 64 words record the success polynomial
P by weight. On the five other slots also record D by weight, counting
words that fail with the marked bit zero and succeed with it one.
For two profiles the joint polynomial is

    P_1 P_2 + x D_1 D_2

by the splitting identity. The test checks every coefficient for
every pair of distinct or equal profiles, classifying marks by
triple membership. The two sides may be relabelled independently
since only their marked slots meet. Equality is attained using
abcd, def, bcf on each side, marking a for a four-only side and
e for a triple side. A larger j only increases the stated polynomial.

Write B_j=A^2+x^(-1)(1+x)^2(2+x)^j. In the paired rows replace
A^m by B_j^(m/2) in the initial coefficient formula. The negative
power just reflects counting defects relative to four per pair.
The same replacement works on any matching, retaining A for each
unmatched group.

## Certifying the ratios

Use B=A^2 without matching, otherwise B=B_j. Let r be an entry
of the table and b=u/l. At t>=u/2 it suffices to have a uniform
strict margin in

    (B(x)/64)^(r/2) (1+x)^(3-b) / x > 2^(3-b/2)    for all x>0.

For no misses use just b=0. For the other column it is enough to
check b=0,3 since the log inequality is affine in b. The script
checks the endpoints using integers and fractions. In log x the
derivative of the log left side is

    (r/2) x B'(x)/B(x) + (3-b)x/(1+x) - 1.

It is strictly increasing by positive variance under weighting
coefficients by powers of x. The test brackets its zero by bisection.
On the bracket use the left endpoint for the polynomial numerator
and the right endpoint for denominator powers including any x^(-1)
factor. Raising to twice the denominator of r clears the exponents.
The computed ratio after powering by p=2 denominator(r) is
strictly greater than 1+p/5000. As p<=2000, convexity gives
2^(p/5000)<=1+p/5000. Thus the margin is at least 1/5000 bit
per l at the global minimum.

For completeness the minimum gives an exponential lower estimate on
the desired coefficient. Normalize A by 8 or B by 64, so removed
factors contribute exactly 3m bits. Each normalized factor dominates
1 coefficientwise. Retain just ceil(rl) single groups or ceil(rl/2)
matched pairs and discard any excess factors. This keeps the support
length O(l) even for arbitrarily large m. The table inequality still
applies since rounding is upward. The target exponent l lies strictly
inside the support for large l. For the interleaved column
use 4r>1. For no misses the free factor alone suffices.

The positive coefficient sequence on its support is log-concave.
This holds for A and the paired factors by direct inspection, and
for products by convolution. One proof is to shift away negative
powers, then use the nonnegative two-by-two minors of the Toeplitz
matrix of a log-concave sequence without internal zeros. The minors
are nonnegative by the decreasing adjacent ratios. Convolution
multiplies these matrices, preserving the minors by Cauchy-Binet
with finite sums on each entry. Thus we can choose x>0 making
the term at l largest by comparing its two neighbors. Its share
of the value is at least the reciprocal support length. Taking
logs loses only O(log l), absorbed by the strict linear margin.

## Additional ungrouped hits

Allow w more hits, interleaved arbitrarily. Each must have at
least one surviving label. Retain one such label per hit. Append
w dummy slots and split these singleton requirements away from
the grouped tests and each other, even if the original witnesses
coincide. There are enough slots since N>=6m. Equivalently one
may first transfer each singleton requirement to a fresh dummy.
The normalized bound is the previous coefficient at l-w instead
of l, multiplied by

    binom(N,d)/binom(N+w,d) >= (1-d/N)^w >= 4^(-w)

in the table ranges. Indeed d/N=1/3 without misses and in the
other column N>=6m and m>=.589l. For any widths s_i retained
from the extra hits, the analogous rule appends sum s_i dummy
slots, multiplies the previous polynomial by the product of
((1+x)^s_i-1), and takes the coefficient at l with normalization
binom(N,d)/binom(N+sum s_i,d).

Here are details for 0<=w<=l/25000. Before coefficient extraction
the shift of target contributes x^w to the ratio. For x>=1/8
the loss is at most 3w bits. Below 1/8 the unrounded ratio raised
to power l and multiplied by x^w is decreasing up to 1/8. Indeed
the test checks that the displayed derivative at 1/8 is below
-1/10 at both relevant endpoints, and w/l<=1/25000. Hence the
same lower bound holds everywhere. Rounding and truncation still
apply, and l-w is interior to the retained support. Including the
w extra tests and the normalization, the loss is at most 4w bits
before the logarithmic coefficient error. Since 4/25000<1/5000
the depth conclusion holds for all sufficiently large l.

## An exterior with two goods

Suppose the selected groups fit inside L surviving labels, with
2m<=L<=6m. Let v=N-L>=3 and d=2m+v-2. Restrict to 2m defects
inside those L labels, leaving two goods on the exterior. This
gives a product even when the selected groups overlap, since only
the chosen subpools must hit. Its first factor has at least

    8^m binom(L,2m)/binom(6m,2m)

words by dummy normalization. If L>=3m this is at least 2^(L-3m).
Indeed binom(L,2m)/2^L is log-concave in L, so compare endpoints.
At 6m there is equality. At 3m write a_i=binom(3m,i). Then
a_i a_(2m-i) <= a_m (a_i+a_(2m-i))/2 by log-concavity and
arithmetic-geometric mean. Sum over 0<=i<=2m and use Vandermonde
and sum_i a_i<=8^m to conclude binom(6m,2m)<=8^m a_m.

By [Miss budget](MISS_BUDGET.md) at one allowed exterior miss,
the product requires at least v-1+max(0,L-3m) tests, since
C(s,1)=2^(s+1)-1. Below 3m the first factor is still nonempty
by the positive normalized bound. The total depth is therefore
at least N+t-1, excluding savings when u<=t.

## Remaining issue

A general path need not have this grouping. In particular the
three-hit patterns of [Three hits](THREE_HITS.md) may use smaller
pools, and there may be too many ungrouped hits for the certified
ratios. The counting argument needs every earlier answer accounted for. It does not prove a universal lower bound.

Run python -B -m unittest test_miss_budget_overlap test_miss_budget.
The tests verify the local polynomial minimum, numerical margins
and finite examples of the normalized binomial inequality.
