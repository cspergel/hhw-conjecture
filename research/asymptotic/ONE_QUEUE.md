# One queue for delayed contacts

Unreviewed AI-assisted research draft. The asymptotic cutoff remains open.
See [the local checker](test_one_queue.py). This is a variant of
[Delayed contacts](DELAYED_CONTACTS.md) with the same conventions.

## 1. Statement

Suppose 0 < d < n <= 3d and a correct adaptive tree has height
H = n-S <= n-2. For each integer B >= 9 there is a feasible scored
prefix on which, writing G = S + (3d-n)/2,

    G <= .0394 E_{B-2}(L) + .211 B + O(n^(1/3)).

The constant is uniform in B. E_b is the maximum over disjoint nonempty
intervals of the sum of their loads minus b per interval, allowing the
empty collection. The prefix may depend on B.

The only possible positive loads L are below. Use the row after
reducing the query and applying the priorities in Delayed contacts.
A satellite is a formerly free label in a pending clause.

| test of a satellite | M | J1 | J2 |
|---|---:|---:|---:|
| alone | 3 | 1 | 0 |
| with one ordinary old label | 1 | 1 | 0 |
| with one ordinary free slot | 1 on miss only | 0 | 0 |

These are requests even when accepted. Negative loads are service
offers from [Interval queues](INTERVAL_QUEUES.md) section 4, counted
before clipping. Use -3 for U, -4 for its final bullet (wide or
colliding deferred contacts), and -1,-3,-4,-3 respectively on ordinary
wide transfers of 1,2,3,4 free slots. Use zero elsewhere. A contact
handled by a pending-group rule does not also get ordinary service.
One can optionally use the original B2 private action where applicable
instead of an ordinary M opening, with load -6.

For example if G >= delta n with fixed 0 < delta < 1, take
B = floor(delta n) for large n. Some interval must have load > B-2
and length > (B-2)/3. In particular the obstruction requires linearly
many of the listed contacts on a single prefix. We do not yet
exclude this. An o(n) excess estimate for sublinear B on these
witnesses would suffice for the asymptotic cutoff.

## 2. Policy

Use x=z^30, u=1+x, w=2z^10, v=(10x)^(1/30), y=(4x)^(1/30).
Keep the initial phase, fixed and booked rules and ordinary tests
of Interval queues. Choose pending M, J1 and J2 on mixed openings,
never the waiting-pair rule. Consequently there is no waiting second
endpoint. Use no high counter, taking j=0 in section 4 of Interval
queues. In particular on three free slots use hit probability 10/13
and defer the triple at T=y^39 on a hit. Replace its F contact as
below. The basic policy uses no optional longer blocks.

Keep the prices and priorities of Delayed contacts with one row changed.
On J2 (old a, satellites b,c) take opening hit probability .68 and
satellite factor .86 w² for a defective, 2.841 z^32 for a good.
Keep the anchor bit weights separately. Write A=.925w and D=1.464 z^33
for M's two corresponding factors. Carry all exterior constraints.

* On F, testing ad where abc is a deferred triple and d is fresh,
  give weight .56 to a hit reserving M on ad, returning abc to
  the exterior as a positive clause, and .44 to a miss booking bc.
  Splitting on a gives the check

      2[.56(x u² A + (u²-1)D) + .44(2xw)] >= 1.004 T w.

  This is why the former high demand disappears. We discard the gain.
* On J2 satellite b alone or with an ordinary old label use .40 or
  .54 raw hit probability respectively. A miss fixes the tested bits
  good and reserves M on ac. The checker enumerates the increasing
  exterior restrictions on a and the companion. Keep the old .60
  rotation rule with a fresh companion and the original anchor,
  joint and wide rules at the new price.
* On J1 satellite c with fresh d use .38 rotation hit reserving M on
  cd with abc retained, .38 raw hit retaining both clauses, and .24
  raw miss leaving ab positive. With unrestricted anchors put U=u²,
  V=U-1 and R=1.554 z^31 + .852 w V. On a nonempty anchor word
  cancel its weight and put U=V=1 and R=.852w. Check

      2[.38(x U A + V D) + .38(x U u + V x) + .24 V] >= w R.

  The two hit actions follow the same tree edge. Choose one action
  globally, including the representation of the resulting state.
* On M satellite with fresh d use .693 rotation hit and .307 miss,
  requesting one unit only on miss. Use U=u,V=x,R=D+xA when
  unrestricted, U=V=1,R=A otherwise. Check

      2[.693(x U A + V D) + .307 g V] >= w R

  with g=v on acceptance and 1.0177 on rejection.

