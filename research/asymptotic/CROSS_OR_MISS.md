# What a two-item miss forces at an isolated mark

Unreviewed AI-assisted research draft. The [vertical forest
example](VERTICAL_FORESTS.md) separates marks while retaining
positive density. We find a necessary condition on real decision
trees even for the separated pattern in that example. It uses
both answers and a common next query. It does not prove the cutoff.

## 1. The local result

Write F(k,g)=M(k,k+g), where g counts goods. For disjoint
positive pools of sizes B=(r_1,...,r_q), each at least two,
use the following problem at (k,g).

* There are k+q defectives and g goods in total.
* Each pool contains **at least** one defective.
* There are no other constraints. Tests can mix all labels.

Call B tight if the height is F(k,g)+q, with k>=0 and g>0. This is always a
lower bound when the pools fit: require a chosen pair from
each pool positive, then apply the isolated-pair lemma q
times. It removes one label and one defective per pair while
keeping the other label free. The empty list is tight.

Let k>=5, g>=8, t=F(k,g). Consider these values of
t-2i-F(k-i,g-j), with blanks unrestricted.

| i / j | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | | |
| 1 | 0 | 0 | 0 | | |
| 2 | 0 | 0 | 1 | 1 | 1 |
| 3 | 0 | 0 | 1 | 1 | 1 |
| 4 | 0 | | 1 | | |

The upper left is a [mark](SAVING_GRID.md) when g<=2k.
Its immediate vertical successor cannot be a mark. The lower
right contains another flat rectangle shifted by two goods.

**Theorem.** At one or both of (k-4,g) and (k-4,g-2),
at least one of these lists must be tight:

    (5)          (4,3)          (3,3,3).

Thus the targets involve at most nine constrained labels.
This conclusion concerns their optimal heights. It does not
assert that a given strategy literally arrives at one of the
lists with no intermediate restriction or projection.

## 2. Accounting for positive pools

Use the excess e=sum(r_i-2). A tight list can always be
reduced to any smaller nonnegative excess by shortening pools
and removing pairs. Shortening restricts the input family.
To remove a pair apply the isolated-pair lemma. In particular
excess three reduces to one of the three listed forms after
dropping pairs.

If a tight list is nontrivial as a decision problem, a root
query in an optimal strategy touches at most one member of
each pool. Otherwise its hit keeps a chosen pair positive
in that pool, giving the full lower bound after one test.
If F(k,g-j)=F(k,g) for j=0,...,w, with w<g, the query has
size at least w+1 when the pools have size at least three.
Indeed a smaller query can miss, retaining at least a pair
in each pool and the full lower bound. Here and below we
drop pairs before choosing a new optimal tree.

Two rules will be useful. Write h=F(k,g), use pools of size
at least three, and let the query touch p pools.

* **Hit.** If there are at least a>=2 queried labels and
  F(k-1,g)=h-2, a tight list of excess e+a-2 exists at
  (k-1,g). Choose any a queried labels and require that
  subpool positive. In this rule use p for the number touched
  by the selected subpool. Merge the p incident pools with it
  as below. Unselected query labels need no restriction.
* **Miss of a pair.** If the query has size two and
  F(k,g-2)=h-1, a tight list of excess e-p exists at (k,g-2).
  Each touched pool loses one member. The budget h+q-1
  matches the lower bound. Drop resulting pairs.

For the hit rule, each shared label belongs to two positive
pools. Apply [Star lift, section 1](STAR_LIFT.md) to delete
it. This spends one test and one defective and replaces the
two pools by the union of their remainders. The other shared
labels still join the growing pool to separate old pools.
After all p deletions the new pool has size

    a + sum over selected incident pools of (r_i-2).

There are q+1-p pools at base k-1 and the budget is
h+q-1-p=(h-2)+(q+1-p). The lower bound matches it.
The projection is a height comparison and need not preserve
the next root of the original tree. In particular we will
not infer a common query by projecting a tree with Star lift.

