# Carrying three-way choices across the saving grid

Unreviewed AI-assisted research draft. We turn paths of
[grid marks](SAVING_GRID.md) into constraints on ordinary optimal
trees. We also give a limit of the path method. The asymptotic
cutoff remains open.

## 1. A condition on the deepest leaves

For a nonempty finite family F of possible defective sets let h(F)
be its minimum worst-case depth under adaptive OR tests. Define

    C(F) = max over optimal trees of the minimum number of misses
           on any path of length h(F).

Consider the product of F with b independent blocks on disjoint
labels. Block i has r_i >= 2 distinct possible defective sets.
All choices must be identified. A test may mix any labels.

**Theorem.** The product needs at least h(F)+b tests. If equality
holds, then

    C(F) >= sum_i (r_i - 2).

In particular, if q independent one-out-of-three blocks cost just
q additional tests, there is a single optimal tree for F in which
**every** deepest path has at least q misses. This strengthens
the short all-hit path test in the grid note. It is an existence
statement about an exterior tree, not about every optimal tree.

**Proof.** To remove a block, simulate the product tree until a
query first hits at least one of its possible words on that block.
Fix such a word and skip the query with a positive answer. Earlier
queries missed the block on every word. Later answers can be
simulated using the fixed word and at most one query each. This
works even if the chosen word depends on earlier answers. Every
realizable path must reach this point or the block is unidentified.
Thus removing the block saves at least one test. Repeat for the
lower bound.

Assume equality. Induct lexicographically on (b,h(F)). The empty
block list is immediate. For a singleton F, counting requires
all blocks binary. If a binary block is present, remove it by
the simulation above and apply induction with b-1 and unchanged
sum. Thus assume all sizes are at least three. At the root at most one word per block can be
hit by its part of the query. Otherwise the positive child retains
the whole exterior and b blocks with at least two words each,
contradicting the lower bound.

If the query touches two or more blocks in this sense, choose two
of sizes r,s and take a hit. In those two retain the union of the
selected row and column in their Cartesian product. This is a
single block of r+s-1 distinct words on the union of the labels.
Every other block and F stay free. There are now b-1 blocks and
budget h(F)+b-1, again tight. The sum on the right **increases
by one**. Induction gives the desired tree for the same F.
For example two ternaries become five choices with one test of
overhead. Treating these five as independent coordinates would
be invalid.

Otherwise split F by the exterior part into F+ and F-. On a hit
retain F+ with all blocks. On a miss retain F- with the touched
word, if any, removed from its block. All blocks still have at
least two words.

Both nonempty exterior children now have height at most h(F)-1
by the lower bound. Neither can be empty since then the other
would be F. This is an optimal exterior split. Each child of
height h(F)-1 is tight with its retained blocks, so use induction
there. The required sum is unchanged on a hit and drops by at
most one on a miss, which itself contributes one miss. Attach
arbitrary optimal trees to shorter children. This proves the claim.

The statistic is computable on F alone. At a split giving optimal
height, take the minimum of C(F+) and 1+C(F-), omitting children
of height less than h(F)-1. Maximize over those splits, starting
at zero on singleton families. This follows by the same splicing
argument. The theorem gives a necessary condition only.

## 2. Which paths force this condition?

Write F(d,n) for the full exact layer, t=M(d,n). Start at any
ordinary instance with q=0. Use any sequence of these moves,
with d>=2 and all layers nontrivial.

| Move | Equalities at the current cell | Destination | Change in q |
|---|---|---|---|
| Carry | M(d,n-1)=t and M(d-1,n-1)=t-2 | (d-1,n-1) | 0 |
| Add | M(d,n-1)=M(d,n-2)=t and M(d-1,n-3)=t-2 | (d-1,n-3) | 1 |

Every mark permits either move. In the triangle the add condition
also forces the rest of the mark by downward transfer and
monotonicity. Moves can continue outside the triangle.

**Path bound.** At each destination (k,m) the exterior F(k,m)
with q independent one-out-of-three blocks has height exactly
M(k,m)+q. In particular

    q <= C(F(k,m)),       3^q binom(m,k) <= 2^(M(k,m)+q).

