# A finite weight for the exact count

Unreviewed AI-assisted research draft. The asymptotic cutoff remains
open. We improve the error in [Deferring positive triples](TRIPLE_SLOTS.md)
from O(n^(2/3)) to O(n^(1/3)), remove the E cost and cancel some F
costs. The F coefficient outside the cancellation increases from .007
to .009. This proof needs neither the packet estimate nor a separate
bound on a fixed layer of disjoint triples.

## 1. Path statement

Keep 0<d<n<=3d, H=n-S<=n-2, D=3d-n and the query classifications
of Deferring positive triples. For some feasible prefix of the given
tree we have

    S + D/2 + .048 W + .34 B2 + .02 B3 + .21 U
        <= .147 M + .034 J1 + .091 J2 + .009 F* + O(n^(1/3)).

Here M is the number of nonprivate old/fresh pair misses, Jf the
number of mixed triple misses with f fresh labels and 3-f old ones,
and F counts misses on a deferred triple member with one fresh label.
U counts tests on a deferred member alone after deleting missed goods.
W counts fresh transfers in wide tests. B2,B3 count private pair
tests as in [Gaussian slots](GAUSSIAN_SLOTS.md). As before, fixed
labels and booked contacts have priority. Charges occur only in the
scored phase. All charged sets are disjoint. In particular

    2(M+F) + 3(J1+J2) <= n-d.

To define F*, take maximal consecutive runs of the following actions.

* O, a deferred hit on three fresh labels
* F, the miss just defined, always booking the residual pair
* resolution of a booked pair or a response to an explicitly fixed
  bit or empty test

Sum max(0, number of F minus number of O) over these runs to get F*.
Even F before O can cancel. The estimate does not bound the loss
from a linear number of separated misses. For example the mere
disjointness constraint still allows M proportional to n.

## 2. A common polynomial multiplier

For a finite list of real Laurent polynomial comparisons A(z)>=B(z)
on z>0, with A and B having nonnegative coefficients, there is one
nonzero polynomial K with nonnegative coefficients of degree O(m)
such that for every comparison

    (1+C/m^2) K A >= K B             coefficient by coefficient.

Here m is a positive integer and C depends only on the fixed list.

Proof. It is enough to find one multiplier per comparison and take
their product. Ignore identities. Shift the exponents so A has
lowest exponent zero and degree d. By dominance at zero and infinity
the exponents of B are in [0,d]. Factor

    A-B = z^l H(z) product_i (z-r_i)^2,

