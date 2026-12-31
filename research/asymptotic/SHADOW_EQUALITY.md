# When adjacent weights cost the same under positive constraints

Unreviewed AI-assisted research draft. This extends the equality
test of [Hu, Hwang and Wang, Theorem 3](HHW_SOURCE_NOTE.md)
to systems of positive pools. The proof uses the
[restricted upper shadow](RESTRICTED_SHADOW.md) and arbitrary
mixed OR queries. No claim of priority.

## 1. Equality with prior rows

Let P consist of p positive rows, possibly overlapping. Let b(P)
be the maximum number of rows one can select so that each has
a member not in any other selected row. Use zero for the empty
system. With 0<d<n suppose both layers d-1 and d are feasible.
Write H for minimum worst-case OR height. Then

    H(P,d,n) = H(P,d-1,n) = t  implies  t >= n-1-b(P) >= n-1-p.

Thus a saving of more than b(P) relative to individual testing
forces strict increase. With both endpoint layers feasible and
0<=l<=d, this gives

    H(P,d,n) >= min(n-1-b(P), l + H(P,d-l,n)).

All intermediate layers are feasible by adding labels. Below
the first bound, iterate strictness using fixed-population
monotonicity. The bound can be sharp with p forced singleton
labels and a dense remaining ordinary problem.

## 2. Proof by following equality

Take any optimal opening R on the upper layer. The lower hit
family has height at most t-1 by restricted shadow applied with
the whole ground set as the extra pool. Equivalently, all its
one-item extensions are in the upper hit child. For the lower
miss family, adding a fixed tested label embeds it into that
same hit child. Hence R is optimal also on the lower layer,
and at least one lower child needs t-1. Height zero cannot
occur in equality because any lower word has at least two
distinct extensions.

When R has at least two labels the lower miss, if nonempty,
costs at most t-2. Indeed its words times a binary choice of
which of two queried labels to add are in the upper hit child.
The independent binary choice costs one additional test even
under mixed probes, by [binary projection](FOUR_PRODUCTS.md).
So follow the hit. It costs t-1 on both layers. For singleton
R follow either lower child costing t-1. On a miss delete the
good label and shorten all prior rows, including earlier hit
rows. On a hit keep the row, even for a singleton. As long
as the new population is greater than d, monotonicity on the
two child layers makes their costs equal again.

Stop upon reaching d+1 labels, including if that is the initial
size. This point must be reached because height drops each step
and misses remove exactly one label. Write m=n-d-1 for the miss
count and h for the number of hits. On the upper layer precisely
one label is good. Only singleton rows constrain its location.
If they cover s distinct labels, the remaining height is d-s:
only singleton tests distinguish the d+1-s candidates, and all
but one suffice. There are at most h singleton labels from new
hits. From the original rows at most b(P) distinct singletons
remain, since one source per distinct singleton has that surviving
label private among the selected sources. Therefore

    t = m+h+d-s >= n-1-b(P).

## 3. What survives for restricted extensions

For an arbitrary family S of (d-1)-sets and extensions required
to hit Q, |Q|>=2, suppose the two heights are equal. With R any
optimal root on the extension family, each y in R intersect Q
is itself an optimal singleton opening on S. Indeed the y-hit
part lies in the old R-hit part and the y-miss part embeds by
adding y. When R meets Q at least twice, the same independent
binary argument forces the R-hit part of S to cost t-1 and
equality propagates there. Arbitrary R disjoint from Q need
not give this forced direction.

One should not infer ordinary two-test downward transfer just
from a saving under prior rows. Require pairs 12,13,14 positive
and let item 5 be free. With three defectives among five items
there are seven inputs. Test 1, then if positive locate the
two remaining defectives among four. This naive plan uses
four tests, but testing 2,3,4 individually suffices: if all
three hit the answer is known, and otherwise 1 is defective
and the total determines 5. Thus height is three. With two
defectives on the first four labels, 1 is forced and there
are three candidates for its partner, so height is two.
The drop is one despite a saving on the larger problem.
This example does not meet the stronger saving threshold
of section 1.

Run python -B -m unittest test_shadow_equality. The finite
check enumerates pairs of feasible layers from positive rows
through five labels, keeping one presenting system per pair.
It also checks the counterexample and the forced hit rule.
