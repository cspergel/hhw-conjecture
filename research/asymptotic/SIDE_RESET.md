# A deterministic response to the paired sequence

Unreviewed AI-assisted research draft. The two-item obstruction in
[Delayed](DELAYED.md) fixes an auxiliary law. Here is a different
comparison for the same opening and side queries, preserving the
original target mean from [Compensation](COMPENSATION.md). It
allows arbitrary later mixing of the discharged positions.

## 1. Supply and scope

Write p=(3-sqrt(5))/4, q=1-p, a=-log2 p, B=-log2 q, and use
mu=1.25833085... from Compensation. In an inventory consisting
only of I isolated positive triples and f free items, the matching
mean and zero-offset equations with no price difference are

    k = mu I + p f,     3k = 3I + f.

They give f/I=3(mu-1)/(1-3p) in (1.81475,1.81476), up to
O(1/I) for bounded rounding. This exceeds the one original partner
and .222 additional items per opening used in Delayed. Thus simply
counting free positions in that ideal inventory cannot exclude
the experiment. This is a consistency calculation. It does not
prove reachability of the inventory or the existence of a saving tree.

## 2. Direct fixed-layer argument

Take an even number m of disjoint blocks xbc,e, each with the
single positive triple xbc and a free partner e. Require a total
K=m(mu+p)+O(1) on the blocks. Suppose a tree opens each block with
the OR test {x,e}, then matches the hits and tests one side from each of
two matched blocks. Here a side means b or c. Follow hits at
all openings and misses on every matched side test. This assumes
the tree does offer those tests along these histories. The labels,
order and matching may depend on the earlier answers.

The surviving local clauses, renaming the tested side b, are
xc and xe, with b good. In particular no restriction joins
two blocks. The exact number of possible words is

    [z^K] (z + 3z^2 + z^3)^m.

It is positive for m<=K<=3m, which also proves feasibility of
the chosen answers at all earlier stages. The remaining height
is at least the logarithm of this integer regardless of the
next queries. In fact its logarithm plus 3m/2 exceeds

    m [a(mu+p) + B(4-mu-p) - 1 + .01248] - O(log(m+2)).

To see this, let w=mu+p. Give the weight-three word mass .029,
each of the three weight-two words mass (w-1-.058)/3, and
the weight-one word the rest. The mean is w. For integer counts
round the number of threes, take K-m minus twice that count
as the number of twos, split the latter evenly up to one,
and use ones for the remainder. All counts differ by O(1)
from the target frequencies times m. The multinomial estimate
gives m times the five-word entropy up to O(log(m+2)).
The verifier checks the displayed margin by directed logarithms.

The comparison pays the old triple and free debts before any
later test. In particular no recovery assumption about a bounded
number of new outside items is needed. This is a lower bound on
a specified path of a tree, not a claim that the tree must take
these actions. For an odd number of blocks one unpaired block
can be handled at bounded cost.

## 3. Adaptive version and shared partners

Use the pending comparison of [Pending](PENDING.md) with isolated
triples at mean mu and price one, and free positions at mean p
and price zero. For j=1,2 keep a group of j disjoint positive
triples x_i b_i c_i with the pairs x_i e sharing one originally
free partner. Its mean is j mu+p and its price is 2j.
The following are local options.

* Against a fresh member and an unassigned free item impose
  their positive pair, making the first group. Against a fresh
  member and the root e of the first group impose a hit to
  make the second. These moves earn one test and increase the
  price by one with no change in total mean. They work even
  with extras by ignoring them.
* A third hit at the same root can immediately assign all ten
  positions with gain at least .313. A fresh member paired with
  any x_i of a one- or two-triple group can take a private hit
  and assign everything involved with gain .652 or .638
  respectively. Again extras are harmless.
* For an exact test of one or two side positions, at most one
  per triple, take a miss and assign all touched groups. Split
  half a test to each selected side. The following table gives
  lower gains per group. With a singleton keep the additional
  half test. There may be arbitrary delays between these moves
  while the pending positions are untouched.

| Triples sharing e | Sides selected | Gain above debt |
|---:|---:|---:|
| 1 | 1 | .0124 |
| 2 | 1 | .056 |
| 2 | 2 | .129 |

These are sufficient options. If a different test intervenes
one can assign a pending group with no test, paying at most .138
for a one-triple group or .074 for a two-triple group. An unopened
triple can similarly be assigned for .094. Such losses are not
covered by the table. A test on assigned data alone pays its own
answer entropy. After all groups are discharged, remaining free
items can be assigned at their original mean with zero cost.

For the finite checks, let N be the input size, M the target mean,
H the input price, and d the depth credited. On the residual words
including fixed goods use a law of mean M and entropy h. The gain is

    H+d+h-aM-B(N-M).

In the two private-hit cases involving fresh triples the price
plus the test is twice the resulting number of triples. For a miss
use H=2j and d equal to half the number of selected sides. Enumerate
allowed words by weight, assign trial mass proportional to the
listed rational odds to that weight's power per word, and correct
the total masses at the two smallest weights to achieve M.
Use uniform probabilities within each weight. The verifier
checks positivity and the gains at rational endpoints enclosing
M. Concavity of entropy and the affine correction extend the
lower bounds to M itself.

Every new target is strictly interior, all moves involve at
most ten positions and the conditional mean identity holds even
given the assigned list. The bounded-increment cutoff and entropy
argument of Pending therefore applies with the stated mean and
the earlier prefix assumptions. Only the fixed-layer argument
in section 2 is independent of that machinery. In particular
the restricted responses do not settle general contacts between
live groups and assigned data.

Run python -B -m unittest test_side_reset. This checks the
numerical inequalities, masks, and exact coefficient identity
through 32 blocks.
