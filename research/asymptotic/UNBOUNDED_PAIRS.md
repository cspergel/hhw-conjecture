# Mixed pairs without a capacity limit

Unreviewed AI-assisted research draft. The asymptotic conjecture
remains open. The bound in [Rational weights](RATIONAL_PAIRS.md)
had a capacity of ceil(n^(1/3)) waiting pairs. Here a second choice
of weights works for any number of waiting pairs. It can also be
used for overflow while retaining the original weights up to their
capacity. There is a cost tradeoff.

## 1. One path, with no overflow term

Take 0<d<n<=3d, D=3d-n and a correct OR tree of height H=n-S<=n-2.
Use the initial phase, conventions and notation of
[Finite weight](FINITE_KERNEL.md) and Rational weights. Use the
new rule on every nonprivate mixed pair of one ordinary old and
one fresh label. The following holds on a feasible prefix.

    S + D/2 + .048 W + .34 B2 + .02 B3 + .21 U + G
      <= .114 (M + I) + .047 Z + .042 R + .034 J1 + .091 J2
          + .009 F* + O(n^(1/3)).

* M counts ordinary mixed opening misses under the new rule. Z
  counts opening misses using the isolated star option below.
* I counts resolutions testing the second endpoint alone. R counts
  misses on the second endpoint with one fresh companion and no
  other padding after removal of fixed goods.
* G is the sum of the gains in sections 2-3, each counted once.
  The other symbols retain their meanings in Finite weight. Private
  neighbors exclude waiting endpoints. Classify each move only
  under its actual rule. Break the runs for F* at all new actions,
  including any zero-test conversions.
* An opening hit creates a waiting pair. Follow it through any
  number of rotations until resolution or cutoff. Call this one
  chain and count a missed opening as a chain of length zero.
  Each chain pays **at most once**, at most .114 bits. Multiple
  chains may be resolved together, with the indicated gain once
  per query. A released fresh label may start a new chain.

For instance if P counts openings and A counts resolutions by
testing the first endpoint, then .114(P-A) bounds all four chain
terms and G>=.187 A. Hence

    .114 P >= S + D/2 + .301 A - .034 J1 - .091 J2 - .009 F*
               - O(n^(1/3)).

For fixed d/n above one third and sublinear J1+J2+F*, this forces
linearly many openings and limsup A/P < .379. It still permits
linear losses. Controlling their number or recovering them on
longer intervals is an open step.

## 2. Opening and conversion

Keep u=1+x, w=2x^(1/3), T=(4x)^1.3. A waiting pair ab is positive.
Only the first endpoint a can have other constraints. In the
comparison, give a=1 price alpha xw and a=0 price (c-alpha)xw,
where

    alpha=.899, c=1.756.

Sum over allowed values of a. As before, estimates on the two
values separately are formal. Feasibility is checked in aggregate.
Probabilities certify averages. Choose the action of largest
boosted child weight including booking and time changes.

On ab with a old and b fresh use probability .5562 of creating
a waiting pair by answering hit. On a miss fix both good and
boost by 1.082. The old bit is either forced by exterior clauses
on the fiber or unrestricted. Check

    1.1124 alpha >= 1,
    1.1124 c xw + .8876(1.082) >= uw.

An optional improvement applies when a is a leaf of an isolated
star az,zy. These three old labels have just these positive clauses.
Take hit probability .4815, again creating a waiting pair. On miss
fix a,b good and z defective and release y as a fresh slot. Boost
the miss by 1.033. The star price before adding b is x(u^2+x).
When a=1 the other labels have price u^2-1, and when a=0 they
have price xu. Thus the hit price before the test factor is
x^2 w(cu+alpha). The miss has price xw. Check

    2[.4815 x(cu+alpha) + .5185(1.033)] >= u^2+x.

Keep explicitly fixed labels outside the active system. Remove
satisfied clauses. If an exterior unit forces a waiting a, one
may fix it and release b as a slot at gain .153. If a has no
other clauses one may instead turn ab into a booked pair at gain
.187. These optional conversions take no test. They replace
alpha xw by xw or c xw by 2xw, with no index change. Only use
actual clause information, without conditioning on the total.
Each conversion removes a waiting pair.

