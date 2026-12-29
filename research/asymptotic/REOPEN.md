# Reopening assigned positions in a mixed test

Unreviewed AI-assisted research draft. This is a revision of
[Mixed paths](MIXED_PATHS.md) and [Path crossings](PATH_CROSSINGS.md)
using the height comparison of [Pending](PENDING.md). It gives a
local reduction, not a proof of the asymptotic conjecture.

## 1. Result

An assigned label is a position in the private list used in the
entropy bound. Its value is not a public restriction. A free label
is unassigned and has no active clause. A pending path P_m has m
positive edges, 2 <= m <= 27, and no clauses to the exterior.
Remove publicly fixed labels and skip forced tests. Use the table
change in section 2 throughout.

Consider an endpoint with assigned padding. The padding can have
arbitrary correlations and positive clauses with other assigned
labels. The following are paid moves.

* For m >= 8, a single assigned partner suffices, even with
  arbitrary extras in the query.
* For every length, two assigned partners suffice, even with
  arbitrary extras. A free label can be assigned first at its
  normal parameter.
* For m=3,5,7 the exact query consisting of the endpoint and one
  assigned partner also pays.
* For m=2,4,6 that exact query pays if the assigned partner has
  no active clause. More generally use the criterion below.

Let X denote the rest of the assigned list after removing the
partner. Given the public history, let f be the probability over X
that setting the partner good violates some old positive clause.
Ignore the total when checking this condition. The following bounds
are for an exact endpoint and one assigned partner.

| m | Paid for f at least | Uniform allowance | Previous uniform allowance |
|---|---:|---:|---:|
| 2 | .205 | .081 | .118 |
| 4 | .130 | .035 | .043 |
| 6 | .033 | .006 | .046 |

The new allowances are zero also at f=0 and for f <= .000001.
The earlier sufficient ranges based on the actual probability
that the padding misses still apply. That probability is distinct
from 1-f. An unforced partner can be defective. No bound on the
number of remaining charged observations is claimed.

Together with Mixed paths, this leaves only the three indicated
lengths for tests consisting of path labels and assigned labels.
The statement concerns the current inventory. An assignment
without a test permanently consumes pending positions and leaves
the query to be reconsidered. Arbitrary contacts with other
pending types are not all covered.

The same argument pays a query on a fresh positive triple member
with two assigned partners and any extras. An exact test on one
fresh member and one assigned partner without any active clause
pays as well. For arms A_1 through A_56, one side with three
assigned partners, or the remote end with two, suffices even with
extras. These are statements about the Pending inventory.

## 2. Price change and the count error

Change only H(P_3) from 3.285 to 3.287. The single-partner
calculation for P_3 without exterior constraints was short by
about .0015 in an exploratory calculation with the original table.
The new table has been checked from the start. In the inherited
Mixed paths tests allow .028 instead of .027 for the uniform
P_5 row and use a gain floor .060 instead of .061 for A_3 mask 6.
The new P_5 comparison in section 6 supersedes the former
allowance in the exact one-partner case.

The rule allowing repeated changes to the private list requires
a new fixed-count argument. In this draft the final error bound
is O(n^(2/3)). The logarithmic price checks alone do not justify
altering previously drawn bits.

Let D be the residual required weight after subtracting all
bookings, fixed defects, assigned weight and pending target means
(including free labels). Before each step include the stop decision
in the public history. We require the increment of D to have mean
zero given that history. In particular, if a block B is erased from
the private list, new consumed weight including any successor
means must average to the old pending target plus E[|B|] at that
history. The increment need not have conditional mean zero given
the private history. Old discarded values may be correlated for
many steps.

Here is a feedback rule. Pad to O(n) steps with zero increments
after stopping, and split steps into deterministic blocks of length
L=ceil(n^(1/3)). Each increment is bounded by an absolute constant
C. At the end of each block with sum Z, announce one randomized bit
whose encoding R in {-CL,CL} has conditional mean Z given the
whole private history up to that point. Use fresh randomness. This
announcement only informs the comparison. Do not impose it as a
logical restriction. Use the updated conditional law on later moves.

