# Charging first contacts of intact triples

Unreviewed AI-assisted research draft. The bound is conditional
on having a sufficiently large disjoint family. It does not
resolve the asymptotic conjecture.

## 1. Weighted projection

Consider b disjoint positive triples at D defectives and G
goods. Allow further positive constraints on exterior labels
only. Replace each triple by a single unrestricted slot, at
D-b defectives and G-b goods, retaining exterior constraints.
Assume this smaller problem is feasible and write H for its
minimum height. A slot bit can be realized by one plus that
bit defectives in its triple.

In any identifying tree some path of length L satisfies

    L + J >= 2b + H - 1,

where J counts triples whose first contact along the path
includes a label outside that triple in the same query. A
single query can charge several triples. Count from entry into
this instance. With no exterior constraints H=M(D-b,D+G-2b).

Use maximum path cost L+J. Removing a forced test cannot
increase it. Each lost mixed first contact can pay for its
own reappearance later. A pure first contact can expose at
most one new charge, paid for by the deleted test. Removing
fixed labels from queries cannot increase cost either.

We need the isolated positive pair projection with these
weights, for a pair disjoint from all charged triples and
exterior constraints. If there is a good and the reduced
problem is feasible, replacing the pair by a free slot and
deleting one defective lowers the available cost by one.
Indeed prune forced tests. Any maximum-cost path avoiding
the pair ends with both members defective by symmetry.
In a one-leaf tree exchange a pair member with an exterior
good. Otherwise the sibling is a leaf since cost through
the last query is independent of its answer. Both siblings
have both pair members defective. Add a defective from the
sibling absent at the first leaf and remove one pair member.
All earlier misses persist and earlier hits still hold. This
third input is impossible at a parent of two leaves.

Thus every maximum path touches the pair. At first touch
take the hit for free, making a queried member defective and
using its partner as the slot, as in [Vertical forests](VERTICAL_FORESTS.md).
The naming can depend on the prefix since no earlier query
uses either member. Skip later forced tests. Skipping the
first touch saves a full unit even with charges, since every
triple it touches was contacted with an outside label. Paths
avoiding the pair already had a unit of slack.

## 2. Induction

Induct on b and then tree height. For b=0 use H. For b>0
a leaf is impossible by rotating a realization of one slot.
An exterior query is available unchanged on the smaller
problem. Use induction on its feasible children, deleting
miss labels or adding a positive row. The larger child
height on the smaller problem is at least H-1.

For a mixed contact fix one queried triple member defective,
another member good, and use the last member as its slot.
Take the hit. This spends a test and one charge. Restart
counting on the other triples, since any whose first contact
is now being reset also paid a charge at this query. The
smaller problem is unchanged, so induction suffices.

For a pure contact on one triple member take a miss. On
two or three members take a hit by requiring two queried
members positive as a pair and fixing the third good. In
both cases there is one fixed good and a positive pair.
If G>=2 the weighted pair projection spends the second
unit, leaving the slot and allowing induction. Otherwise
G>=b gives G=b=1, H=0, and the first test alone suffices
for the stated bound. This explains the single unit lost.

## 3. Scale

In the all-hit setting of [Isolated stars](ISOLATED_STARS.md)
at g=2k+O(1), t=.74k+O(1), retain b=rk+O(1) intact triples
after pinning outside witnesses. Restrict the actual subtree
by suppressing fixed labels and forced tests. Charges in
this restricted tree represent actual mixed contacts when
no earlier pure contact was pruned. In general the original
L+J dominates the restricted cost by the pruning argument,
so the final lower bound on J still holds on an original path.

The shadow has at least .26k+O(1) defectives and
(2-r)k+O(1) goods. Binomial counting and the remaining
height at most 2.26k+O(1) give

    J >= [2r + (2.26-r) H2(.26/(2.26-r)) - 2.26] k - O(log k),

where H2 is binary entropy. At r=.62,.65,.74 the coefficients
exceed .0144,.0668,.2232 respectively. These are examples,
not guaranteed values of r. The earlier packing bound alone
only guarantees about .37k triples at this depth even when
the short cover is empty. No upper bound on J is proved.