## 3. First contact and rotation

Handle fixed responses and booked pairs first. Absent any waiting
contact, use the rules of Rational weights with section 2 above
in place of nonprivate mixed openings. Otherwise apply the contact
priority of Rational weights sections 3-4. Ignored padding imposes
no restrictions. Raw release retains all previous positive clauses
and the actual answer or selected forced hit. Fix explicit bits
including the first endpoint forced by a second-endpoint miss.

If any first endpoint a is tested, force it defective and release
its mate. This gains .187 since 2/c>2^.187. If a second endpoint
b is tested together with a deferred triple member, force those
two jointly positive and release both blocks raw. Gain .140 using
the two triple comparisons there with right sides multiplied by
1.102. In this and the remaining cases no first endpoint is tested.

For a query containing a single b and no deferred member, take the
following actions. With just b and one fresh label f, take a raw
hit with probability p=.033265, a rotation with probability r=.63
and a miss with probability q=1-p-r. Boost only the miss by 1.0291.
Rotation answers hit, returns a to the exterior, retains ab as an
exterior clause and replaces the waiting pair by bf. The new first
endpoint b has exactly the allowed dependence on earlier clauses.
When a=1 the new pair has price c xw and when a=0 it has price
alpha xw. The miss fixes b and f good and a defective. Check

    V = 2[p(u^2-1) + r c xw + q(1.0291)],
    V >= alpha w^2,       V + 2[p u + r alpha w] >= c w^2.

These are the forced and unrestricted comparisons after cancelling
the common x. A rotation extends a chain without any charge.

In the other cases use raw release. In the table f counts fresh
companions, e selected old companions and p is hit probability.
Cap f at three, forcing the selected hit when p=1. When f=0 or 1
and old companions occur select one. Extra old padding is allowed
except on the singleton row. The multiplier g boosts both branches
and h is a certified lower factor after boosting.

| f | e | p | g | h | gain in bits |
|---|---|---|---|---|---|
| 0 | 0 | .6337 | 1.082 | 1 | 0 |
| 0 | 1 | .648 | 1 | 1.0095 | .013 |
| 1 | 1 | .7172 | 1 | 1.0834 | .115 |
| 2 | 0 | .807 | 1 | 1.0698 | .097 |
| 3 | 0 | 1 | 1 | 1.2716 | .346 |

Use the single-contact comparisons of Rational weights section 3
with both right sides multiplied by h. Only the singleton has a
charge here. Pay .114 regardless of its answer.

For several second endpoints use the selection and prefix sums
of Rational weights section 4. With k selected pairs and f selected
fresh companions require

    2[p R_j u^f - (2p-1)] >= h w^(k+f) C_j   for 0<=j<=k.

| k | f | p | h | gain in bits |
|---|---|---|---|---|
| 2 | 0 | .768 | 1.0301 | .042 |
| 2 | 1 | .881 | 1.1759 | .233 |
| 2 | 2 | 1 | 1.3042 | .383 |
| 3 | 0 | 1 | 1.0322 | .045 |

As there, allowed first-endpoint vectors are increasing. The
fractions allowed at successive numbers of zeros are nonincreasing,
so the initial-segment checks imply every such comparison.

## 4. Why no capacity is needed

Apply the common multiplier of Finite weight with m=ceil(n^(1/3)).
Let its degree before translation be N. Use index j(Y)-40l and
extra prefactor 2^l for l waiting pairs, excluding their labels
from the exterior word Y. Sum over all compatible first-endpoint
vectors with i zeros using scalar weight alpha^(l-i)(c-alpha)^i.
The index and prefactor account for (xw)^l under x=z^30.

Unlike the rational rule, these scalar factors do not enlarge
the support of the multiplier. Condition on all untouched first
endpoints before each comparison. Their scalar weights are common
on both sides. Use one action globally by the maximum versus
average argument. As in Rational weights section 6, changing
old clauses can exclude some vectors on one branch. This simply
gives zero contribution there. The local list is finite because
only boundedly many labels enter each comparison. Zero-test
conversions are exact and do not require multiplier error.

