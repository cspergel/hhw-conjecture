# Three distinct contacts can retain the entire opening loss

Unreviewed AI-assisted research draft. This is a sharp local
obstruction in a mean-constrained entropy comparison. Even
the full three-contact sequence can be as hard as the first
contact alone. The result is **not** an upper bound on actual
tree height. The asymptotic conjecture remains open.

## 1. Local game and result

Take a fresh positive triple x,b,c with target mu in (1,3).
Put p=(3-sqrt(5))/4, q=1-p and W=-mu log2 p-(3-mu) log2 q-1.
The assigned exterior has arbitrary positive clauses and
any supported input law. Use distinct exterior items Y,T,U0,U1.
Query x OR Y. Stop on a miss. On a hit ask b OR T and then
c OR U0 after a second miss, or c OR U1 after a second hit.
One may also stop at a hit prefix or after the second miss.

At the chosen endpoint permit any sequence of standard
[star projections](STAR_LIFT.md), **including exterior items**.
Here standard means removing supersets and replacing incident
clauses by the pairwise unions of their remainders. Delete
fixed goods, retain forced ones as singleton clauses, and
do not project a forced item. This includes pendant moves.
Each projection books one defective and one depth. Allow
the formal projection even without a count-feasibility check,
as this is a mean game. Do not add new clauses as preparation
for a projection or use the alternative choice of cores.
All remaining items must be assigned. The output law on
paths, projection sequences and words is otherwise arbitrary,
with the whole assigned exterior available for redraw.
Choices of path and projections are public.

Match the mean output weight including bookings to the input
exterior mean plus mu. Score the expected depth including
bookings plus entropy of the final word conditional on the
public transcript, minus input entropy and W. Allow independent
public mixtures of strategies. Take the best score and then
the infimum over exterior systems and input laws.

* At mu=1/2+4p, as in Two originals, the value in bits lies
  between **-.017277376 and -.017277375**.
* Even optimizing mu, the best value lies between
  **-.017178152 and -.017178151**. This is the opening
  loss in [Compensation](COMPENSATION.md). Equality is
  attained in the value as a function of mu.

The following proof gives the exact formulas. In particular
the finite trees used below need not attain the infimum.
There is no claim the specific incoming laws can arise from
a global policy without earlier gains.

## 2. Matching opening bound

Use positive odds z, and put

    M=1+z, V=M^2, L=M+1, U=V+L, T0=2^W z^(mu-1).
    F(z)=4 M U / [(2M+L) T0].

The cell values above are log2 F at specified odds. As in
[Two-test limit](TWO_TEST_LIMIT.md), weight a word by z per
defective, including bookings. Multiply each output by two
per depth unit. Cancel one z from the triple on both sides,
using T0 for the incoming triple. A public reference
distribution on transcripts averages the resulting weights.

Project the remaining pair on an initial miss. On the hit
assign the triple, taking any further prescribed tests with
equal predictions and no projections. With reference hit
probability r=2M/(2M+L), the reference-weighted output sums
after cancelling the exterior factors and the common z are

    2r U  at Y defective,    2r V + 4(1-r) M  at Y good.

Both equal F(z) T0. Later fair predictions cancel their
depth factors on every word. At multiplier log2 z, normalize
these output masses at each old exterior. The expected score
plus multiplier times mean weight change is at least log2 F,
by log-sum and the cross-entropy inequality for the reference
transcript. Taking the compact convex hull with independent
public choices gives at least inf log2 F at zero mean change
by separation as in Public mean. This lower bound needs no
change of the assigned exterior.

The logarithmic derivative of F with respect to z has sign
given by

    d(z)-(mu-1),   d(z)=z/M+z(2M+1)/U-3z/(4+3z).

The function d increases strictly from zero to two. Indeed
the first term minus the third is z/[(1+z)(4+3z)], with
derivative (4-3z^2)/[(1+z)^2(4+3z)^2]. The middle derivative
is (9+12z+3z^2)/U^2. Their sum is positive by expansion.
For mu=1/2+4p the root is in (.24191883570,.24191883571).
For mu=1+d(p/q) the root is p/q. At p/q the input T0=4
for every mu, so the upper construction there will prove
optimality over mu.

## 3. Balancing the actual tests

Use either root z above. At the limiting odds below attach
the four exterior items independently, writing y,t,u,v for
their defective-to-good mass ratios, including their own z.
Define

    y=(2M-V)/U,     t=y L/M,     H=M+y L,
    K=z(1+y)(1+t)+y(1+t)+t(1+y),
    u=2(1+y)/H-1,   v=2K/H-1.

On the first hit the unnormalized divided mass is V+y U=2M.
The first miss with projection gives 2M as well. The later
tests split the hit mass exactly in half before further
projections. Indeed after accounting for T the second miss
has mass H, precisely M(1+t). After this miss, imposing
c good leaves mass 1+y. After a second hit, imposing c good
leaves mass K from x,b both defective or just one defective.
The two last pad ratios enforce the asserted halves. Thus
with no projection after the first hit, every allowed stopping
path there gives normalized ratio F(z), as does projecting
one endpoint after the first miss.

