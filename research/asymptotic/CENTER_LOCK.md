# Blocking further tests at a center with a leaf

Unreviewed AI-assisted research draft. This is a history
restriction for the policy of [Two originals](TWO_ORIGINALS.md)
and [Sparse neighbors](SPARSE_NEIGHBORS.md). It excludes
a simple way to build the forests in [Bounded trees](BOUNDED_TREES.md).
The asymptotic question remains open.

## 1. Exact count rule

After public simplification consider a real test containing
an unfixed assigned center a. Suppose a and k >= 1 distinct
unfixed assigned leaves are unlinked (no partners of pending
groups). Each leaf v has a positive pair with a and every
positive clause involving v also contains a. Apart from
these requirements the center can have arbitrary other
positive clauses. Eligibility is public, before applying the
one common total. Use a deterministic choice if several qualify.

Answer positively and restrict the center to be defective.
Ignore the remainder of the test, even if it touches pending
groups. This is a restriction for a lower bound. The actual
answer does not logically imply a defective center.

For k=1, whenever the center is good, swap its value with
the defective leaf. Otherwise change nothing. All old clauses
still hold and each output has at most two preimages. Thus
one unit of depth covers the entropy loss, including for
correlated assigned values. The operation preserves each
individual weight, not just its expectation.

More generally hold the outside word and the weight j of
these k+1 bits fixed. Redraw uniformly with defective center
and j-1 defective leaves. There are

    C(k,j-1) + [j=k]  or fewer inputs,
    C(k,j-1)                   outputs.

Indeed a good center requires all leaves defective. Other
clauses cannot invalidate a new word, since clauses on a
leaf include the center. The outside and j can be recovered
from either word. By conditional entropy the net gain is
at least

    g(k) = log2(2k/(k+1)).

This gives zero at one leaf, over .415 at two and over
.584 at three. The estimate is sharp for this fixed-weight
redraw at j=k with uniform input and no extra constraints.
One can cap k at three throughout for bounded edits.

Apply the rule before the other processing of a real test,
after skipping known answers. The restricted branch is
nonempty by the swap, even on an exact layer. Fix a publicly
and simplify satisfied clauses. No pending target or private
status changes. The discrepancy increment is zero and no
extra test for a is needed. The subtree for the positive
answer works on this restricted family. In the bound of
Two originals count g(k) instead of any other gain or cost
for this test. In particular exclude it from ordinary P
and from fresh attempts N. No pending group is opened here.
A public restriction uses the same depth comparison as a
guaranteed hit on a subset. This proof needs no claim of
a biased answer under the incoming sampling law.

## 2. A restriction on entire histories

Take a snapshot before a later step. At an unfixed center
count distinct unlinked leaves as above. Say a leaf is
direct and persistent if

* its surviving pair was introduced by a real test of just
  that pair after simplification, with both labels assigned,
  unfixed and unlinked at that test, and
* from immediately after that introduction through the
  snapshot, it continuously satisfied the leaf conditions
  for this center, including that the leaf was unlinked.

There can be **at most one** such leaf per center. Otherwise
at the later introduction the earlier leaf would already
qualify. The rule would fix the center for good. No held
pair of unfixed labels could result. This argument allows
unbounded delays and unrelated intervening operations.

Consequently a collection of disjoint sets of k_i leaves
at distinct centers needs at least sum max(0,k_i-1) distinct
exceptional leaf labels. For example, at the snapshot just
before the first contact of Three-contact limit in the
bounded construction, suppose the whole exterior is assigned,
unlinked and unfixed and the listed private leaves really are
leaves. The first root has two bare leaves and the still unused
pad Y. Every immediate child center of any of the four roots
has at least two private leaves, even at a finite truncation
using two-leaf stars at the bottom. Counting just these gives

    p/q construction:      2 + 7 +11+13+ 9 = 42,
    other construction:    2 +12 +11+14+10 = 49.

These are lower bounds on exceptions per disjoint copy,
not on distinct earlier tests or on bits earned. They apply
to the specific constructions. The local obstruction permits
an arbitrary initial exterior, in which every leaf could
already be exceptional.

## 3. Clean assigned pairs and a limitation

Start an isolated pool of unconstrained assigned labels.
As long as the only new clauses on them are directly tested
pairs within the pool and there are no other contacts except
singletons, the remaining positive graph is a matching.
Indeed either endpoint of a matching edge blocks any further
real test on it by the rule. A new positive edge can therefore
join only two isolated vertices. Misses on isolated vertices
and fixing a center preserve this invariant. Known answers
do not add constraints. Use ordinary assigned observations
when the rule does not apply.

Even a single disappearing edge matters. Start with pairs
bc and cd, then test ab where a is free and assigned. Only
c is blocked. A hit can add ab. Fixing d defective later
deletes cd, leaving b with leaves a and c. Here c was not
a leaf of b throughout. This history is feasible, for example
on the layer with b,d defective and a,c good. Other exceptions
include initial edges, shortened larger clauses and links to
pending groups. A general amortization would have to control
these sources, including simultaneous changes to many leaves.

Run python -B -m unittest test_center_lock. The tests check
the swap against individual extra clauses through five
labels, layer counts through 50 leaves, all clean pair
additions through eight labels, a seeded six-label graph
and the transient example. The general proofs above do
not depend on exhaustive search.