listing every positive root with half its multiplicity. Interior
roots have even order. H is positive on [0,infinity) with positive
leading coefficient. Choose fixed L>=d so (1+z)^L H has positive
coefficients. This is the two-variable homogeneous case of Polya's
theorem, see [Powers and Reznick, section 1](https://reznick.web.illinois.edu/11200.pdf).
Indeed for e=deg H the coefficient at k divided by binom(L+e,k)
is uniformly within O(1/L) of
sum_i H_i t^i(1-t)^(e-i), t=k/(L+e), by expanding the fixed-length
falling factorials in binom(L,k-i)/binom(L+e,k). The latter polynomial
has positive minimum, including the endpoints.

Put theta=pi/(m+2). Replace each quadratic by

    Q_r = z^2 - 2r cos(theta) z + r^2.

The resulting product including z^l H differs from A-B by O(m^-2)
in every coefficient, within degrees 0 through d. After multiplying
by (1+z)^L the difference is still O(m^-2) throughout. Since
(1+z)^L A has strictly positive coefficients in every position from
0 through L+d, adding (C/m^2)(1+z)^L A to (1+z)^L(A-B) dominates
the modified expression times (1+z)^L coefficientwise.

Finally multiply both by the product over the roots of

    K_r = sum_{j=0}^m sin((j+1)theta) (z/r)^j.

Each Q_r K_r equals r^2 sin(theta) [1+(z/r)^(m+2)] by the sine
recurrence. See also [Motzkin and Straus, Theorem 2.1](https://msp.org/pjm/1969/29-3/pjm-v29-n3-p13-p.pdf).
The modified side is now coefficientwise nonnegative. This proves
the lemma with multiplier (1+z)^L times the product of the K_r.
Translations of the coefficient sequence and positive rescaling
preserve the comparison.

The order is sharp in general. For (1+epsilon)(1+z^2)K >= 2zK
coefficientwise with K of degree m, multiply inequalities at positions
1 through m+1 by sin(j theta) at position j and sum. The recurrence
gives (1+epsilon)cos(theta)>=1. Equality holds with K_1 above.
This limits only the uniform multiplier construction.

## 3. Local rules

Use the initial phase, state, restrictions and choices of Deferring
positive triples with the following changes. Put

    mu=13/10, u=1+x, w=2x^(1/3), T=(4x)^mu,
    P=u^3-1, B=2x+x^2.

Recompute the opening hit probability 1/mu on three fresh labels.
Keep all mixed opening tables including miss boosts. Modify deferred
contacts as follows.

* U. Miss, keeping the residual positive pair raw with probability
  1/4 and booking it otherwise. Check .5 B + 3xw >= 1.16 T.
  This gains at least .21 bits.
* F type. Use raw hit probability .77 and book on a miss, boosting
  only misses by 1.006. Check 1.54(Pu-B)+.46(1.006)2xw >= Tw.
* E type (one deferred member with one old label). Take raw hit
  probability .531 and book on a miss with no boost. Check
  1.062(Pu-B)+.938(2xw) >= Tu, and 1.062P >= T when the old bit
  is forced by the exterior clauses.

The probabilities certify an average. Choose the action maximizing
the boosted child weight including booking change. The exact checks
in test_finite_kernel.py cover these inequalities, remaining deferred
contacts and mixed openings with the changed T. For the numerical
checks only use y=(4x)^(1/30), so T=y^39. Unchanged comparisons
are in test_gaussian_slots.py. The singleton, pair and fresh triple
opening comparisons follow by weighted AM-GM as before.

## 4. Exact layer

For the multiplier use x=z^30, so w=2z^10 and T=4^mu z^39.
Keep elapsed time t, booked pairs b, slots s and deferred triples h.
For each allowed exterior word Y write

    q(Y) = d - fixed defects outside the exterior - b - |Y|,
    j(Y) = 30 q(Y) - 10s - 39h.

Take m=ceil(n^(1/3)) and a common multiplier for the comparisons
below. Translate and scale its coefficients K_j to have maximum 1
at the initial scored index (0 or 10). Write R=O(m) for the degree
before translation, so support lies in [-R-10,R+10]. Use

    C = 2^s 4^(mu h) sum_Y K_{j(Y)},    V = t+b+log2 C.

Stop at s+h<=R+100. The initial phase gives V>=n+D/2-O(1).
Above cutoff and on crossing it, each contributing Y has

    h < q(Y) < 3h+s.

Indeed the center s/3+1.3h has both margins at least .3(s+h),
the offset is at most (R+10)/30, and a step drops s+h by at most
ten. Every integer in the interval lifts by distributing extra
defects over slots and positive triples. There are multiple lifts
above cutoff, by slot choices if h=0 and otherwise by taking at
least one triple of weight one or two. If scored entry is already
below cutoff it is feasible by construction.

Hold the exterior fixed outside the bounded set of selected old
bits. Calculate j before counting their defects. The parent sum
on this fiber after removing the common prefactor is the coefficient
at j of K(z) times the polynomial summing x^a over allowed old
words of weight a. K(z) includes translation. If f slots and r
deferred triples disappear (signed) and a defects are now counted
locally including new reservations, the child index becomes
j-30a+10f+39r. Thus the contribution including elapsed time and
booking change is the coefficient at j of K(z) times

    2^(1+b_child-b) x^a / (w^f T^r).

A newly booked pair contributes 2xw apart from the test. A label
removed for rebooking no longer contributes an exterior defect.
Shortening its old clauses is essential here.

Take A to be the average of these child sums with miss boosts,
and B the parent sum times the claimed gain factor in ordinary
units (two raised to the bit gain). Both have nonnegative
coefficients before taking their difference. The local comparisons
give A>=B for every z>0. Only finitely many such polynomials occur.
The selected old bits number at most four. Extra padding is fixed
on the fiber, so contributes only a binary hit flag. Exterior-only
tests just partition the mass and need no comparison.

Section 2 and summation over fibers now give the gain in V less
the chosen miss cost and O(m^-2) per step. Positive mass persists.
Multiple lifts and finite height force the stop. At stop at least
C/(2^s 4^(mu h)) distinct exterior words lift. Binary counting
and b<=s yield H>=V-O(m).

## 5. Cancellation

An O step changes j by -9 and multiplies the prefactor including
time by 4^.3. An F step changes j by +9 and multiplies it by
4^(-.3), since the virtual slot replaces the tested fresh slot.
Neither changes the exterior words. Booked resolutions preserve
both quantities, and fixed responses can only increase the
prefactor. Thus every balanced interval of a run has nonnegative
net gain exactly. Repeatedly erase adjacent opposite letters in
the O,F word, ignoring neutral steps. Erasures are disjoint or
nested intervals, so use only the outermost balanced intervals.
The unmatched F count is exactly F* as stated. Summing over the
remaining steps costs O(n/m^2) in multiplier error. Together with
O(m) at stop this proves section 1.

Run python -B -m unittest test_finite_kernel test_triple_slots
test_gaussian_slots on one line. These certify local arithmetic.
The common multiplier and path argument require mathematical review.