All applications below have enough defectives to put one in
each remaining pool, and enough labels since the selected
pools are disjoint after projection. The number of goods
stays positive. We use only queries or selected subpools
of size two and three in these rules.

## 3. Proof of the theorem

Index a list by (i,j) for base (k-i,g-j). Assume neither
terminal cell allows excess three. Higher excess there
is then impossible too.

First, (2,2) cannot allow a tight triple. Otherwise the
width-two flats at (2,2) and (3,2) force queries of size
at least three. Twice using the hit rule with a=3 raises
excess from one to three at (4,2).

Likewise (3,0) cannot allow excess three. Its width-one
flat forces a query of size at least two, so the hit rule
with a=2 would carry three to (4,0).

Start with the empty list at (0,0). Two uses of a=3 on
the top two width-two flats give excess two at (2,0).
After dropping pairs this means (4) or (3,3). At (2,0)
the width-one flat forces a query of size at least two.
Size at least three would give excess three at (3,0).
A pair must touch **two** pools, since otherwise its miss
gives at least one excess at (2,2). Thus only two triples
remain possible, with a test crossing them.

Write the triples as {a,b,c} and {x,y,z}, and take the
hit of {a,x}. Put h=F(k-2,g)=t-4. The budget after this
hit is h+1. Let Q be the actual next test.

**Two restrictions on the same query.** Fix label a as defective.
This leaves only the second positive triple at (2,0).
Its lower bound is h+1, so Q exists, avoids a and is an
optimal opening for this restriction. Fixing x instead
gives the other triple and forces Q to avoid x as well.
In either restriction Q has size at least two and touches
at most one member of the surviving triple.

In fact Q cannot meet both triples. If it contains, say,
b and y, require all four pairs ab, by, yx and xa positive.
This forces both triples, the cross and the hit of Q. By
the [four-cycle contraction](VERTICAL_FORESTS.md), the
remaining height is at least 1+F(k-2,g)=h+1, whereas the
remaining budget is h. Relabeling covers all such contacts.

Now Q cannot be a pair. In one of the two fixed-center
restrictions it avoids the entire remaining triple. Its
miss there gives a tight triple at (2,2), already excluded.
This is where using separate choices of Q for the two
restrictions would lose the argument.

Finally suppose Q has at least three labels. Require any
three of them positive as one pool. In this hit child apply
Star lift at a and then x. These labels do not occur in Q.
The two old triples and the cross become the positive pool
{b,c,y,z}. The selected triple is still required positive.
The budget is now h-2 with k-2 total defectives. If these
two pools are disjoint this is the tight list (4,3) at
(4,0), since F(k-4,g)=h-4. If they meet once, apply Star
lift there too, leaving a five-item pool in budget h-3,
tight at (4,0). Both possibilities were excluded. This
proves the theorem.

## 4. What the condition detects

All nine marks through row 520 of the synthetic table from
[Vertical forests](VERTICAL_FORESTS.md) at C=1 have the
displayed shape. The first is (d,n)=(300,900). No claim
that these values are the actual M is made. The new condition
forces a choice between specific additional heights if that
local pattern occurs in a real table. The earlier scalar
example does not assign heights to constrained problems.

For a terminal list B with total population N and weight D,
the number of inputs is

    sum over sublists I of (-1)^|I| binom(N-sum_{i in I} r_i,D).

Use indexed sublists, including repeated sizes separately.
At all nine synthetic examples, all six candidate budgets
pass this counting test. Thus leaf counting alone gives
no contradiction there. The next issue is the structure
of tight positive pools, even a single five-item pool.

Run python -B -m unittest test_cross_or_miss test_vertical_forests
test_ternary_runs test_saving_grid on one line. The new tests
check the grid and counts, 28 exact cross projections and
326 fixed-center child comparisons, using small instances
with at most seven labels for the latter two checks. These
are checks of ingredients, not exhaustive verification of
the conditional theorem. No formalization or priority claim.
