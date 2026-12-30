# Counting double defectives defeats some mixed openings

Unreviewed AI-assisted research draft. This restores candidates
discarded in [Mixed rank](MIXED_RANK.md). It excludes a class
of opening schedules even allowing overlap and some changes
of endpoint. It does not give a general HHW lower bound.

## 1. Concrete obstruction

Suppose n=90k and d=30k for an integer k>=1. Consider a path
of actual tests with these answers.

* Disjoint pairs partition the population. Of these pairs
  19k test negative and 26k positive.
* Another 13k tests are positive. In each such query select
  endpoints of two different positive pairs. Allow arbitrary
  extras. For each pair the selected endpoint must be the
  same on every use. Pairs can be used many times or never.

These are all tests through the cut. They need not be in
the displayed order. The tree must have worst depth at least
90k+1, and in fact greater than 90k+k/23. Thus a tree of
height at most n-1 cannot admit this schedule. For k=1
this means at least 91 tests on 90 items, compared with 89
by individual testing. This penalizes the specified strategy,
not the optimum.

For n=900k, d=300k use ten times the displayed counts.
Now even if up to 5k pairs use **both** endpoints at
different contacts, worst depth is at least 904k+1.

The path hypothesis means the strategy asks the indicated
queries on those answers. One can prescribe which disjoint
pairs hit by position in the order asked and answer the
extra queries positively when the required endpoints are
available. There is no assumption that arbitrary trees have
to continue this way. If the remaining strategy branches
away from the schedule, the conclusion need not apply.
The counts below give actual consistent assignments and
therefore certify feasibility of every prefix of a completed
schedule.

## 2. Coefficient bound

Use z to count doubles, beyond one defective per positive
pair. An unused positive pair has polynomial U=2+z.
Two positive pairs with a positive OR on one endpoint
from each have polynomial P=U^2-1=3+4z+z^2. Only the two
opposite singletons together are excluded.

For m positive pairs with a consistent choice of endpoint
and e extra edges, 2e <= m, the coefficientwise lower bound
is P^e U^(m-2e). In fact a matching minimizes every
coefficient simultaneously. Regard each pair as a vertex
with its selected bit. Ignore query extras by requiring a
hit on the selected endpoints. If a vertex v has degree
at least two, take an isolated vertex w (one exists by
the degree sum) and move one edge vu to wu. To inject
assignments of the changed graph into those of the old
one, keep them unless the old vu fails. In that case v
and u have selected bit zero and w has bit one. Swap
the complete states of v and w in selected-bit coordinates.
No old edge fails. The image violates the moved edge, so it
cannot collide with an unchanged image, and swapping back
inverts the change. This preserves the number of doubles.
Each move reduces the excess degree above one. This also
works with parallel edges.

The 26k positive pairs need 4k doubles. At least

    [z^(4k)] P^(13k) >= ([z^4] P^13)^k
                      = 4427218458^k > 2^((32+1/23)k)

candidates remain. There have been 58k tests. Binary leaf
counting proves the first assertion. With renamed pairs it
does not matter how the tester chose the labels.

For the second assertion designate exactly 5k of the 260k
positive pairs, including all conflicting pairs. If there
are fewer conflicts, pad this set by choosing incident
vertices so at least 5k edges are covered. Indeed b conflicts
already cover at least b edges since each has degree at
least two, and one more vertex can cover at least one more
edge until all are covered. Complete the set arbitrarily
if necessary. Force all designated pairs double. Of the
130k edges at most 125k remain, now consistent. On the
255k remaining pairs the coefficient bound is at least
P^(125k) U^(5k) because U^2 >= P coefficientwise.
There are 35k doubles still to place, so there are at least

    (2^5 [z^35] P^125)^k > 2^(324k)

remaining candidates. Add the 580k tests already spent.

One can leave some labels untouched. For 150k items and
50k defectives take 29k missed and 42k positive disjoint
pairs with 21k consistent cross hits. On the other 8k
items impose nothing but the total. The count is at least

    ([z^8] P^21 (1+z)^8)^k = 358203351925122174^k
                             > 2^((58+1/4)k).

Together with 92k tests this gives depth above 150k+k/4.

## 3. Lifting a product at an intermediate cut

A general count explains why the small cancellation in
Mixed rank need not persist. Suppose the entry conditions
on m pairs require positivity only, with a total of m+d
defectives including an exterior. Earlier restrictions
on the exterior must be retained. During the product
argument record which hits were certified by orientations
and which by exterior tests. Keep both parts of each miss.
A skipped known hit must have a retained certificate too.

Let A be the retained orientations on all m pairs and let
B_i be the exterior words of weight i satisfying the retained
exterior restrictions. Let F be pairs with neither endpoint
required good by any retained miss or other restriction.
Assume replacing either singleton state in F by a double
preserves all pair-side certificates, as is automatic for
positive OR requirements. Then the actual count is at least

    sum over J subset F of |projection of A off J| * |B_(d-|J|)|,

where an impossible weight gives zero. Indeed choose J as
the exact set of doubles. Each projected orientation extends
to some member of A, and doubling the erased coordinates
preserves the hits. The exterior supplies the adjusted
weight. Distinct J and projected words give disjoint inputs.
This argument requires separate certificates valid also
at the new weights. A deduction using only the old total
cannot silently be carried over.

In the twenty-input example allow two positive pairs and
three defectives in all nine items. There are four extra
inputs with one double. After the first cross hit all four
survive, giving 19 rather than 15 candidates. Four remaining
tests no longer suffice. This establishes a lower bound of
six for that opening on the enlarged family.

## 4. Checks

Run python -B -m unittest test_cross_count test_mixed_rank.
The tests check all consistently labeled multigraphs with
e<=3 on 2e vertices (up to endpoint relabeling), a small
opposite-endpoint counterexample to the matching bound,
the large integer comparisons, the nine-item example and
the projection count on all nonempty subsets of the three-pair
cube with an unconstrained four-item exterior. The matching
injection and conflict bound are hand proofs.
