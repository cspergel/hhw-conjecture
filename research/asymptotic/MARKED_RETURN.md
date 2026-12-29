# Returning to a marked position after intervening splits

Unreviewed AI-assisted research draft. This strengthens the
same-position option of [Return probes](RETURN_PROBES.md)
in its permitted interruptions. It does not require keeping
the whole triple intact. The asymptotic conjecture remains open.

## 1. A waiting value

Start with the first probe of Return probes section 2, with
hit prediction r and split probability b (beta there). Keep
the shifted isolated pair on a miss. On a hit mark the probed
item x. Give it waiting value U in case F (the padding missed,
so x is forced) and V in case A (the padding hit). The mark
is public and the value is determined by the private assigned
list. Use no redraws. Reports, other tests, new triggers and
ordinary or silent splits at other members are allowed, provided
x stays in its unfinished group. Even if x later becomes forced
in case A, retain value V. One mark per group.

Settle the mark when a test includes x. The rule assigns the
entire current group, pair or triple. There is no condition on
the other tested positions. It may complete the test with a
hit or leave the same query pending. In the latter case the
mark is gone, so process any remaining marks in public order
or continue normally. No test is counted twice. A hit may
leave other marks waiting. Give shifted isolated pairs priority
on first use as before. Abandon a mark before any incompatible
operation or at stop. Keep the ordinary logical restrictions.

Use the following rows separately, chosen at the start. The
increment to the Hidden triples bound, replacing the scores
of the opening and settlement operations, is at least

    E[ gain * starts - U * abandoned F - V * abandoned A ].

A silent settlement uses no depth. The actual test after it
is still available. Nonparticipating steps retain their own
scores. This includes any intervening steps affecting the
marked group. No bound on abandonment is assumed.

| ell | r | b | U | V | gain |
|---:|---:|---:|---:|---:|---:|
| .06 | .5502034 | .438086 | .081619 | -.13803677 | .00000015 |
| .10 | .557 | .454 | .1375 | -.138037 | .0177 |
| .138 | .565 | .467 | .1865 | -.138037 | .0382 |
| .20 | .601 | .508 | .26303 | -.210211 | .0552 |
| .378 | .733392 | .6284 | .4625758 | -.4658435 | .0868128 |

Indeed the opening score plus increase of waiting value is
bounded by the smaller of the following two expressions
from below, with O as in Return probes and all logs base two.

    1+log r+V,    O(r,b)+b U.

Subsequent changes of posterior alone do not alter the actual
value. The following settlement pays its expectation given
the public past. This gives the display by telescoping. Use
the block reports, 100-position buffer and O(n^(2/3)) error
of [Public mean](PUBLIC_MEAN.md), since only public mean
matching is required at settlement. Each silent settlement
assigns a new group, and all shifted parameters are between
.06 and .25. The newly assigned labels and modes are public,
while the values assigned to those labels remain private.

## 2. Sharp settlement tradeoff

Consider arbitrary mixtures of conditional group states of
Hidden triples, with x forced in F and unrestricted in A
apart from the group constraints. Keep all old assignments.
Assign the entire group, either silently or with a private
hit on x. For 0 <= ell < 1 one can pay

    U = log(1+ell),
    V = min{c, q log(1-ell)+p log(1+ell)},
    z0 = 2q/(1+p),    c = log(q/(1-p z0/(2q))) - p log z0.

Either payment can be rounded down. Here c is about -.138036762.
The upper limit on V for this U is exact over this relaxed
class of starting laws, without a reachability assertion.

For the lower bound use the mass comparison of
[Exact scores](EXACT_SCORES.md), sections 3 and 5, with
one group and no redraw. At multiplier log(pz/q) use
reference probabilities 1-L for silent and L for hit, with

    L = max(ell, pz/(2q-pz))   for pz < q,
    L = 1                       otherwise.

A forced selection pays at least log(1+L) as free companions
have full mass ratio at least one. Otherwise it suffices to
bound the two elementary ratios of Exact scores. After
multiplication by z^p these are

    P = (1-L)q + (1+L)pz,     A = q + (1+L)pz/2.

For L=ell with pz<q, P is the smaller. The minimum of
P/z^p with L fixed at ell is (1-ell)^q (1+ell)^p,
by weighted AM-GM. At the balancing choice they agree at
q/(1-pz/(2q)). After division by z^p the minimum is at
z0 by differentiation. For pz>=q the smaller is A and
its ratio is at least one. This covers every z. The same
reference works on all private lists. Normalize output
masses and subtract the waiting value before averaging.
The public convexification in Revisit section 3 now gives
zero expected weight change and the required score.

For necessity, a silent assignment may always be followed
by observing x when the entire query is x. This costs one
unit of depth and reveals at most one bit. One can drop
the extra public mode information afterward, increasing
conditional entropy. Thus a converse allowing the actual
answer also bounds this settlement rule.

First use only A with the matching example of Exact scores
section 6 for g=1,k=0. This gives V<=c. For the other bound
use a pair with companion always forced, x forced in F
and free in A. Put probability a=(1-ell)/(2q) on A.
The old list distinguishes the cases. Mean matching forces
probability p for x in A on average. Thus new entropy
conditional on the list is at most a h(p), which just
covers the old debt. The test costs one and the miss
probability is aq. Hence

    a V + (1-a) U <= 1-h(aq)
      = aq log(1-ell) + (1-aq) log(1+ell).

This implies the second bound. These examples concern the
settlement in isolation. They need no assumption about how
frequently such public histories occur.

## 3. Limit on the opening calculation

Within the two displayed opening inequalities and this
universal whole-group settlement, nonnegative gain needs
U > .081618. Thus the first row is within .000001 in its
F payment. No lower bound on all possible policies follows.

Indeed V<=c forces r>=r0=2^(-c)/2. For fixed b maximize
O(r,b) by taking r=max(r0,b). The resulting function of b
is concave. Its prediction and h(b) part is one minus the
binary divergence to r0 below r0, then constant with matching
derivative. The spare entropy is a concave perspective.
After adding .081618 b the derivative below r0 is

    log((1-b)r0/(b(1-r0))) + 2h(p)-1-h(s)
       + (s-2p) log((1-s)/s) + .081618,

where s=(mu-1-2pb)/(1-b). The derivative changes sign
between .438085 and .438086. Both endpoint scores are below
-10^-7 and the absolute endpoint slopes are below .00002.
The tangent bound over this interval is still negative.
Concavity covers all feasible b, including boundary limits.

Run python -B -m unittest test_marked_return test_exact_scores
test_return_probes on one line. The new tests use the directed
intervals of Exact scores to check the rows and tangent signs.
Rational spot checks exercise the mass identities. The tests
do not prove the policy applies without losses to every tree.
