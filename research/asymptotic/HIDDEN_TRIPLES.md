# Delaying the triple loss to a third contact

Unreviewed AI-assisted research draft. This is a different terminal
policy from [Anchor](ANCHOR.md) and [Shadow](SHADOW.md). It uses a
private record of which positive triples have already been satisfied.
The records need not be independent. There is no new unconditional
density bound here.

## 1. A terminal estimate

Start with isolated positive triples and an assigned exterior Y
as in [Pending](PENDING.md), assigning free positions at p first.
Write h for binary entropy and use base-two logs.

    p=(3-sqrt(5))/4, q=1-p, a=-log p, B=-log q,
    alpha=2p, mu=1/2+4p, W=a mu + B(3-mu) - 1.

Suppose the initial hidden data satisfy the assigned restrictions
and the expected absolute difference of the remaining required
weight from mu times the number I of triples is O(sqrt(n)).
Here n is the initial size. For the policy below minimum tree
height is at least

    entropy(Y) + I W
      + E[.195 J + .463 K + P - .0951 C - p R] - O(sqrt(n)).

J and K are certain private hits on two triples or within one.
P sums 1-h(u) over ordinary tests, where u is the actual conditional
probability of the answer being negative immediately before that
test. The quantities C and R count actual hidden events. Each
original triple contributes at most once to C+R.

* A C needs all three distinct positions to have been selected
  for processing by the end of the charged move.
* An R also needs all three, with one possible exception. With
  only two distinct positions the pattern must include a positive
  earlier visit at x, a later joint query touching a second member
  b with another unfinished triple, and a still later return to x.
  The joint query must be positive even though b is privately good.
  The unvisited third position cannot be the one queried on that
  return. The notation x,b is up to permutation.
* On every charged event all earlier visits while the original
  triple was still intact and before the split or discharge were
  hits accounted for by other positions of their queries. No
  first single-member opening or repetition at the same member
  incurs a charge by itself. There is no restriction on how many
  assigned positions accompany it, or how often they are reused.

Here a selected position is one used by the comparison, ignoring
extras in a private hit. For the joint exception the other unfinished
triple is still a three-position group, not a two-position remainder.
Visits in the description are separate tests except that the
second and third new labels of a C may occur together.

With the prefix assumptions of [Full ports](FULL_PORTS.md),
this yields the following necessary condition in its notation
(using C here only for the new terminal charge).

    n-T + (3d-n+F)/2 + max(-D0,.001 D0) + S
      + E[.195 J + .463 K + P]
      <= E[.0951 C + p R] + O(sqrt(n)).

The extra full-triple surplus may also be kept as in Full ports
section 6. Neither inequality bounds the exceptional count for
arbitrary trees. In particular a policy can visit three positions
at linearly many triples.

## 2. Private records

The public data specify the groups still in use and the positions
that have been assigned. The hidden list contains actual values of
the assigned positions, including those determined by the public
history. Within a group the extra state below is a deterministic
function of this list and the public past. It is not another hidden
symbol whose entropy could be lost at the end. Never redraw a
previously assigned bit.

For each intact triple keep a public set D of its previously
processed positions and a hidden subset S of D. Initially both
are empty. Conditional on the hidden list, when S is empty the
triple is still required positive. Call it active. It has target
mu and debt W. Otherwise its only remaining requirements are
ones on S. Every other bit of this triple is free. A forced
one has target 1 and debt 0, a free bit has target p and debt
h(p). These are conditional descriptions, not public fixes.

There are also two-position remainders, called pairs here.
An active pair has a positive requirement, target 1+p and
debt 1+h(p). An inactive pair has only individually forced
ones, possibly none, and the other bits are free. Group
descriptions factor given the list, before the common total.
This includes clauses from earlier answers because the policy
keeps enough requirements to imply them.

## 3. The exact split identity

Consider one position i of an intact triple. If active, give i
a one with probability alpha. A one leaves two free bits. A zero
leaves an active pair. The identities are

    mu = alpha (1+2p) + (1-alpha)(1+p),
    W  = h(alpha) + alpha 2h(p) + (1-alpha)(1+h(p)).

Indeed 1-alpha=4pq and 1+p+2p^2=mu. Substitution into h(alpha)
gives the second equality. In an inactive triple use the prescribed
one if forced, otherwise a p-bit. Leave the other two positions
unchanged as an inactive pair. The analogous equalities are
immediate in this case.

One can do this silently by writing the exposed bit to the
assigned list without a test. The entropy of the bit conditional
on the list exactly pays the drop in expected debt, even though
the active flag is private. The conditional expected increment
of actual weight used plus remaining target is zero.

Alternatively suppose i is the only remaining unassigned position
in a query. Compute the OR E of its assigned padding privately.

* If E=1 answer positive and leave the triple unchanged.
* If E=0 apply the split law. Report the bit as the answer.
  On a zero remove i as good and leave the indicated pair.
  On a one keep the intact triple representation and add i to S.

On either positive answer include i in D. Thus S on a hit is
determined by the private padding values and the public answer.
In particular if the triple is still active after the hit then
E=1. If the bit was exposed and one, the new debt is the same
as the two remaining free or forced bits in the split formula.

Let A be this answer. On averaging over the old list, the expected
debt drop is entropy(A | list), conditional throughout on the public
past. The information lost from the old list is I(list;A). The
unit of depth thus leaves exactly 1-entropy(A) as gain. There is
no charge for the possibility that the padding carried the hit.
The law does not sample the bit at all when E=1.