Give the whole exterior the input law proportional to z to
the weight on its feasible words. For any public transcript,
the log of its depth-adjusted output mass bounds conditional
word entropy plus depth plus log2 z times conditional weight.
The input log-sum is exact. Consequently at matching mean,
even the best strategy cannot exceed log2 of the **largest**
normalized transcript ratio. This remains true with private
dependence between the outputs and arbitrary public mixing.
It remains to realize the odds and control all the extra
projections.

## 4. Trees with resistant branches

For each required pad ratio w in {y,t,u,v}, attach the
pad by a positive pair to a root. The root has n child
centers each with k private leaves, again using positive
pairs. Use independent trees with their own n. Once the
root edges are removed a branch has mass Z=z M^k+z^k,
and its center is defective with probability

    a=z/(z+(z/M)^k).

Let P=a^n. The pad-good mass after dividing out the branch
normalizations Z is z, from a defective root. At pad
defective the corresponding mass is z(z+P). Thus the ratio
is z+P. We have 0<w-z<1. Choose n nearest to log(w-z)/log a.
As k increases, P tends to w-z, giving the required odds.

First exclude sequences projecting any child center. The
following estimates divide out Z on each branch and can
ignore all cross-branch requirements when giving upper
bounds.

* If the center is projected, any two surviving private
  leaves have a positive pair. Indeed on projection of
  the center their incident edges are still present, since
  no other label has used those leaves. The resulting pair
  persists. No new singleton can arise by the pairwise
  union rule with nonempty remainders from an antichain.
  Forced roots on pad misses are removed with their
  satisfied constraints. With j leaves also projected the
  ratio is at most

      (2z)^(1+j) z^(k-j) (1+(k-j)/z) / Z
        <= 2(1+k/z) (2z/M)^k.

  This tends to zero uniformly in j.
* If only j>=1 leaves are projected the ratio is at most

      (2z)^j (z M^(k-j)+z^(k-j)) / Z
        <= (2z/M)^j + (2z/M)^k / z.

  This is below one for all sufficiently large k. Without
  deletions the unconstrained branch ratio is one.

The remaining three triple labels, four pads and four roots
contribute a bounded factor independent of k. The normalized
input mass is bounded away from zero, for instance by fixing
all roots defective. Thus the entire output ratio for any
sequence deleting even one center tends uniformly to zero.
The estimate is on a maximum, so there is no multiplicity
factor from the number of possible sequences.

If no center is deleted, leaf projections can simply be
omitted in maximizing the mass, for sufficiently large k.
No such projection changes any other clause. Holding all
other positions fixed outside that branch, its center is
forced defective or optional, since external clauses are
positive. The optional comparison is the second estimate
above and the forced ratio is (2z/M)^j. So each deletion
choice can be dropped even with the remaining constraints.

## 5. A finite check of the remaining projections

Only the triple labels, pads and roots can now be projected.
For a fixed choice of branch words at one root, if some
child centers are good, keep just one corresponding pair
with the root and drop the other root-child edges. If all
are defective, drop all those edges. This is an upper bound
even if the root is projected. To see this, change the
other child values to defective **for evaluating clauses
only**, keeping their original weights. This can only
increase the indicator of any final positive formula. Setting
an unprojected variable true commutes with the sequence of
projections on the remaining variables. Clauses containing
it and unions involving them disappear. No such clause
could have deleted a clause avoiding it by subsumption.
The surviving representative is a frozen flag, never
itself projected. Thus one flag of mass P at one, 1-P at
zero, suffices per root. The inequality is an equality
without projections.

An unused pad and root have mass z(1+z+P) before deleting
either. In the flag relaxation projecting one gives
2z(z+P), and projecting both at most 4z^2. Neither improves
the mass at the specified limits. A queried pad fixed good
forces its root defective and leaves nothing to project
there. Independent components have multiplicative masses
and no projection joins them.

Run python -B -m unittest test_three_contact_limit. The
verifier labels the three tested positions with bits 0..2,
the used pads in order with bits 3..5, roots with bits
6..8 and flags with bits 9..11. For each stopping string
it recursively takes every standard projection on every
remaining eligible bit below 9, merging identical states.
It sums the residual word masses with rational enclosures.
After dividing out the exterior and one common z, but
before dividing by T0, every case except the balancing
equalities is below 3.85, while 4M/(1+y)>3.94. Unused
components were bounded separately. All these finite
sums are continuous in the flag probabilities. This
proves the limiting upper bound, including arbitrary
sequences of the stated exterior projections. The checks
also enclose both log scores and the slope root.

## 6. Interleaving copies

For any fixed number m of disjoint copies with independent
input exteriors the limiting upper bound is m log2 F(z).
Prescribe the same within-copy order and allow adaptive
interleaving, with the first test made in every copy and
projections only after stopping the respective copy. An
individual transcript still factors into one allowed path
per copy, including the depth factors. A single matched
total mean suffices because the multiplier is the same.
The one-copy lower policy can be used independently for
the matching guarantee. This leaves open gains from tests
crossing copies, from controlling how such exterior clauses
are formed, and from keeping further obligations after
the last contact. Nothing here asserts that an optimal
tree uses this pattern.
