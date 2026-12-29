# Four groups suffice when the mean is balanced across hidden lists

Unreviewed AI-assisted research draft. This strengthens
[Group width](GROUP_WIDTH.md) by changing how the exact count
is handled. Use the inventory of [Hidden triples](HIDDEN_TRIPLES.md).
The asymptotic conjecture remains open.

## Result

Every test touching at least four unfinished groups can pay
its full step with arbitrary assigned padding and arbitrary
correlations. The following gains are available.

| Distinct groups contacted | Guaranteed gain |
|---|---|
| 4 | .001 |
| 5 | .050 |
| At least 6 | .110 |

At the start of such a query replace the entire operation
of Hidden triples by this rule. Include the gain on the
left of its necessary inequality in expectation and omit
the test from the other counts. Use O(n^(2/3)) in place
of the terminal O(sqrt(n)) error. No losses are charged
during this operation. In particular a silent split leading
to the two-label exception now needs a query of width two
or three. A later charge on the pair also needs width
at most three. Width counts groups, not labels.

Section 5 of Group width rules out even seven for a policy
matching the expected target separately at each hidden list.
Here we match only in expectation given the public history.
No assigned label is erased.

## The one-step comparison

Fix the public past including the current continuation
decision. Fix an ordering of the contacted groups and one
tested member in each. Select the first g groups. Use the
profiles i,j,k,f and polynomials C,N in Group width section 2.
In particular N vanishes if any selection is forced.
Assign the selected groups in full. Other groups stay as
they were. Inactive unselected free companions within the
assigned groups are drawn independently at p.

For pi=1 require a hit among the selected bits. For pi<1
select every contacted group, assign its word, and report
the actual answer. The assigned padding is always retained.
As in Group width section 4, for pi >= 1/2 the expected
log probability under prediction pi of the selected OR
is a lower bound for minus the entropy of the actual answer.
Here and below this entropy bound averages over the hidden
lists. It accounts for information about the old list as
well as the new assignment.

Take as score the unit of depth plus the conditional entropy
of the new word given the old list, minus the debt removed,
plus this expected log prediction. In the private hit mode
the last term is zero. Let delta be expected weight assigned
minus target removed. At every z>0 consider

    score + delta log(p z/q).