**Corrected proof.** Maintain the stronger family on n+3q
labels of total weight d+q with q disjoint triples required
positive. Allow multiple defectives in a triple. Its height
is at most t+q by induction and at least that by restricting
to exactly one per triple and applying section 1. The induction
starts at q=0. At most one label of each triple can occur at
the root, by that same restriction and the block lower bound.
The exterior part must have at least two labels for carry or
three for add. Otherwise a miss retains exterior height t by
the flat values and monotonicity, and at least two orientations
per triple, impossible with t+q-1 tests left.

For add, select three exterior labels in that query and require
their triple positive. The hit is fixed. This gives the stronger
family at the new parameters in t+q-1=(t-2)+(q+1) tests.

For carry, select two exterior labels in that query and require
their pair positive. After the fixed hit, apply the isolated-pair
lemma of the [project paper](../../paper/HHW.typ) to this pair.
All other constraints are positive and disjoint from it, and
there is at least one good item. The reduced family is precisely
the stronger family with d-1,n-1,q and budget t+q-2, as needed.
Restrict to one per triple only at the destination.

Correction to 0c99da9. The old first-touch argument overlooked
paths where both pair members are defective. The lemma needs
only longest paths and uses a sibling exchange. Maintaining
positive triples avoids assuming that exchange works with
exactly-one spectator constraints. The path bound is unchanged.
See [Vertical forests](VERTICAL_FORESTS.md) for a further
consequence and a limitation.

## 3. A first-test obstruction

There is also an inexpensive filter at the destination. Put
U=3^q, H=M(k,m), and Z=binom(m,k). Some exterior size j in
1,...,m-k and number p in 0,...,q of touched blocks must satisfy

    a = binom(m-j,k),   V = 2^p 3^(q-p),
    max(V a, U Z - V a) <= 2^(H+q-1).

Indeed the miss has exactly V a inputs. The exterior split
is proper by the block bound on each side. This condition
includes mixed tests.

For (k,m)=(2,7), H=5. Counting alone allows q=1 since 63<=64.
But the miss size would have to be 31 or 32. The possible a
are 15,10,6,3,1 and neither 2a nor 3a works. Hence the product
needs seven tests, achievable by solving separately. The test
below verifies H by exact search.

In contrast (2,6), (2,8), (3,9) have heights 5,6,8 and each
absorbs one ternary. There is a simple infinite construction.
For k>=1 and even g>=4 with g>=2k, a layer on k+g labels
with k defectives plus one ternary takes at most 2k+g/2 tests.
For k=1,g=4 use the one-among-five construction in
[Mixed rank](MIXED_RANK.md). For k=1 and even g>=6, binary
search and two separate tests suffice since g+1<=2^(g/2).
For k>=2 induct first on k and then on even g. Test a pair
of exterior labels. A miss costs one plus the bound at g-2,
except when g=2k, where individual testing on 3k-2 labels
plus two tests suffices after the miss. On a hit test one
member and remove a defective, keeping a known good as padding
if needed. Use the bound at k-1,g after these two tests.
At g=2k the result is 3k, which only proves absorption when
M(k,3k)=3k-1. It does not establish absorption at a saving.

## 4. Limits and reproduction

Run python -B -m unittest test_ternary_runs test_saving_grid.
The checks use only the standard library. They include exact
search on the four listed layers, the deepest-path recursion
and all 255 nonempty families on three exterior labels with
one independent one-hot block of size 3, 4 or 5. Fifteen of
the 765 products attain the lower bound. These finite checks
do not verify the general theorem by exhaustion.

The path test has a serious limitation. Starting anywhere in
the triangle through row 320, the synthetic model in
test_saving_grid has maximum q **one**, despite its many marks.
A second synthetic table with bursts of consecutive flat steps
reaches two. Both pass the path counting bound in this range.
No strategies realizing these tables are asserted.
A positive density of isolated marks need not supply long
paths by this argument. Controlling such isolated marks or
finding a move through a falling exterior height remains open.
