# Earning credit when a pool is tested

Unreviewed AI-assisted research draft. This changes the point at
which we pay for some of the remaining contacts in [Five Pool](FIVE_POOL.md).
It does not give a zero-cost response to an arbitrary pre-existing
six-set. It gives a count inequality and a sharp local optimization
for tests creating new constraints. The asymptotic problem is open.

## 1. Results

Use the Five Pool table throughout. Write e=.061348 for its uniform
allowance on a two-edge path endpoint tested with one assigned
partner. The following are alternative moves in the entropy comparison.
A helper is a free position outside the whole test. The selected
positions and helpers are all assigned by the move, including on a
miss. Numbers of helpers here are sufficient, not a requirement
on the original testing algorithm.

* Any query containing seven free labels can earn .43842 tests,
  more than 7e. Answer positive on those seven, ignoring all other
  positions. In particular the size of the actual query is unbounded.
* Six free labels suffice for 6e with three helpers if every other
  queried position is assigned. Free extras can first be assigned.
  The credit here is per positive answer, with zero charged to a
  negative answer. With four helpers the same credit works even
  with arbitrary pending extras, using only a private hit.
* No helpers are needed for 6e if the six queried positions have
  no active clauses, their average defective probability is at
  least .206, and any extras are assigned. Arbitrary correlations
  with the exterior are allowed.
* There is also a private hit on five free labels with thirteen
  helpers earning 5e. This is a less economical use of free labels.

These moves can be used selectively. In particular they are not
instructions to consume all available free positions. The proof
allows unrestricted reuse of the resulting assigned data under the
usual logical and entropy rules. The earned credit can be counted
only once.

## 2. Exact test with assigned padding

Select k queried positions and j outside helpers, n=k+j. In this
section the n selected positions have no active clauses. Assign
free ones first at p=(3-sqrt(5))/4. Given the public past, let a
be the expected fraction defective among the n, before looking
at the rest X of the private list. All remaining queried positions
are assigned, so their OR is determined by X. The n old bits may be
dependent. Write h for binary entropy and D(a||x) for binary relative
entropy, in bits. Their conditional entropy given X is at most n h(a)
by subadditivity and concavity.

The following optimization is for 0<a<1, na>1 and (1-a)^k<1/2.
For 0<x<1 define

    u = (1-x)^k,                  L = 1 + n D(a||x),
    m(x) = L + log u,             b(x) = L + log(1-u),
    w(x) = j x + k x/(1-u).

Let s be the unique root of m on (0,a), and t the unique root of
w(t)=na. Indeed m decreases from infinity to a negative value
there. The quantity w is the mean under independent x-bits
conditioned on a hit among the first k. It increases strictly
from 1 to n by the variance identity, with w(a)>na. The minimum
of b is at t since its derivative in log odds is w(x)-na.

**Claim.** A credit per positive answer of

    C = b(max(s,t))

is attainable with nonnegative expected net payment after deducting
that credit. This statement is local at the public history. For
independent Bernoulli(a) input with no extras, this is the best
such credit among full assignment moves spending one test with
just its OR answer, preserving mean weight, with no projections,
successor components or outside changes.

To prove sufficiency use the entropy separation argument of
[Reopening](REOPEN.md), section 3. Here is the specialization.
Replace the n bits, leaving X in place. Match output mean na,
so linear weight prices cancel. After subtracting C on hits the
needed inequality is

    1 + H(new bits | X,answer) - I(X;answer)
      - H(old bits | X) - C Pr(hit) >= 0.

For any multiplier lambda=log(x/(1-x)), add lambda times output
weight minus its target in expectation. Use reference probability
r on a positive answer. In each X fiber sum the tilted word
masses with factors r 2^(-C) for hits and 1-r for misses.
Normalize to choose words and answers. The log-sum identity
and the bound by n h(a) give the following lower bounds on the
exponential of the optimized perturbed score, before averaging
logs over X.

    Extras all good:   2^L [ r 2^(-C)(1-u) + (1-r)u ]
    Extras hit:        2^L r 2^(-C).

Indeed the averaged divergence of the answer kernels to the
reference law dominates I(X;answer). The common factor follows
from log(1+2^lambda)-a lambda-h(a)=D(a||x). A choice paying in
both fibers for each x suffices by concavity and separation.
The target is feasible by keeping the old bits and reporting
their OR with the padding. No assumption is made that the reference
probabilities are the final answer probabilities.

For x>=s take r=1. The first ratio pays since b(x)>=C and the
second is larger. For x<=s take r=2^C/(1+2^C). Both ratios are
2^L/(1+2^C). Since D decreases up to a it suffices to check s.
There 2^L=1/u and C<=b(s)=log((1-u)/u), as required.

