# One running charge and a terminal count

Unreviewed research draft with AI assistance. This is a different
policy from [Port stars](PORT_STARS.md). It uses no special four-sets.
It trades two of the three running charges for a count at the stop.
No assertion that the trade improves every prefix is intended.

## Result

Use the hypotheses and notation of [Zero cycles](ZERO_CYCLES.md).
For 2d<n<=3d and a correct adaptive OR tree of height T<=n there
is a feasible prefix with

    T >= n - .172 sum_{i in W} z_i - .168 C - O(sqrt(n)).

* W contains only tests of exactly two remaining items, one private
  in a white triple and the other free, before any preparation. Here
  free means in no active clause. Each charge ends that white mark.
  A triple may later become isolated and obtain a new mark.
* C counts triples at the stop whose three items are ports of
  three distinct paths with at least one of those paths ending
  outside. Count the original paths before expanding the kernels.

The estimate depends on the conditional mean, packet, layer and
first-touch results used in Zero cycles. The finite calculations
below do not establish sublinear bounds on either term.

## 1. Endpoint choice

Use B=-log2((1+sqrt(5))/4), delta=1-2B and e=.023. Change the
outside-end premium r to

    r = delta/2 = 1/2-B.

Then .19424 <= r <= .19425. This exactly covers booking a newly
free edge at high because a-1=1+2r for a=3-2B. There is no premium
on cycles or returns. Use low prices and disjoint light clauses as
in [Light pairs](LIGHT_PAIRS.md).

The choices for outside ends in [Open paths](OPEN_PATHS.md) still
pay. In particular a join or extension does not increase the number
of outside ends, a consumed end pays any four-set release e, and
the worst singleton miss costs at most r-B<0 at high. All
shortening and booking inequalities in Light pairs continue to
hold with the smaller r. In the shortening argument a return or
cycle now costs zero even if the old path was a return. In particular
the private triple and private four-set proof uses r+3e<delta.

## 2. Shared items

Try a paid direct hit at any tested shared item after skips and
redemptions. Here 3r+e<2B. Two incident pairs, a pair and a
triple, two four-sets, or a triple and a four-set all pay by the
exposure table of Open paths, since even 2r+3e<2B. At two
triples, fewer than four ports among the four remaining incidences
cost at most 3r+e. Therefore an expensive item must belong to
two triples whose four other positions are all ports.

In that case replace one triple by the pair on its other two
positions. Prefer removing the white triple if present. Its new
pair can be light by disjointness. For a black triple use a black
pair. No outside end is created and all returns and cycles are
free of premium. The other triple retains its two ports, is black,
and now contains the tested label privately.

Two expensive tested items cannot belong to the same triple since
each requires both other positions to be ports and is itself a
direct intersection. Their preparations can be made simultaneously
and the tested pair added at unit cost as in Zero cycles. For just
one expensive item the nonshared rules apply after preparation.
In particular no such preparation can lead to the white charge.
At z=0 use a direct fixed hit without preparation.

## 3. A private triple item and a free item

Write s=(1-z)/z for z>0, with all excesses in this section divided
by z. A black triple with no light neighbor admits the discounted
residual pair on a miss as in Light pairs. With a light neighbor
the hit and miss bounds there become

    r-s,    s-delta+r = s-r.

The minimum is nonpositive at every weight. This is the reason
for choosing exactly half of delta.

For a white triple first try a miss. On an isolated triple book
the surviving pair to get s-e. Otherwise use the light residual
pair for an upper bound s-delta+r=s-r, including the possible
four-set recoloring. If the miss does not pay, another option is
to require the tested pair, change the white triple to black,
and mark the new pair light. This transfers the discount. The new
pair is disjoint from all surviving light clauses. The old triple
is no longer isolated. Low excess is zero since the blackening
costs one and the new pair costs zero. High excess is r-e<.172.
Take the cheaper option. Either choice ends the white mark.

Record only positive actual excess in W. For isolated triples
this requires s>e and for the other white triples s>r. All tests
in W are ordinary nonshared pair tests, including after deleting
fixed goods. The smaller prices only reduce H-L. The stopping mean
uses the terminal restrictions in Zero cycles, not the prices.
Consequently the same protection of goods, bounded slope changes
and O(sqrt(n)) reoptimization estimate apply.

## 4. Terminal correction

Keep the terminal restrictions and the same mean as Zero cycles.
For a separate m-cycle opened by first touch **keep the old
terminal allowance** m-2+2(.305) on the residual free path, even
for the literal edge left by a triangle. It is paid from the
original cycle's m units by a-1+m-2+2(.305)<=m. These paths
are separate from all other components.

For ordinary free paths the inventory has no literal single edge.
For length at least two use the kernel recurrence of
[All lengths](ALL_LENGTHS.md). At the exact root p, q=1-p, the
normalized mass of a three-edge path is

    8(p^2+2qp^2) = 1/(2q^2) = 2^(-2r).

The two-edge mass 4(p+qp^2) is larger. The recurrence is convex,
so both ends together suffice at every length. Do not round p
down for the three-edge equality.

For paths with ports, use the random-order comparison of Zero
cycles section 3 with the following modification. Give each
triple counted by C an extra .168 at the terminal comparison
only. The return replacements of that draft do not change C
since a replaced triple has only two ports on the same path and
no third port. No other path is touched by that replacement.

Expand to one- and two-edge kernels first, then use p=.190983
as a rational lower bound on the expanded events. Use the symbols
k,d,h,i,u of that calculation locally. In particular d now counts
one-edge dangling paths at the vertex. Cases with d=0 keep the
previous bounds. The unused outside half of a two-edge dangling
path still supplies the factor 1.002 because

    2^.194 sqrt(4t) > 1.002,    t=p+qp^2.

This leaves the paired weak-vertex calculation intact.

For d>0 use the old adjusted local factors with r rounded down to
.194. Raise to power 500 to make all tests rational. The only
triples (k,d,h) whose product over ranks falls below one are

    (0,3,0), (1,1,1), (1,2,0), (2,1,0).

In each case i=u=0, all three ports are on distinct paths and
there is a dangling path. This was also true before the expansion,
since the expansion changes only lengths. Multiplying each local
factor there by 2^.168 suffices. See test_vertex for the full
enumeration. Thus a single correction .168 C covers every expanded
term. No charge is made at any intermediate visit to such a state.

The exterior log count after imposing the terminal weight now
loses at most .168 C more than the high prices, up to the usual
error. The packet and contraction comparisons do not change.
Combining with sections 1-3 proves the displayed conditional bound.

## 5. Why the terminal step matters

A triple with three one-edge arms to private outside items has
mass

    (1-q^2)^3 - (pq)^3.

The subtracted outcome is the only way to satisfy all three pairs
while failing the center. This probability is strictly below
2^(-4-3r), as checked at an upper rational value of p in
test_gap_real. This is the component discussed earlier in
[Delayed pairs](DELAYED_PAIRS.md). Thus simply omitting the
terminal correction from this product calculation is invalid.
There is no implication that the true minimax cost is too small.

Run `python -B -m unittest test_balanced_ends test_zero_cycles test_light_pairs`.