For remaining charged contacts release raw. With room in the queue
use the original hit probabilities and multiply both prices by v^i
for a request of i units. Otherwise leave the queue unchanged and
use the following probabilities and boosts on both answers.

| contact | i | accepted p | rejected p | boost | upper bits |
|---|---:|---:|---:|---:|---:|
| M singleton | 3 | .58 | .61322 | 1.08525 | .1181 |
| M with old | 1 | .61 | .63870 | 1.01196 | .0172 |
| J1 singleton | 1 | .50 | .33966 | 1.01780 | .0255 |
| J1 with old | 1 | .63 | .64459 | 1.00911 | .0131 |

Writing C for parent price, R for total raw mass and M0 for raw
miss mass, the comparison is 2g[pR-(2p-1)M0] >= C. For the singleton
the queried label is literally the satellite, so p below one half
needs no padding or swap bound. With an old companion p exceeds
one half and section 3 of Delayed contacts applies. Its optional
free-anchor exchange and private-neighbor M singleton rule still
apply with zero load when chosen instead.

## 3. Exact count and stopping

Use one low counter l starting at zero, with the clipping and
all-or-nothing rejection convention of Interval queues. Include
10^(l/30) in the prefactor and subtract l from the old coefficient
index. Apply the [common multiplier](FINITE_KERNEL.md) on the actual
bounded fibers, before any division used in a comparison. All local
differences are from a fixed finite list, including all increasing
restrictions. The auxiliary probabilities certify an average only.
Take a single maximizing action after summing the fibers, including
elapsed time, counter and any rejection boost. Thus the previous
relative error O(m^-2) per step still applies for m=ceil(n^(1/3)).

Let s count slots including booked slots, t deferred triples and f
the satellite count in each pending M or J group. Set

    30U = 20s + 51t + 20 sum f.

If using the optional groups below add 64 per D4, 47 per P4 and
75 per D5. With kernel degree N=O(m), stop at first

    30U <= max(B+N+10,20(N+10)) + 3000.

Indeed for every supported term the required count minus the center
is between -(N+10)/30 and (N+10+B)/30. Lift a zero anchor word by
making its designated anchor defective as in Delayed contacts section
5. This preserves all increasing exterior constraints. The remaining
satellites are free with residual center (k-30)/30 or f/3, where
k is 33,31,32 for M,J1,J2 respectively. The available increase is
at least 2f/3 and the available decrease at least f/30. Slots and
triples have centers 1/3 and 39/30 with ranges [0,1] and [1,3].
Thus total margins are at least U upwards and U/20 downwards.

These inequalities imply strict interiority above cutoff and at
crossing. A move removes far less than 3000 in 30U, since even four
selected groups cost at most 4 times 75, and fixed or booked moves
use bounded subsets. Check after each conversion too. As in
[Five labels](FIVE_LABELS.md), all counts in range occur. An interior
count has multiple realizations, either within a component or by
transferring one defect between distinct components at opposite
extremes. So a leaf cannot interrupt the prefix. At an initial entry
below cutoff use the original feasibility directly.

Count lifted exterior words at stop. They admit distinct physical
completions. Each has total prefactor apart from the counter at most
2^(3U). Indeed the normalized kernel is at most one, bookings plus
slots cost at most 2s bits, each T costs 2.6 bits, and the preimages
of a lifted group contribute at most b+a 2^f < 2^(2f) using the
price notation of Delayed contacts. These product bounds allow
correlations. The terminal overhead is therefore at most

    3U + B log2(10)/30 <= .211 B + O(m).

The initial score n+(3d-n)/2-O(1) is bounded by H plus this overhead,
the O(n/m²) accumulated error and the rejection costs. Each rejected
unit costs below .0394 bits including the miss-only rotation
(log2(1.0177) < .0254). The excursion argument of Interval queues
bounds their number by E_{B-2}(L) since requests have size at most
three. This proves the displayed estimate within the earlier framework.

## 4. Optional isolated group

Here is an alternative to the direct F rule. On a hit keep abc,ad
as an isolated D4 with price L4=.629961 y^56. Use hit weight 9/16
and otherwise miss and book bc. Relative to Tw, the two prices
including the test are at least y^7 and exactly y^(-9) respectively,
since 4(.629961)^3 > 1. Weighted AM-GM suffices.