The reported R have conditional mean zero given the public history
at the beginning of each block, by iterated expectation. They are
public at block end. The errors Z-R have conditional mean zero
given the private history at block start. Thus each sum separately
has second moment O(n L) by martingale orthogonality. The triangle
inequality gives E|sum Z|=O(sqrt(n L)). The bits cost O(n/L) in
entropy altogether. A last report after identification can be
purely for analysis. This argument does not require the original
hidden errors to be adapted to the public filtration.

Every test-bearing move drops minimum height. An assignment
without a test consumes at least one unassigned position. At most
three assigned positions are reopened on a move, and only a move
spending depth can return any to pending status. There are O(n)
steps. Stop within 300 of either feasible endpoint of the
remaining inventory, using the original stop rule otherwise.
All local replacements have bounded size strictly below this
buffer, so they lift to the common exact total. In particular a
redraw of erased labels changes the required remaining weight by
at most their number in addition to the ordinary local changes.
The remaining inventory is a union of disjoint monotone components,
so its weights fill an interval. The positive distance of every
target from both endpoints gives O(n^(2/3)) expected remaining
positions at stop, as in Pending. The public stop sequence still
costs O(log(n+2)). This proves the claimed change in error under
the same initial discrepancy and prefix hypotheses.

## 3. An entropy comparison with an erased block

Use base-two logarithms. For clarity take p to be the fixed rational
proxy P in test_pending for all *local supporting calculations*,
q=1-p. In these calculations using the proxy for the linear log
prices instead of the original p changes a local score by less
than 1e-12. The targets themselves are the original targets. See
section 7 for the interval margins.

Take a pending input with v positions, target M, price H and
positive-clause family S. Remove j assigned positions B temporarily,
leaving the private list X. Given X=x let C_x be all words on B
consistent with the active assigned clauses, before imposing the
total. This is a nonempty increasing family. Public constraints
are kept even if we replace hidden values. In particular, a public
negative label cannot be reopened. Private reports from section 2
affect the law, not the logical constraints.

For real z>0 let

    Z_D(z) = sum over w in D of (p z)^|w| q^(size(D)-|w|),

