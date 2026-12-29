# A five-item pool and its four-item successor

Unreviewed AI-assisted research draft. This extends
[Partner paths](PARTNER_PATHS.md) and [Last Path](LAST_PATH.md).
It uses the height argument, separation and count feedback of
[Reopening](REOPEN.md). The asymptotic conjecture remains open.

## 1. Local result and price changes

Consider the outstanding exact test {x,y} with x an endpoint of
a pending two-edge path P_2 and y assigned. Suppose y belongs to
an active positive five-set on assigned labels whose other four
members occur in no other active clause. **The test pays with zero
allowance**, even if y itself occurs in other positive clauses.
On a miss we may keep the four remaining labels as an isolated
pending positive four-set Q.

Every query touching Q and otherwise using only assigned labels,
free labels, other copies of Q and pending paths P_2 through P_27
pays as well. This includes queries on a single Q. We have not
closed all contacts with other types such as arms. Prematurely
assigning Q costs at most .044 if needed. A positive six-set is
not covered by the new entry rule.

Use Last Path with the following changes from the outset.

| Type | Target mean | Price | Early assignment allowance |
|---|---:|---:|---:|
| P_2 | 1.689 | 2.167 | .123 |
| Q | 1.360 | .765 | .044 |

Two copies of P_2 use twice the new mean and price. The previous
P_2 early allowance was .118. For the general constrained partner
the six-mode allowance becomes .061348, down from .062205.
Use .997 instead of .995 as the high actual good-probability
threshold in the separate sufficient test. The low threshold
remains .57. These are sufficient bounds, with no optimality
assertion for the enlarged menu.

## 2. Entry on a five-set

Write r=pz, F=q+r, B_j=F^j-q^j, and

    A = r F^2 + q r^2,   N = q r F,   T = 2^2.167 z^(-1.689),
    G = T A,   G4 = 2^.765 z^(-1.36) B_4,
    G3 = 2 z^(-1/2-4p) B_3.

All logs are base two. Reopen the five assigned labels together.
In each fiber given the rest X, the only constraint is the
positive five-set or y is forced defective. For the tilted old
word let u be the probability that y is good. It is respectively
q B_4/B_5 or zero. This uses the logical fiber before imposing
the exact total. The support ratios in Reopening (1) are

| Option | Ratio |
|---|---:|
| Assign the block and path without a test | G |
| Hit and assign everything | 2 T (A - N u) |
| Miss and retain Q | 2 T N u / G4 |

Indeed a miss sets x,y good and forces the middle path position
defective. Assign the spare. The four other old labels must be
positive together. Replacing their assigned mass B_4 by the
pending factor 2^(-.765) z^1.36 divides by G4. Any further
clauses through y are satisfied without it on the fibers used
for this miss. The four labels are then isolated. This option
is unavailable when y is forced, as the zero in the formula
requires.

For z through .9446 the first ratio suffices. Up to 1.016
from there put reference probabilities 1/(1+G4) on the hit
and G4/(1+G4) on the miss. In both contexts the average is

    2 G / (1+G4) > 1.

For larger z the hit alone pays even at u=q B_4/B_5. Section 4
gives the certificates. The reference probabilities describe
supporting inequalities. The final policy matches the mean by
separation and need not use these probabilities.

## 3. Subsequent tests

First assign any needed free positions at their ordinary parameter.
One can stop and reconsider the query after each such assignment.
A no-test assignment of Q also consumes positions permanently.

Two tested members of one Q suffice for a private hit regardless
of extras. One member of Q together with any one position of any
supported path likewise suffices. In the second case assign both
components on a hit of the selected pair. The checks use exact
counts by weight and the Pending mean-matching test. It remains
to take one member of each of k distinct copies of Q and j assigned
labels.

For k=1,2 and 0<=j<=2 reopen the j labels together. In each
fiber write v for the tilted probability of a miss on all tested
positions. The full-assignment hit ratio and the miss ratio keeping
one pending positive triple per pool are respectively

    2 G4^k (1-v),    2 G4^k v / G3^k.

The miss fixes the tested positions good. The untested triples
are isolated, each with the original Pending triple price and
mean. If the exterior prevents a miss the second ratio is zero.
Reference probabilities proportional to 1 and G3^k give

    2 G4^k / (1+G3^k).

This pays throughout [.5,2]. Outside that interval assign Q
without testing since G4>=1.

The remaining cases reduce to (k,j)=(1,3) or (3,0) by taking
a subset for a private hit. We check (2,1) separately as well.
For assigned extras the worst case is the unconstrained cube,
since an increasing fiber admitting the all-good word is the
whole cube. Thus it suffices to check

    2 (2^.765 z^(-1.36))^k (B_4^k F^j - (q B_3)^k q^j) / F^j

on [.5,2], using no-test assignment outside. With three pools
and no assigned positions we instead verify the hit directly
by mean matching.

The entry move reopens five labels and returns at most four to
pending status, always after spending depth. No subsequent move
here reopens more than three labels. The O(n) step bound still
holds since a test can restore only constantly many positions.
All new local sizes fit the 300-position buffer. Q has a fixed
positive target distance from both weight endpoints. The feedback
and O(n^(2/3)) count error of Reopening therefore apply under the
same prefix hypotheses. This does not bound the total number of
premature assignments.

## 4. Reproducible checks

Run python -B -m unittest test_five_pool test_partner_paths
test_last_path test_reopen on one line in this directory.
The tests restore earlier table defaults after use.

For the entry middle interval log G decreases through the right
endpoint by its log slope there. Log G4 is convex in log z, so
its maximum is at an endpoint. For any real h use

    log((1+2^h)/2) <= h/2 + .087 h^2.

This follows from ln cosh(t)<=t^2/2 by integrating tanh(t)<=t
for nonnegative t and using symmetry, with ln(2)/8<.087.
The verifier checks both endpoint upper bounds against the lower
bound on log G. For the high interval in odds w=r/q, let d count
the positive five-set and c the eight positions with both old
requirements and the added pair. The hit ratio is 2 T q^3 c/d.
At 1.016 its log exceeds .001. Every coefficient of

    (w c') d - c (w d') - 1.689 c d

is positive after translating to the split odds. The no-test
low interval uses the same variance argument as Partner paths.

For renewal, write f=log G4 and g=log G3. Both are convex in
log z. On each interval of width .01 from .5 to 2 take the
tangent to k f at the arithmetic midpoint in the z variable
(the tangent itself is in log z). Compare at each endpoint
with the above upper bound for h=k g. The exact function
log((1+G3^k)/2) is convex in log z by log-sum-exp. Its chord
therefore suffices. Outside this range the signs of the slopes
of f give the no-test bound. For the private hits with assigned
extras use the same tangent and chord method for the numerator
and denominator logs. The log polynomials have nonnegative
counts before taking logs. As in Reopening the rational proxy
and directed logs have errors far below the minimum .0001
margin in these interval checks.

The replay checks the earlier menus with the new P_2 row,
including the two-arm move retaining two paths, the path
crossings, the older four-set and assigned-path arguments and
the revised early assignment bound. Earlier fixed numerical
witnesses are used only where valid. In particular the two-path
test is also checked at the new summed mean and price. Other
types' full-assignment costs are unchanged. For Last Path
section 3 the root J=D is unchanged. Replace the slope floor
-.17 by -.172, still sufficient since (2.410-1-.33)/3>.172.
The old bracket gives .061344 < -log G(z0) < .061348.
The tests do not independently verify the global entropy
argument or imply that the outstanding mixed contacts are rare.
