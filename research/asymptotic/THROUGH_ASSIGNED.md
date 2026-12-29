# Returning after arbitrarily many assigned tests

Unreviewed AI-assisted research draft. Use the comparison of
[Two partners](TWO_PARTNERS.md) and the local tables of
[Partner next](PARTNER_NEXT.md). This removes the immediate
return requirement for one class of interruptions. The
asymptotic problem remains open.

## 1. Statement

Test b,y on a waiting group x,b,c triggered by x,y. On its
positive side follow the current tree past tests consisting
only of assigned items other than y. The tests can involve
partners of other groups. They can be adaptive, with no bound
on their width or number. Assume that at the first test
outside this description the query meets **x,b,c or y**.
Require this on every relevant branch, even when the return
tests and the numbers of interruptions differ by branch.

Then the block costs zero in the height comparison. It
includes the initial test, the intervening tests and the
return on a hit, and only the initial test on a miss. Count
no other gains or charges for tests used in the block.
One can instead use the earlier flat rule if the assumption
fails. This is a sufficient condition on the current tree,
not a restriction on what an algorithm may do.

As usual drop explicitly fixed goods. Keep the group labels
unchanged through the intervening tests. In particular a
pending group with partner publicly fixed good can remain in
F through the block. If a test includes a publicly known
defective do not discard the whole test and then count its
depth again. A minimum tree can omit forced questions.

## 2. One common prediction

At each odds z let r be the reference probability of missing
b,y. Require a **single** r for all return shapes. At the
return choose the remaining probabilities s and 1-r-s of
the two hit paths from Partner next. These may depend on the
public return shape. Conditional on the first hit and reaching
that return their probabilities are divided by 1-r. Zero
weight paths may be omitted.

Here is the only change needed in its positive-child tables.
For c with at least three assigned pads one may use three
and require a hit, replacing the two-pad profile by
(M^3,M^3,1). If extras include a group member, prefer the
group rules whenever there are two pads but fewer than three.
Use an own-partner rule if the selected group and pad are
linked, or choose a different pad.

For c with **exactly** two assigned pads and nothing else
allow both answers. Use the triangle projection once on
a miss as in section 4 of Partner next. The two conditional
all-good pad fractions p1,p0 now lie in [0,1/V] where V=M^2.
This follows from monotonicity at each value of y, even if
some pad has another waiting group. The conditional outputs
after the initial hit, including the second depth factor, are

    (4M p1,4z p0),  (2(U-L p1),2z(M-p0)).

These are the same expressions as for a single pad. Use
both endpoints independently at y defective and good.
The added option matters because a prediction which works
for each shape separately need not work simultaneously.

Run python -B -m unittest test_through_assigned test_partner_next.
The checker eliminates the separate s variables to locate r,
then verifies rational witnesses for every row at both ends
of each interval. The same r works for all shapes, and
each shape uses one s at both endpoints. Use the spacing
1/64 and endpoint factor 1.0013 of Partner next. The new
positive sums have exponent width at most six, within the
old bound of seven. On the tails just close at the initial
test by direct assignment with equal predictions. No return
is needed for that option. The block may thus also stop
early on the hit side if using that option.

## 3. Partition before changing assigned values

Fix the incoming public history and its posterior on assigned
lists. For **each** list simulate the assigned tests on the
initial hit side up to the return. This uses neither y nor
any waiting or fresh word. This simulation is defined even
on lists which will take the initial miss. On any list the
hit can be realized by choosing b defective, with x also
defective if needed. The ordinary buffer of Public mean
allows prescribing this bounded group and still completing
the count. A leaf before returning or querying some other
unfinished group is impossible here. In particular the
same assigned list on the hit side permits x,b both defective
and either value of c, absorbing the one-unit difference
in the other groups. No assigned-only answers distinguish
these completions.

Partition lists by this simulated history. Within a part
choose the positions to reconsider by the return rule,
and subdivide further by the assigned values left fixed.
The positions to reconsider include y and at most a constant
number of other assigned labels. At a fixed simulated history
the only new conditions are positive assigned clauses and
fixed bits. Remove fixed goods from the return query. The
usual increasing-family arguments for the remaining positions
therefore apply inside each part. In particular an explicitly
fixed good partner of a selected group uses its F row.
A fixed item is never redrawn against its fixed value.
If a pad is forced defective the query can be answered as
a known hit, or the forced fraction zero can be used where
the table allows it. These parts need not be equally likely.

Use weight one half per intervening answer in the public
reference tree. On every hit path this cancels the depth
factor of each intervening test exactly, including at
variable stopping lengths. There is no simulated history
factor on an initial miss. The reference probabilities
are valid because r is common and the intervening histories
are paths in one binary tree. If some paths are unused one
may complete the resulting subprobability arbitrarily.

Within a part the comparison of section 2 now applies to
the sums of input and output masses. Crucially its initial
miss contribution retains the exterior positions other
than y as summed variables with their unchanged multipliers.
It uses no information from an actual return on that side.
The simulated history and held labels can be recovered from
the final private word and public path. On the miss side
simulate again from the exterior other than y. On the hit
side the history was public and all changes respect it.
The projection operations delete only positions inside
selected groups. Thus the different parts do not identify
distinct terms in the output entropy.

For clarity, condition privately on each part. Upper bound
the incoming entropy plus debts and log-odds term there by
the log of its input sum. Normalize the reference-weighted
outputs there, including depth. This attains the log of the
output sum with the log reference term. On averaging, the
entropy of the part occurs on both sides and cancels by
recoverability. Charge the entropy of the entire public path
using its reference distribution, without disclosing the
partition. The result is the same supporting inequality as
in Partner next. Convexify publicly as there to match mean
weight at the start of the block. No conditional balancing
inside the simulated histories is asserted.

## 4. Stopping

Count the block as one step for the discrepancy reports in
[Public mean](PUBLIC_MEAN.md). There are still O(n) steps.
Even a very long assigned history changes no private values
by itself. Keep fixed assigned bits on the private list,
including goods revealed during the block. Changes in value,
bookings, new words and debt changes involve only boundedly
many positions on each path. So the block increment is
bounded and the same enlarged constant buffer suffices.
There is no need to stop or reveal a report in the middle.
After the block retire any newly public F groups one by one
at zero cost under the usual independent .21 companion law,
checking the buffer and counting each such operation as
another report step. This avoids any unbounded simultaneous
change of target. Resume with an optimal tree. The error
remains O(n^(2/3)) under the previous terminal assumptions.

This proof does not commute the b,y query past other tests.
In particular an intermediate query of a different fresh or
waiting member is not an assigned-only observation. The
finite tests check the inequalities, not the entropy transfer.
