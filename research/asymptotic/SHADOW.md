# Reducing the unrestricted terminal loss to literal pairs

Unreviewed AI-assisted draft. Use [Compensation](COMPENSATION.md)
and its prefix dependencies. This variant keeps a product law
conditioned on positive clauses in a second calculation that
ignores the total count. It handles the bias introduced by
returning to the fixed total. The asymptotic problem remains open.

## 1. Result

Use the same mean mu and constants p,q,r,s,t0,lambda as there.
The comparison starts with I unassigned positive triples.
All other live slots, including free ones, start assigned.
Drop publicly fixed goods from each test and skip forced answers.

A one-position observation tests one member of one unassigned
triple and any pool of assigned positions. For each such step
let t be the probability of a pool miss in the auxiliary law
of section 2. Call the step narrow if it tests exactly **one**
assigned position and t>.665856. Call its count N and let W
count all other one-position observations. Write J for private
hits across two fresh triples and K for private hits on two
members of a triple. For the selected prefix and policy, a
saving tree must satisfy

    n-T + (3d-n+F)/2 + max(-D0,.001 D0) + S + .080 C_full
      + E[.00030 W + .12 J + .32 K + sum G(y)]
      <= lambda E[N] + O(sqrt(n)).                         (1)

Here .01717815<lambda<.01717816. As before the four counts
are for this comparison only. The extra sum runs over assigned-only
observations. For their auxiliary miss probabilities y use
G(y)=2 min(.04,(y-1/2)^2)/ln 2. In particular they need not be
counts along a path of the original tree. Only N now costs
anything. Every such test is an actual two-position query
after deletion of fixed goods, including when past queries
overlap arbitrarily. Its assigned member has auxiliary
defective probability between .184 and .334144. The narrower
quadratic estimate in section 3 can also be kept.

For I below a sufficiently large constant times sqrt(n),
use the earlier terminal bound with all losses absorbed by
the error and all four counts set to zero.

## 2. Auxiliary law

Begin with independent p-bits on the exterior conditioned on its
positive clauses, with the cycle restrictions of Zero cycles.
Keep any fixed bits as constants. Do not impose the exact total
on this law. The logical family used by the height comparison
still has that total. Queries are deterministic functions of
the public history on the full logical families. The auxiliary
calculation ignores the private cutoff, and can end with zero
increments if a public continuation is undefined. Use at most n
query steps. On histories reached before the real cutoff its
probabilities are available from the public history alone.

Throughout, conditional on that history, the auxiliary assigned
list has the law of independent bits of parameters at least
.184 conditioned on increasing constraints, together with
fixed bits. In particular any distinct k assigned positions
not fixed good simultaneously miss with probability at most
.816^k. Expose them successively. Given preceding zeros the
remaining event is still increasing, so the next conditional
probability of a one is at least its product parameter.

Assigned-only queries retain the observed answer. A hit adds
a positive clause and a miss fixes goods. Private hits use the
following public choices independent of earlier hidden data,
where x,b,c are the first triple and y,d,e the second.

* For J require x or y and both triples positive. Draw all six
  from product parameter .184 conditioned on these clauses,
  with either no further restriction or b fixed good.
* For K require x or b positive. Draw all three with the same
  product parameter conditioned on this clause, with either
  no further restriction or b,c fixed good.

In each case mix the two restrictions publicly to match the
original total mean of the participating triples. If several
rules apply, use a fixed public priority. These choices pay
the actual test even with extras and leave all newly involved
positions assigned. The verifier checks the stated gains.

For the remaining one-position tests let x be the tested
fresh member and R the assigned pool. Given a parameter z write

    C(z)=3-3z+z^2,    S(z)=1-1/C(z),
    U(z)=1+(2-S(z))z,    V(z)=3/C(z).

Choose z uniquely in [.184,.222] so that

    t U(z)+(1-t)V(z)=mu.

Both means have derivatives above 1.24, U-V=z(1-z)^2/C(z)>0,
and U(.184)<mu<V(.222). Use the reference rows of Compensation
with p replaced by z. If R misses choose a miss with probability
S(z), project the remaining pair and draw its spare with parameter
z. On the complementary hit fix x defective given this hidden
list and draw b,c independently with parameter z. If R hits,
the answer is a hit and use product z conditioned on positivity
of the triple. Do not publicly disclose whether R hit.

To verify the invariant on a public hit, the conditional mass
of each allowed new word given a fixed old list, including the
probability of the hit, is its z-product mass divided by z C(z).
Indeed 1-S(z)=1/C(z). This is the same factor whether R hit
or missed. The hit thus just adds the triple and the padded
positive clause to the product model. On a miss the old pool
is fixed good and the spare is independent. There is no
assigned-to-fresh clause left. This proves the invariant.

## 3. The local score

Use a public prediction of a miss with probability
b0=max(.2,t S(z)). Count the implied log prediction in
place of minus the answer entropy. Both predicted probabilities
are bounded away from zero. The auxiliary expected score for
the step is at least

    -lambda + .98 min(.04,(t-t0)^2).                       (2)

Here are details. Compare the new draws at each old list with
the original reference law at p in Compensation section 3.
The normalization of that law is Z and its prediction is r.
The average new weight is mu. Thus the score equals log2 Z
plus the expected log ratio of the new prediction to the old,
minus the averaged conditional relative entropy of the new
draw from the reference. The draw includes the answer.