At any time before a test D4 can convert into M on ad with abc
returned to the exterior. Indeed

    (u²-1)D + x A u² >= L4.

Apply the common multiplier separately at each such zero-test
conversion, checking the stop after each. There are at most n
conversions because only a paid F test creates D4. Thus even if a
test meets many such groups, converting them sequentially before
ordinary processing still costs O(n/m²) overall. Unconverted groups
away from the query are untouched. The following alternatives apply
to exact reduced queries, without other groups in the query.

* On d alone use .40 hit fixing d defective and returning abc to T,
  else miss forcing a defective and releasing b,c as free slots.
  Offer one unit of service (load -1), or take zero. Check
  2x(.40 T + .60 w²) >= L4 times 1 and v.
* On d with one ordinary old label use .55 raw hit, else miss
  forcing a defective and releasing b,c as slots. Put
  R=xu³+x(u²-1). Check 1.1R >= L4 for the forced companion
  and 1.1(Ru-xu²)+.9xw² >= L4 u otherwise.
* On d with one free e use .64 hit keeping D5 on abc,ad,de and
  .36 miss forcing a defective and releasing b,c as slots. Check
  1.28(.396851)y^75 + .72xw² >= L4 w. Use Five labels and
  Delayed contacts for D5 and P4.

All three isolated group types cost under four bits each. D4 has
center 56/30 and range [1,4] with unique minimum a and multiple
words at 2 and 3. D5 and P4 have centers 75/30 and 73/30 and ranges
[2,5] and [2,4] respectively. These satisfy the margins and counting
bounds above. A further alternative on a T singleton is to force a
miss, reserving M on the surviving pair with weight .25 or booking
it with weight .75. The check is .5(D+xA)+3xw >= 1.24 T.
This alternative has zero load and replaces U service.

## 5. Why changing the prices alone is difficult

Consider a zero-load mixed opening with j old anchors and one
satellite. Use the usual miss and an arbitrary pending price on hit.
Require both opening and subsequent satellite singleton to pass on
the unrestricted and forced-nonempty anchor fibers. The singleton
uses only the two raw answers. Write p,q for the respective hit
weights, common across fibers, and R for the unrestricted pending
mass. Write H for its satellite factor on a nonempty anchor word.
The forced comparisons already require

    2pH >= w,       H <= 2(1-q+qx).

**M.** No choice works, even allowing prices and probabilities to
depend on x. Take x=.343, so w=1.4. The unrestricted opening needs
pR >= p+.7(1+x)-1. The singleton has raw hit mass xu and miss
mass x, hence R <= 2(x+x²q). By the forced comparisons,
(1-x)pq <= p-.35. Consequently

    p+.7(1+x)-1 <= 2xp + 2x²(p-.35)/(1-x).

This is false at both p=0 and p=1 and the difference is affine.

**J1.** Here assume constant p,q and nonnegative nondecreasing
H/w and D0/x, with D0 the zero-anchor price. This covers nonnegative
power sums with respective exponents in x at least 1/3 and 1.
Put r=x^(1/3), V=(1+x)²-1, A0=pH/w, B0=pD0/x, Q=pq.
The following are necessary, using R=D0+VH and multiplying the
singleton comparison by p.

    2p - 2wV A0 - 2x B0 <= 2-w(1+V)
    -2A0 <= -1
    -2V p + wV A0 + x B0 + 2[V-x(1+V)]Q <= 0.

Sum the first row at r=.57,.58 with weights 3920,5498, the second
at .58 with weight 3478, and the third at .85,.86 with weights
4822,1000. Replacing A0 and B0 throughout by their values at .58
only decreases the left side by monotonicity. Even then all four
coefficients of p,A0,B0,Q are positive and the right side is below
-28. This contradicts nonnegativity.

These are restrictions on this particular common comparison.
They leave open changing what survives a singleton, relating the
fibers through earlier clauses, or amortizing losses across tests.
They give no lower bound on the queue load of arbitrary strategies.

## 6. Reproduction

Run python -B -m unittest test_one_queue test_delayed_contacts
test_private_service test_five_labels test_interval_entropy
test_interval_queues test_unbounded_pairs test_rational_pairs
test_finite_kernel test_triple_slots test_gaussian_slots on one line.
The revised checker includes 12,320 wide comparisons, some redundant
alternatives from the older tables, and exact sign checks for both
obstructions. These tests do not machine-check the adaptive argument.