For sharpness take no extras and product input. At x=max(s,t)
we have m(x)<=0 and b(x)=C. For any policy with positive hit
probability, the conditional entropy upper bound on each answer
from the same tilted word sums gives net score at most

    Pr(miss) m(x) + Pr(hit) (b(x)-C')

for a proposed credit C'. The multiplier term vanishes by mean
matching. For m(x)<=0 here, use x in [s,a]. A hit has positive
probability because na>j for the numerical rows below. More
generally, if na<=j then a policy taking only misses could match
the mean, but m(x)<0 at some x (take a), so it could not pay.
This proves the stated optimum.

When t<=s the value C equals log((1-u)/u) at s. With no extras
one can see the optimal policy directly. Mix the tilted miss
and hit laws at s, of means j s and w(s), to reach na. Each
answer has zero net perturbed score.

## 3. Private hits and constrained labels

For a positive answer guaranteed by the selected k alone, ignore
all extras, including other pending components. The exact optimum
for the same unrestricted product input and full assignment is
b(t). Draw the independent t-law conditioned on hitting the
selected k. Its mean is na and its entropy attains the log-sum
bound. This works for arbitrary old correlations on the unrestricted
block because the old conditional entropy was only upper bounded.

Both guarantees at a baseline a continue to hold for larger
input averages A. For x<=a use D(A||x)>=D(a||x). For x>=a
use the positive answer alone, with 1+log(1-u) at least b(a)
computed at the baseline. If A=1 simply keep the bits and hit.

For the private rule only, even old clauses on the k are allowed
as follows. Helpers must be unrestricted. In each fiber given X
either all k good are possible, in which case the whole cube is
allowed by monotonicity, or the k already guarantee a hit. In
the latter fibers keep all old values, earning one. Apply the
private rule on the former fibers together if their conditional
average over the n labels meets the baseline. If none exist the
condition is vacuous. Both groups give the identical public
restriction, a hit on the selected subset, so no group indicator
is disclosed. The old clauses are preserved and weight is matched
separately in each group. The unconditional average alone is not
the hypothesis in this constrained version.

## 4. Bounds and accounting

At a=p the following lower bounds are within .00001 of the
exact optimum in section 2. In each row t<s.

| k | j | Credit per hit |
|---:|---:|---:|
| 4 | 0 | .03479 |
| 5 | 0 | .14766 |
| 6 | 0 | .29154 |
| 6 | 1 | .32025 |
| 6 | 2 | .34616 |
| 6 | 3 | .36976 |
| 7 | 0 | .44657 |

For k=6, j=0,1,2 respectively, average probabilities .206,
.200,.195 also suffice for 6e. For k=5, j=0, .229 suffices
for 5e. The verifier picks an x below a with m(x)>0,
w(x)>na and log((1-u)/u)>ke. Thus t<x<s and the result follows.

For private hits at p the corresponding optima are in the
following intervals of width .00001 starting at the given values.

| k | j | Credit |
|---:|---:|---:|
| 5 | 12 | .30113 |
| 5 | 13 | .30679 |
| 6 | 3 | .36787 |
| 6 | 4 | .39129 |
| 7 | 0 | .43842 |

In particular 6e=.368088 falls strictly between the two private
six-label rows. More helpers cannot lower the optimum since
unused ones may keep their independent law. Thus the three
versus four helper thresholds are sharp for these two local
menus at product input p. They concern the target 6e, without
asserting that every history requires this much future credit.

For a concrete amortized form, let B be the sum of credits on
positive answers of these selected moves. Let R count uses of
the general e allowance and let D be all other discharge costs.
In the Pending section 1 bound with the Reopening error, replace
the expected discharge term by

    E[D + e R - B].

This follows by summing the conditional entropy inequalities
with the same feedback rule. It does not promise a gain on
each realized branch. For example, if using just the moves in
section 1, mark the k queried labels at a credited hit. One
can cancel one later e charge per mark, deleting a mark when
used. Repeated visits beyond that need another source of credit.
Unused marks need not be counted. This is a pathwise comparison
of the accounting terms inside the expectation. The moves spend
one depth unit, change at most 18 block positions in the listed
applications and leave no new pending components. The bounded
increments, 300 buffer and O(n^(2/3)) error remain sufficient.
No bound on R in terms of B has been proved for arbitrary trees.

Run python -B -m unittest test_pool_reserve test_five_pool.
The verifier brackets roots by rational arithmetic and the
directed logs of test_pending. For the numerical certificates
only, p is replaced by the earlier proxy within 1e-19. All
evaluated log arguments are rational. The log truncation error
is below 2^-43 per call and the p dependence in D has derivative
log(p(1-x)/(x(1-p))). On the tested root brackets its absolute
value is below 6. The guards on scores exceed 1e-10 and the
private mean comparisons retain 1e-14. Small direct enumerations
also check the two answer fibers. These tests do not verify the
global comparison independently.