Stop at s+h+l<=N+100, where h here counts deferred triples.
The supported residual counts are within (N+10)/30 of
s/3+1.3h+4l/3. Setting all first endpoints defective preserves
all earlier increasing constraints. The l mates can then range
freely, giving the whole interval [h+l,3h+s+2l]. Both margins
from the center are at least .3(s+h+l), so above cutoff and on
crossing, all contributing exterior words lift as in Rational
weights. In particular even if s=h=0 above cutoff there are
multiple choices among the l mates. Each step drops the size by
at most ten. At stop the sum of scalar weights per exterior word
is at most c^l. Even with the extra 2^l this costs O(m) bits
because l is now O(m). Counting exterior words and summing
O(m^-2) per test proves section 1. This reasoning permits linear
l earlier on the path.

## 5. Optional use alongside rational weights

One may choose either rule at each opening, keeping at most m
rational pairs at a time. Use Rational weights charges for those
pairs. Retain their original single-pair rules, and reserve
rotation and zero-test conversions above for constant pairs.
Use the new multi-pair gains only for an entirely constant
selection. On a selection with both sorts use the probabilities
of Rational weights section 4 and no gain. This means .77 for
two pairs with zero or one fresh companion, otherwise one.

Indeed the price summed on an increasing set of first endpoints
is nondecreasing in each pair's alpha and c separately. Fixing the
other bits leaves factor zero, alpha or c after removing xw.
So bound every alpha by .899 and every c by the pointwise larger
of 1.756 and the earlier rational c(x). The prefix comparisons
pass with each of these two uniform choices of c. The raw side
is independent of the choice. This verifies dominance on the
positive axis for the actual mixed comparison. Clear only the
denominators of the actual rational pairs before applying the
multiplier, without introducing any maximum into the polynomials.

Use the support estimate of Rational weights with N enlarged by
150m, since only the rational part needs denominator factors.
Count both types in l at cutoff, and only rational pairs against m.
The scalar sum for the constant part still costs O(m) bits at
stop. The two types together can have arbitrarily many waiting
pairs subject only to disjointness and the rational capacity.

## 6. Two cancellations on the same path

Consider a consecutive interval of the following three actions.

1. Defer a hit on three fresh labels a,b,c.
2. Take a raw hit on a and a fresh d.
3. Miss on b and a fresh e under the constant opening rule.

The residual contains the isolated star ac,ad. The five slots
consumed and the three tests give ratio

    8x(u^2+x)/w^5 >= 1.08.

This is an endpoint comparison for the actual actions, without
reference probabilities. Add it to the multiplier list. On this
interval remove the opening miss charge and credit .111 bits,
up to the usual multiplier error.

Alternatively continue with a miss on c and a fresh f using the
isolated star rule. This fixes a defective and returns d to the
slots. Add one booked hit on a free pair. Now the ratio is

    (16x/w^5)(4x/w) = 1.

The second factor is the booked hit including one virtual slot.
The combined change removes six slots and accounts for two
defects, with six units of time plus bookings. Both miss charges
disappear exactly, even if d was used in that free pair. Do not
also credit the shorter interval.

These replacements work on disjoint closed intervals. Within
one interval independent copies may interleave if all referenced
labels are distinct between copies, each begins with slots free
at interval entry, no other actions intervene, and remaining stars
are untouched through the end. Prices then multiply. For example
a coefficient comparison K A >= lambda K B with nonnegative
A,B gives K A^r >= lambda^r K B^r by successive multiplications
by A and B. Balanced runs used elsewhere must be split at the
chosen interval boundaries and F* recomputed there. Nothing
requires these intervals to occur. This argument does not commute
an arbitrary adaptive choice through a partially completed copy.

Run python -B -m unittest test_unbounded_pairs test_rational_pairs
test_finite_kernel test_triple_slots test_gaussian_slots on one
line. The new tests certify local inequalities and bit conversions
with rational arithmetic. The proof connecting them to a single
path still needs independent review.
