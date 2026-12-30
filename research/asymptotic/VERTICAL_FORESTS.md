# Vertical runs force forests of positive tests

Unreviewed AI-assisted research draft. A second route out of
[the grid](SAVING_GRID.md) uses all-hit prefixes of actual
optimal trees. A scalar example shows why long runs cannot
be presumed. The cutoff remains open.

## 1. An all-hit forest theorem

Let 1<=L<=d, w>=2 and n-d>w. Put t=M(d,n). Suppose

    M(d-i,n-i-j) = t-2i   for 0<=i<L, 0<=j<=w.          (1)

Then the first L queries on the all-positive path of **every**
optimal tree exist and satisfy all of the following.

* Each has at least w+1 labels.
* The incidence graph, with one vertex per query and one
  per label and edges for membership, is a forest.
* No label belongs to three queries.

In particular a run of s consecutive grid marks going from
(d,n) to (d-s+1,n-s+1) gives L=s+1, w=2. A single mark
therefore gives the earlier two-query result. The forest
condition is stronger than pairwise intersections of size
at most one. These are statements about actual tests, with
no initial restriction to triples.

Two immediate numerical constraints are Lw+1<=n by counting
forest edges and L(w+1)<=2n by label degrees. Also among the
first L tests at least ceil(L/2) are disjoint. Indeed joining
tests on common labels gives a forest by suppressing shared
degree-two label vertices, so use the larger color class.
For any prefix of r<=L hits and any disjoint subcollection
of b of its tests, requiring only those b to hit would in
general forget the other answers. The disjoint subcollection
alone cannot be used to count that prefix.

## 2. Proof

Use two contractions at fixed total weight under positive
pool constraints. A disjoint positive pair costs one test
in addition to the reduced problem with one label and one
defective removed and its partner free. This is the
[isolated-pair lemma](../../paper/HHW.typ). A disjoint cycle
of m>=3 required positive edges costs at least 1+(m mod 2)
in addition to the problem with c=ceil(m/2) labels and
defectives removed and the other cycle labels free. For
m=2 read this as a single pair.

For clarity, here is the [cycle argument](RETURN_CYCLES.md)
for arbitrary length. There is a good item and the reduced
family is feasible. In a shortest worst-case tree with forced
tests removed, every longest path touches the cycle. Otherwise
at such a leaf every cycle label is defective, since a nonconstant
pattern can be rotated. For a one-leaf tree exchange a cycle
defective with an outside good. Otherwise the sibling leaf
also has the entire cycle defective. Add to the first input
an outside defective present only at the sibling and remove a
cycle member. Earlier misses avoid the added label, earlier
hits persist and the cycle is still covered. This gives a
third possibility at a parent of two leaves, impossible.

At first touch rotate a queried cycle member to position zero
and fix it defective, skipping a hit. Prior tests are unaffected
and every original longest path loses a test. On paths with
no touch there was already a unit of slack. For even m fix
all other even positions defective as well. For odd m fix
the even positions through m-3, leaving a positive pair on
m-2,m-1 and apply the pair lemma. This proves the comparison.
Only increasing exterior constraints are used in the exchange.

Now suppose r<L hits have occurred and the incidence graph
so far is a forest with label degrees at most two. In each
component root the graph at a label. Each test has at least
two child labels. Requiring a chosen pair of them positive
per test suffices for all hits, and all pairs are disjoint.
Contracting them costs at least r+M(d-r,n-r)=t-r from
this point. This is positive, so there must be a next test Q.

First, Q cannot meet a label already in two tests. Fix that
label defective to cover those two tests and Q. Cover each
of the other r-2 tests by disjoint child pairs by rooting
at that label and arbitrarily elsewhere. The total depth
on this restriction is at least

    r+1 + (r-2) + M(d-r+1,n-r+1) = t+1.

Second, Q cannot meet two labels of one component. Their
unique path contains m-1 old tests. Add the edge between
the two labels to the successive label pairs along the path
to make a cycle of length m. Require each edge positive.
For each of the a=r-(m-1) other old tests choose a pair of
child labels away from the path, rooting other components
as before. These pairs avoid the cycle and each other.
All r+1 hits are guaranteed. With c=ceil(m/2), a+c<=r,
the depth is at least

    r+1 + a + 1+(m mod 2) + M(d-a-c,n-a-c) = t+1.

Thus adding Q preserves the forest and the degree bound.
If |Q|=j<=w, take its miss. Root each old component it meets
at its unique queried label. The child pairs avoid Q and
give a total depth at least

    r+1 + r + M(d-r,n-r-j) = t+1.

All these restrictions are feasible since they reserve at
most r defectives, with positive remaining goods even after
a miss. Finally the hit of Q is feasible by choosing one
label per test and filling to d, since r+1<=d. This completes
induction.