Put d0=|t-t0|. By the derivative bound above and
U(p)-V(p)<.05075 we have |z-p|<.041 d0 for d0>0 and
equality of parameters at d0=0. All divergences below are
in bits. On a padding miss the conditional divergence is

    KL(S(z) || s) + (2-S(z)) KL(z || p),

using binary KL. This is at most 11(z-p)^2/ln 2 since
|S'|<.47, s(1-s)>.24, pq>.154 and S(z)>.58. On a
padding hit differentiate the divergence of the conditioned
positive triple at z from its law at p. The derivative is

    V'(z) log2 [z q / ((1-z)p)].

This follows by differentiating the exponential family in
its weight statistic. Since V'<1.40 and z(1-z)>.15,
integration gives the same upper bound.

For t S(z)>=.2 the prediction improvement is the binary
divergence from r. Since S(z) increases with t and S(p)=s,
the distance from r is at least s d0. Use the bound
2 s^2 d0^2/ln 2 and subtract the preceding divergence
cost. For t S(z)<.2 the improvement is affine in t S(z),
decreasing to KL(.2 || r) at .2. Use the lower bound
2(.27)^2/ln 2 and d0<=1 for the cost. These prove (2).

With no padding t=1. With at least two assigned positions
t<=.816^2=.665856. For t<=.665856 the right side of (2)
exceeds .00030 since t0>.79944. This leaves only N.
The proof uses the probability in the auxiliary law, not a
pointwise lower bound on actual marginal probabilities
after imposing a total.

## 4. Returning to a fixed total

The auxiliary process just described samples old data initially
and only appends to the hidden list afterward. Assume I exceeds
a sufficiently large constant times sqrt(n). The initial exterior
weight has variance O(n) by the bounded-degree estimate used in
[Layer](LAYER.md), before adding any new observations. Its
deviation from its mean has expected absolute value O(sqrt(n)).
The residual total on the fresh triples thus starts within
O(sqrt(n)) in expected absolute deviation from I mu.
Condition the initial draw on starting strictly inside the
cutoff of Pending, with distance for example 100 from either
endpoint. This event has probability at least 1/2 by Chebyshev
for the stated regime. Initial entropy loses at most O(sqrt(n)).
Indeed the negative log of each exterior probability before
conditioning is affine in weight. Conditional expectation
changes that linear statistic by O(sqrt(n)) and conditioning
adds the log of the event probability.

Now use exactly the auxiliary transition kernels, always
computing t in the unconditioned auxiliary process with no
private stop announcements. Stop on reaching the cutoff.
Up to stopping this is a coupling on the initial success event.
Every real history before cutoff is feasible as in Pending.
The projection on a miss is legal in the full family and only
the usual public restrictions are used. The auxiliary law can
continue after a real stop since it has no exact count to meet.

For precision, consider either of these bounded quantities X at
a one-position turn.

1. The original weight of the fresh triple.
2. Earned depth minus W_triple, plus negative log probability
   of the new encoding given the old list, plus log prediction
   of the actual answer. Here W_triple is the original debt.
   The encoding includes the answer or determines it given
   the old list.

At fixed public past the conditional expectation given old
data depends on those data only through L, the indicator of
a padding miss. Write this expectation as a0+a1 L, computing
the two possible rows even if one has probability zero.
All coefficients are uniformly bounded. The public auxiliary
mean is a0+a1 t. If M indicates an answer miss, then

    X - (a0+a1 t)
      = [X - (a0+a1 t) - a1 (M-t S(z))/S(z)]
        + a1 (M-t S(z))/S(z).

The bracket is a private martingale difference and the last
term a public one, both in the auxiliary calculation.
Use zero at other turns. For private choices the analogous
deviations from the public averages need only the private
martingale, omitting the independent coin entropy. The
expected maximum absolute partial sum of each martingale
is O(sqrt(n)) by the L2 maximal inequality. Thus the same
order bounds the expected absolute sum up to the private
cutoff, even after initial conditioning, at cost of a factor
at most two. This does not apply public optional stopping at
a time observable only to the private process.

For weight the result gives O(sqrt(n)) expected unassigned
triples at stop as in Pending. For score, given the public
and private past in the real process the transition laws
are unchanged. The negative log probabilities therefore have
the required expected conditional entropies. The answer
prediction is valid for any true answer law by cross entropy.
The public restriction on a private turn is chosen independently
of old data. For assigned-only turns use one plus the log of the predicted
answer probability, predicting a miss with probability y clipped
to [.3,.7]. This is a bounded score. Its auxiliary conditional
expectation given the public past is at least G(y), by binary
divergence inside the interval and affine extrapolation as
above outside. Its deviation is a public martingale difference,
so the same maximal inequality applies. In the real process
this score is valid by cross entropy since the answer is a
function of assigned bits. The stop decisions
cost at most O(log n) in total, and distinct surviving assigned
lists have distinct completions. Thus replacing the real
expected scores by the auxiliary public scores along the
stopped histories costs O(sqrt(n)). This proves (1).

## 5. Verification

Run python -B -m unittest test_shadow test_compensation.
The tests use rational arithmetic for the derivative bounds,
private gains, and a small example of overlapping old clauses
with exhaustive padding masks. The general invariant and
the two-filtration comparison are arguments above. No bound
on the number of narrow singleton contacts follows here.