## 4. Other operations

The following full assignments use probability laws at the stated
mean. For an active triple assigned in full require positivity and
use a law at mu with entropy at least W-.0951. For an active pair
use probabilities p,q/2,q/2 on 11,10,01. Its entropy is h(p)+q,
so assigning it costs exactly p. Inactive groups cost nothing on
assignment. These are silent operations. Count a charged active
triple by C and a charged active pair by R. A pair may also be
resolved without charge in the following way.

If in every supported inactive case the tested subset of a pair
contains a forced one, require a hit on this subset. In active
cases make one tested position defective and draw the other at
p. In inactive cases assign the remaining free bits at p. This
matches the target in each case. The depth pays the active debt
shortfall of one, and the inactive cases have no shortfall. No
flag is revealed. This applies vacuously if all cases are active.
It also applies when public knowledge of a previous miss determines
that a silently exposed bit was zero.

Two further private hits ignore arbitrary extras.

* K. If a test meets at least two positions of an intact triple
  and covers D, require a hit on the selected positions. If active
  draw a triple at mu requiring a hit on two of them, with entropy
  at least W-1+.463. Otherwise there is already a forced one among
  the tested positions. Assign the whole triple in either case.
* J. Select one tested member of each of two intact triples, each
  covering its own D. If both active require a hit across the two
  selected members and both triples positive. Assign at total 2mu
  with entropy at least 2W-1+.195. Otherwise at least one selected
  member is forced. Assign both groups, with any remaining active
  triple assigned in full at cost at most .0951. The depth more
  than pays this cost. Do not count this as a C.

Only the actual hit is public. These conditional distributions
may be different on different hidden lists. The gains follow by
conditional entropy since the chosen hit never discloses the case.
The numerical bounds come from counts by weight of the allowed
words. The verifier mixes two nearby tilted laws to reach the
target and uses concavity of entropy. There is no need to publish
the mixture coin in the comparison.

## 5. Order and accounting

Fix all tie breaks publicly. Use an available paid pair hit or
K first. Otherwise silently assign every contacted pair. For a
triple with at least two tested members still unprocessed in
this query, assign the triple silently. This last step is only
needed when the selected mask fails to cover D. Hence all three
positions have been visited by then.

Now each remaining contacted triple contributes a single item.
If two each cover their D, use J. Otherwise reserve one triple
for the ordinary test, giving priority to the unique one that
covers D, if present. Silently split the other contacted triples
at the tested member. These silent splits all have an earlier
visit to a different member. Perform the ordinary test of
section 3 on the reserved triple. With no remaining triple in
the query, simply report the real answer on assigned data,
also earning 1-h(u). Treat the computation as a sequence of
silent steps and one test. If the public stop occurs during the
sequence, keep only completed operations.

To check R, consider the split producing an active pair.
If it was a public miss at i, every possible inactive remainder
has a forced member among the previously visited positions other
than i. Indeed i could not have been forced. If the third label
is still unvisited and the test returns to the other old label,
that label covers every possible remaining force. The pair-hit
rule then applies. If neither remaining label had been visited,
the pair is necessarily active and the rule applies as well.

For a silent split at b there was an earlier different member x.
If the third label is still unvisited, the later test must touch x.
The only new possibility is that b could have been privately one,
leaving x free. If the joint test was negative, b was publicly
zero, and the preceding paid pair argument still applies. Thus
the exception needs a positive joint test and, on the charged
event, a private zero at b. This proves the count description.
In particular the policy has no losses in a regime with at most
two distinct visited positions per triple and no simultaneous
single-member contacts on two intact triples during a second
distinct visit.

## 6. Exact count

Use the actual decision tree, with no need to reveal a private
state or switch trees. The comparison may impose additional
restrictions privately as long as they imply every recorded
answer. At each substep the set of positions written to the
assigned list is public and values are never erased. Every
group contributes a full interval of feasible weights given
that list. The restrictions above preserve the old clauses and
answer. In particular the ordinary test with padding hit keeps
the old group even though its tested member was not sampled.

Use the stop argument of Pending section 7 with the conditional
feasible endpoints and targets. Stop within 30 of either endpoint
or at identification. Announce only the stop decision. Every
step involves at most six new positions, with all changes of
local requirements in that same block, so all choices lift
before stopping. Free positions in the exterior can be initialized
as in Pending or drawn one at a time with the same stop rule.
There are O(n) steps since each silent split or assignment writes
at least one new label and the tree has height at most n when
chosen optimal. Conditional on the complete private history,
the weight discrepancy is a stopped martingale with bounded
increments. Thus its expected absolute value remains O(sqrt(n)).
An interior sample admits distinct completions under the same
answers, so identification cannot occur there.

The conditional debt still present at stop is bounded by a
constant times the smaller target distance to a feasible endpoint.
Indeed positive-debt groups are a fixed distance from both ends,
and completely forced groups owe zero. Its expectation is
O(sqrt(n)). Public stopping information costs O(log(n+2)).
At terminal nodes the assigned list entropy is a lower bound
on remaining height, since distinct lists differ on actual
labels and each has a completion. Telescoping gives section 1.

Run python -B -m unittest test_hidden_triples test_anchor. The
checks verify the weight counts, entropy margins, algebraic
constants to the stated proxy tolerance, the one-step records
for all subsets, and repeated positive histories through length
four. They do not certify the martingale transfer or the earlier
prefix. This estimate localizes losses and does not claim an
improvement in the worst numerical bound.