**One extra step at an isolated mark.** If the first two
tests overlap at x, a third test must avoid x and have size
at least three. Fix x defective. The remaining budget t-2
is tight on (d-1,n-1), whose values are flat through n-3.
A test containing x wastes a step, and a test of size below three has
a miss retaining full height. No second mark is needed.

## 3. Why the scalar grid alone cannot force runs

Here is an artificial cost table. For d>=2, g=n-d>=1,
choose an integer C>=1. Define

    b = max(0,ceil(g/2)-d)
    51g - 101d = 100(s+C) + u,       0<=u<100
    z = s except that z=1 when s=0 and u=99
    S = max(b,z),    M* = n-1-S.

Use zero at trivial layers and ceil(log2 n) at d=1.
The exceptional rounding matters at the first saving.
No realizability by decision trees is claimed.

At n=3d the saving is at least floor(d/100)-C. Hence
the [grid lower bound](SAVING_GRID.md) gives a positive
density of marks. Nevertheless no two marks in the triangle
are vertically consecutive. In fact every path of
[carry and add moves](TERNARY_RUNS.md) starting in the
triangle collects at most one ternary, even if it leaves
the triangle.

To see this, a flat width-three row requires savings to
rise by two in two steps. The b term cannot do this and
raising a value to one cannot produce that final rise.
Thus the right endpoint uses raw s>=2, with u=0 or 1.
Going up one row at fixed g advances u by one. A mark
therefore needs u=0, preventing a second consecutive mark.
Rows d=2,3 have no marks in the triangle. For an add at
d>=3 the upper row is also flat by transfer and monotonicity,
so again the source phase is zero. The destination d-1,g-2
has raw saving s-1 and phase 99, since 51g-101d drops by
one. Its b term is unchanged and at most s-2 by flatness
at the source. At phase 99 the preceding column has the same
saving (the exception cannot raise it above s-1). Thus the
cost drops to the left, blocking both moves. An add at d=2
ends at d=1, where no further move is allowed.

### Scalar checks

For d>=2 the b term corresponds to the ordinary pair bound.
The raw cost before exceptional rounding is at least
2d+.49g, as is the cost at the rounded site since there
.51g=1.01d+C+.99. The b cost is the minimum of the
individual bound and 2d+floor(g/2)-1. For the latter
use the pair strategy. For d>=2 use a pair whenever
g>2d, otherwise individual testing. The hit and miss
subproblems satisfy the b cost bound by induction, using the
one-defective row at d=2 as checked below. For the raw
and rounded costs use 1/4+2^(-.49)<1.

At fixed d, savings change by zero or one per added good.
The rounded site has raw neighbors 0,1 and two-step
neighbors -1,2. At fixed g the preceding row has raw
saving one or two higher (two at phase 99), so positive
savings increase by at least one going up. At the rounded
site the preceding row has saving at least two. These
facts give restoration, both monotonicities and downward
transfer. Two more goods raise positive savings by at
least one for either term. At g=1 the individual bound is
tight and beyond 3d the b term gives a saving.

For d>=3 the pair recurrence in savings requires

    S(d,g) >= min(1+S(d,g-2), S(d-1,g)-1),

where the second index here denotes goods. For g=2 use
the hit term directly. The b term in the preceding row
is at most S+1. A rounded preceding term is at most one.
So failure of the hit bound needs phase 99 and raw s>=1
with S=s. Then the raw two-step predecessor is s-1 at
phase 97 and its b is at most S-1, proving the miss bound.

For d=2,g<=4 individual testing meets the recurrence
via the hit term for g>=2. For g>=5 the b cost increases
by one in two steps and the other cost by at most one,
so the miss term suffices. Here downward transfer uses
ceil(log2(g+1))<=1+floor(g/2) for g>=5 for the b cost,
and ceil(log2(g+1))<=2+.49g for the other cost. The
first follows at 5 and 6 and by doubling every two steps.
For the second use log2(g+1)+1<=2+.49g at 5 and compare
derivatives thereafter. Monotonicity from d=1 follows by counting.
The one-defective row itself satisfies the comparisons
by binary search. This example concerns just these scalar
rules. In particular it need not satisfy sharper upper
bounds far into the sparse regime.

## 4. Verification

Run python -B -m unittest test_vertical_forests test_ternary_runs
test_saving_grid on one line. The new checks include 96
small exact comparisons for the contraction, 53,760 choices
of a separated two-label miss in three-triple forests,
and the numerical rules for 1<=d<=520 and 1<=g<=1040
at C=1. There are nine marked cells in that triangle and
the maximum path score is one. These tests do not certify
the unbounded arguments. This draft uses the earlier project
notes and the isolated-pair proof credited in the paper.
No priority claim.