All logs are base two. At this multiplier use a single public
choice of g and pi but allow the word distribution to depend
on the old list. Write m=i mu+j(1+p)+k p, n'=3i+2j+k.
For each profile put

    D = pi (C-N) + (1-pi) N,
    Z = sum_a D[a] p^a q^(n'-a) z^a.

Then the maximum of the modified score for that list is

    1 + log Z - m log z + i - j log(2p).

This follows by assigning words proportionally to their
individual tilted weights including the prediction factor.
The entropy variational identity is exact for the surrogate
score. Forced bits and independent unselected free bits cancel.

Use the following rows according to actual width and multiplier.
The last column bounds the modified score from below for
every profile simultaneously.

| Width | z range | g | pi | Lower bound |
|---|---|---|---|---|
| 4 | (0,.72] | 4 | .68 | .005 |
| 4 | [.72,.80] | 4 | .72 | .001 |
| 4 | [.80,infinity) | 4 | 1 | .018 |
| 5 | (0,1] | 5 | .87 | .050 |
| At least 6 | (0,1] | 6 | 1 | .110 |
| At least 5 | [1,infinity) | 4 | 1 | .190 |

To pass from this table to zero mean discrepancy, take the
compact convex hull of attainable (delta,score) for the
given public posterior and the applicable public choices
of g and pi. Ignore the z ranges when forming the hull.
A convex combination uses a public coin independent of the
old list, so it costs no information. The table gives a
support bound in every direction (log(p z/q),1) after
averaging over lists. The hull intersects the vertical ray
at delta=0 from the claimed gain upwards. Otherwise strict
separation gives a violating direction with nonnegative
second coordinate. If that coordinate is zero, perturb it
slightly upwards using compactness and rescale. This proves
the one-step assertion. The rule needs no public report of
the profile or the weight. Public choices made only for
the comparison do not change the tree being bounded.

## Exact count and checks

Use the block reports of [Reopening](REOPEN.md) section 2.
The discrepancy is residual weight less target, using the
actual hidden group states. Its increments are bounded since
at most 18 positions change here, and have mean zero given
the public history. Use the 100-position stop buffer of
Group width. Each choice still lifts before stop since the
remaining feasible weights form an interval for each list.
No private group status changes on a group left untouched.
All records are still determined by the assigned list and
public history.

For clarity, pad with zero increments after stop and divide
the O(n) steps into blocks of length L=ceil(n^(1/3)).
For block sum X announce a random sign times CL with mean
X given the private history at block end, C bounding one
increment. The reports are martingale differences for the
public history at block ends by iterated expectation. The
differences of reports and true sums are martingale
differences for the private history. Each sum has second
moment O(nL), hence the expected absolute total drift is
O(n^(2/3)). The reports cost O(n/L) bits and the stop index
costs O(log(n+2)). These are entropy charges only. Recompute
the posterior after every report. Hidden triples section 6
now bounds the residual debt and completes the comparison.

Run python -B -m unittest test_public_mean test_eight_groups
test_group_width test_hidden_triples on one line. The first
test certifies whole intervals, including the two tails.
At a finite endpoint the tilted law gives a supporting line
in log z with slope equal to excess weight. If this lower
bound increases into the interval the endpoint suffices.
Otherwise two rational tilts bracketing zero slope give
a constant lower bound by interpolation. An all-forced
profile has constant score. Use the arithmetic tolerances
of Group width section 7. Nonzero slope signs have slack
above 10^-8 and every reported floor has slack above 10^-6.
The arithmetic does not verify the tree transfer or control
the remaining smaller queries.

## Why three groups are different

The cutoff four is sharp for the following local rules,
even after the mean relaxation. Take the example of Group
width section 6, changing the probability of y=1 to exactly
1/10. There are three triples, all active when y=1 and
otherwise each with first member forced. Test the second
members together. As in section 5 of that draft, allow
a public mode assigning any nonempty subset of whole
groups and guaranteeing a hit among those assigned, a miss
assigning all groups, or a silent assignment of a nonempty
subset. The old y is retained, and unassigned groups are
unchanged. Arbitrary dependence on y and correlation within
the newly assigned word are allowed. Require only aggregate
target matching.

Use the upper bound of Group width section 5 with the SAME
z=1 for both cases. This is valid because the expected
weight discrepancy vanishes overall, so adding its product
with log(p/q) still costs zero. For one group before depth,
the full and miss factors now are

    y=0    1, q
    y=1    2(1-q^3), 2q(1-q^2).

Indeed the first row has just two independent free bits in
the reference weights. The second row sums twice the product
weights of positive triples, with the tested bit set to zero
for the miss. For k groups take the kth powers before mixing
with probabilities .9 and .1. Denote the resulting averages
by U_k and V_k. Then

    max_{1<=k<=3} U_k < .995,
    max_{1<=k<=3} 2(U_k-V_k) < .979,
    2 V_3 < .989.

Thus every allowed mode has averaged mass strictly below
one. The same log-sum argument bounds the score of every
mixture strictly below zero. No new projections, changes
to the retained list, partial splits, or multistep credit
are included in this converse. In particular it does not
rule out the deferral policy itself. It shows why merely
changing the public distribution over whole-group subsets
cannot extend this proof to three.

## Four consecutive tests can pay for the example

The preceding obstruction is for one step. Here is a positive
calculation for its specific history. Start three fresh triples.
Along the positive branch test one first member at a time with
the same assigned padding OR y. On the first miss end this block.
After three hits test the three second members together, with
no other unfinished groups, assigning all three triples.
Use this only for a prescribed consecutive block with no
intervening reports or stops. For example one may start at
least 120 from both feasible endpoints and away from a report
boundary. End the calculation after the fourth test or the
first earlier miss. Do not charge or credit these tests twice.

Use the ordinary split rule of Hidden triples for the first
three tests. Predict hits with probabilities r=(.43,.50,.64).
Replace each gain 1 minus answer entropy by the expected
1 plus log prediction, a lower bound. If y=1 all three hit.
If y=0 the conditional hit chance at each reached probe is
alpha=2p. On the fourth test use Group width section 4 with
pi=.70 and conditional mean matching. Write G(i,j,k,l) for
its score bound at this prediction with the indicated counts.

The expected surrogate gains conditional on y=1 and y=0
respectively are bounded below by

    sum_i (1+log r_i) + G(3,0,0,0) > .167,
    sum_i alpha^(i-1) (1+alpha log r_i+(1-alpha)log(1-r_i))
        + alpha^3 G(0,0,3,3) > .006.

Index from one. All three first members are forced on the
second line when the fourth test is reached, leaving three
free companions besides the three tested bits. The prediction
bounds apply after averaging over y, so every starting mixture
earns at least .006 in expectation across this block.
A miss simply leaves the ordinary successor inventory.
This does not handle arbitrary interleaving or distinct padding.