where size means number of positions and |w| is weight. Define
a local mode by its public restriction, depth credit d (including
any projections), fixed defects and goods, assigned output words
and any kept pending component of target M' and price H'. Its
tilted mass K_o(x,z) is

    2^(d-H') (p z)^fixed_defects q^fixed_goods z^M'
              times Z of the allowed assigned output words.

Use 1 for the empty word factor. A mode impossible at x has mass
zero. Each mode must have the same public interpretation for all
x where it is used. In particular a private hit need only imply
the positive answer on the actual query.

A sufficient test for payment with allowance c is, for every z>0,
to exhibit reference probabilities r_o, independent of x, with

    H - M log z + E_X log( sum_o r_o K_o(X,z) / Z_C_X(z) ) >= -c.   (1)

The probabilities may depend on z. This is a support inequality.
The policy that finally matches the target need not use a single
tilt or the proposed reference probabilities.

Proof. Condition on the public past. Choose a public mode O using
a kernel given X, then sample its assigned output V privately.
The assigned entropy change conditional on public mode equals

    H(V | X,O) - I(X;O) - H(B | X).

This follows by retaining X in the new list and using the chain
rule. Include public answers in O. For each mode let L be the
realized fixed and assigned weight plus successor means. The target
is E L = M + E|B|. Write ell(w)=|w| log p+(size-|w|) log q.
The gain coordinate, before matching the target, is

    H + E[d-H'+ell(fixed and assigned output)-ell(B)]
        + H(V | X,O) - I(X;O) - H(B | X).

At the target this is precisely the expected height payment in
Pending, by cancellation of the linear terms. Add the multiplier
(log z)(E L - M - E|B|). For each x the entropy inequality
for the old word bounds E[ell(B)+|B| log z | x]+H(B | x) by
log Z_C_x(z). For the new words use the normalized tilted laws,
and choose mode probabilities proportional to r_o K_o(x,z).
The average relative entropy to r dominates I(X;O), with the
difference equal to the relative entropy of the mode marginal
to r. Substitution gives (1) as a lower bound on the maximum
of the perturbed gain.

The feasible joint conditional laws form a compact convex set.
The gain is concave and continuous in them, since the conditional
entropy term is concave and mutual information is convex in the
channel with fixed input law. The set of attainable mean and
lower gain pairs is therefore a closed convex hypograph. The
no-test full assignment permits the target mean by independently
sampling a feasible pending word of mean M and keeping the old
block law. If no policy reached the desired gain at that mean,
strict separation from the hypograph would give a multiplier
violating (1). A horizontal normal cannot separate because the
mean is feasible. This proves sufficiency. It also explains why
averaging pointwise strategies that silently reveal x would not
be valid.

## 4. From unconstrained positions to arbitrary positive clauses

Use just two modes. Assign the entire selected input and B at
zero depth, or assign both after requiring a positive answer
on the selected subset for one depth unit. In the latter mode
all j reopened positions participate. Let A=Z_S and let N count
the same tilted mass with all selected pending positions good.
Put F=q+p z. Then the mass ratios in (1) are respectively

    A,    2 (A - N Pr_z(B all good | C_x)).

If C_x contains the all-good word it is the full cube by
monotonicity. Otherwise the probability is zero. Thus the second
ratio is at least 2(A-N(q/F)^j), simultaneously for every x.
It is sufficient to prove

    H - M log z + log max(A,2(A-N(q/F)^j)) >= -c               (2)

for every z. We may choose the better mode in this supporting
calculation without reference to X.

Here is how to certify (2) by compact rational calculations.
Temporarily take j unconstrained assigned bits and any average
defective probability u in [0,1]. Their entropy is at most j h(u)
with h binary entropy. Use the two modes, plus the all-defective
word as a special case of a hit. Match mean M+ju. The needed
price in the Pending check is H+j KL(Bern(u)||Bern(p)), with
the allowance added if applicable. If this works at every u,
put u=p z/F and use the product law at that parameter for the
old bits. Its entropy bound is exact, and its tilted variational
value is j log F. The mean-matched witness also gives a lower
bound on the maximum perturbed gain. For these two modes with
no exterior restrictions the maximum is exactly the left side
of (2), by the log-sum identity separately in each mode. Thus
the continuum check implies (2). No distributional assumption
about the actual old labels has been made.

The verifier covers j=1 for P_8 through P_27 and j=2 for P_2
through P_7. It also covers j=2 for fresh triples and remote
arm ends and j=3 for arm sides. Take any indicated subset of
a larger test. For P_2 with j=1 the same procedure certifies
allowance .081. The zero-depth option can consume a pending
component while resampling old labels. It does not spend the
query in that case.

## 5. Exact pairs with an unforced partner

For one partner the fiber C_x is either the full cube or the
singleton defective word. If the latter has probability zero,
the partner can be made logically separate. For every old clause
containing it require the rest of that clause to hit. Every
supported X satisfies these restrictions, so they are valid
height restrictions without loss of assigned entropy. One must
not impose them merely because a partner has low marginal
defective probability.

Now erase the bit. Its entropy cost is at most h(u), where u
is its marginal defective probability. The ordinary full
two-answer menu can be used when there are no extra positions.
Match M+u as in section 4, now allowing projections and successor
components. This time there is no transfer by (2). The target
is matched directly. The verifier covers the six short paths
and also every single selected position on U, W, BOW, FORK or
LONG that did not already have a private singleton payment.
In the short-path cases there is gain at least .00009 after
errors.

For a fresh triple and u<=.49 use the tight extension of Pending.
A miss fixes two goods, reserves one defective by projection
and leaves a spare of mean p (here use the original irrational
parameter). A hit leaves A_1. The targets 1+p and 1.761 bracket
M+u since M=1/2+4p. Both options pay with the ordinary free
price, by a+2B=3 in the notation of Pending. The extra divergence
is nonnegative. The verifier covers [.49,1] by the full menu.

For the short paths, if 0<f<=.000001, disclose the forced flag
in the comparison at entropy cost h(f). On the forced event
fix the partner defective and spend the positive test without
touching the path. Keep X and count the fixed defective. On
the other event use the unforced calculation. The gain is at
least f+(1-f).00009-h(f)>0, since h(.000001)<.000022.

## 6. One constrained partner

For this section write A for the tilted path mass, N for its
part with a good endpoint, and F=q+p z as before. The forced
probability f is computed before any redraw. Put

    G = H + log A - M log z,    u = 1 - (N/A) q/F.

A no-test assignment gives G in (1). A private hit with full
assignment gives G+1+(1-f) log u. This proves the forced
thresholds of section 1 by the sign check below.

For the remaining calculation use also a public miss. On a miss
both tested positions are good. Fix the neighbor defective, then
keep P_(m-2), or contract the remaining isolated pair for m=3.
Let D be the resulting tilted mass on the path alone including
the extra projection credit but excluding the current test.
It is

    m=3    D = p q z (2 p z F),
    m>=4   D = p q z 2^(-H') z^M',

where the prime denotes P_(m-2). At a forced x the miss is
impossible. For an unforced x its mass ratio in (1) is 2 q D/F.
The hit is the full assigned hit of section 4. With reference
miss probability r=N/(N+D), the weighted ratios at forced and
unforced x coincide, since rD=(1-r)N. Both are 2(1-r)A.
In particular the following three lower bounds can be used
at every z, with no knowledge of f.

    G,    G+1-log(1+N/D),    G+1+log u.

The reference probabilities belong to the separation argument.
They are not proposed as the actual public frequencies of the
mean-matched law. On the public miss the old partner is now
good, all its clauses are satisfied by X, and the shorter path
is isolated. On the public hit all path labels and the partner
are assigned. There is no projection conditional on a private
fact.

The verifier uses the first bound up to the left split, the
second between the splits, and the third thereafter.

| m | Left z | Right z | Allowance |
|---|---:|---:|---:|
| 3 | .600 | .840 | 0 |
| 4 | .950 | 1.160 | .035 |
| 5 | .800 | 1.000 | 0 |
| 6 | .950 | 1.085 | .006 |
| 7 | .900 | 1.000 | 0 |

## 7. Finite proof and checks

Run python -B -m unittest test_reopen test_mixed_paths test_path_crossings.
The following details specify what is certified.

* For (2) and section 5, subdivide [0,1]. Replace the binary
  divergence by its tangent at the interval midpoint v, namely
  u log(v/p)+(1-u) log((1-v)/q). At both endpoints find two
  options with strict bracketing and positive cross product as
  in Pending. Interpolating the public mixtures between endpoints
  suffices because the target and tangent are affine. The
  full-assignment and hit mass counts in (2) include no hidden
  projection or pending successor. In the general menu an
  all-defective option simply fixes all selected inputs on a hit.
* For the left range G is convex in log z, with derivative
  equal to the tilted mean minus M. This is negative through
  the split by the checked endpoint. On the right differentiate
  G+1+(1-f) log u in log z, with f either the specified threshold
  or zero. In odds y=p z/q the nonconstant log terms have
  coefficients f, 1-f and -(1-f) on the path polynomial, the
  positive enlarged polynomial and 1+y, followed by -M log y.
  Multiply the derivative by the positive product of denominators.
  Every coefficient after shifting the origin to the right split
  is nonnegative. The checks also verify the values at the splits.
  For the forced-only test the common left and right splits for
  m=2,4,6 are .9446, .9136, .9949 respectively.
* For the middle range use intervals of width .001. G is
  decreasing there. Write e=log(N/D). For m>=4 this is convex
  in log z since only an affine term is subtracted from the
  log of the shorter path mass. For m=3 the ratio is
  (2q+p z)/(2F), decreasing. Thus e is bounded above by its
  larger endpoint value. For any upper bound b on e use
  log(1+2^e)<=1+b/2+b^2/8, by monotonicity and the second
  derivative bound ln(2)/4. The remaining margin after the
  stated allowances exceeds .00001 in the rational checks.
* Price and target proxies, directed logarithms and bracketing
  use the error estimates in Pending. No interval for z is
  truncated at a finite large value. The variable z ranges over
  all positive reals for the rational-proxy price calculation,
  with actual target means in the support inequality. The
  irrational target adjustments in the interval tests are made
  by rebracketing before passing to the support inequality,
  never by bounding an unbounded multiplier times a proxy error.
  Section 6 uses only rational path targets. The resulting
  local laws keep their means when the true linear log prices
  replace the proxy. The margins cover that final bounded change.
* The verifier also reruns the inherited path checks with the
  revised P_3 price. These calculations do not formalize the
  entropy, separation, stopping or earlier prefix arguments.

An open problem even within this reduction is a lone endpoint of
P_2, P_4 or P_6 with one partially constrained assigned partner.
The table bounds the per-observation loss. It supplies no reason
why such observations must be rare.
