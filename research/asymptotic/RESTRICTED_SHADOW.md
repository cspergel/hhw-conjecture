# Adding one defective while requiring a pool hit

Unreviewed AI-assisted research draft. We extend the exact
[capacity edge](CAPACITY_EDGE.md) to arbitrary overlaps. No
claim of priority. The general cutoff remains open.

## 1. A restricted upper shadow

Write h(S) for optimal worst-case adaptive OR height on a family
of words, identified with their defective sets. On a ground set of
n labels take any nonempty family S of (d-1)-sets with n>d>=1.
Fix any Q of size at least two. Form

    L = {W union {y} : W in S, y outside W, (W union {y}) meets Q}.

Then h(L)>=h(S). The labels and queries need no symmetry.

**Proof.** Induct on h(L). Each W admits at least two distinct
extensions, since either W hits Q and at least two labels remain,
or every member of Q is available. Thus height zero is vacuous.
Take an optimal first query R for L. Write S+ and S- for the
parts hitting and missing R. Ignore empty parts.

All restricted extensions of S+ lie in the hit child. Induction
therefore bounds h(S+) by h(L)-1. For S- there are three cases.

* If R meets Q, add one fixed y in their intersection. Every
  resulting word hits R and Q. This embedding preserves height
  because y was constant good and becomes constant defective.
* If R avoids Q and n-|R|>d, use the induction hypothesis on S-
  with R deleted. Its restricted extensions lie in the miss child.
* Otherwise R avoids Q and at most d labels remain. Every W
  in S- occupies all but at most one of these labels and hence
  hits Q. Add any fixed member of R to embed in the hit child.

So h(S-) is also at most h(L)-1. Asking R on S proves the
inequality. Two bounds may use the same child because we only
need their maximum. A constant R on S can be skipped.

In equality every optimal root on L is a genuine optimal root on
S. Moreover for each y in R intersect Q, the whole subfamily of
S avoiding y has height at most h(S)-1 by adding y. In particular
if deleting any one Q member leaves the old height unchanged,
every optimal root on L avoids Q. Size two is essential: on
three labels all singleton inputs need two tests, whereas
two-sets required to contain label 1 need only one.

## 2. Overlapping positive clauses

Let P be any conjunction of prior positive rows, even overlapping.
Use H(P,d,n) for the height at total d. Assume each instance under
discussion is feasible, omitting vacuous branches. Since adding
a defective preserves every row, section 1 gives

    H(P plus Q,d,n) >= H(P,d-1,n),    |Q|>=2, n>d.

Taking Q to be the whole ground set gives ordinary fixed-population
monotonicity with the same prior constraints. Adding a free label
therefore costs at most one test by testing that label first.

Also adding a label x and enlarging Q to Q+x raises H(P plus Q,d,n)
by at most one. On a miss of x use the old strategy, and on a hit
use H(P,d-1,n). Padding x as good proves the other direction.
This works even if x enlarges **several** old rows with a common
intersection of at least two labels. Use that intersection as Q
and let P consist of the untouched rows. The restricted extensions
satisfy every enlarged row before x is added.

## 3. Exact hit budgets at a rise

Suppose H(P,d,n)=t and H(P,d,n+1)=t+1 with the added label x
free. Let Q be any optimal opening of size at least two. Then

    H(P plus Q,d,n) = t-1,
    H(P plus (Q+x),d,n+1) = t.

Indeed the old hit fits t-1. On the larger problem test Q+x.
The miss is the old miss, so the enlarged hit needs at least t.
The enlargement bound proves both equalities. This includes a
crossing pair with **no free labels in the query**.

Here is an inverse form. Hold the contact set U inside the prior
rows fixed. Among openings consisting of U and s outside labels
with |U|+s>=2, take the least s whose miss fits t-1, allowing
an impossible miss. The miss removes U and s labels, subtracts
U from every old clause and retains d defectives. Thus its
capacity can be computed with the reduced prior rows alone.
If any such opening is optimal then this smallest one is too,
since decreasing s restricts the hit family. Both exact budgets
apply at every intervening size. This is an equivalence test
for a proposed contact pattern, not a guarantee that it works.

**Example.** Take five defectives on 13 labels with disjoint
positive rows of sizes four and three. Height is 11 and rises
to 12 at 14. Testing one member of each row gives children
of height 10 and 10 on 13 labels. On 14 labels add the new
label to this crossing test. The hit height is 11, as predicted.

Run python -B -m unittest test_restricted_shadow. The unrestricted
small-family test covers every n through five, all admissible d,
every nonempty S and every Q of size at least two, including
equality checks. A second test enumerates pairs of consecutive
layers induced by positive clauses for n=3 through 5. It found
no all-internal optimal nonsingleton root at a rise in that range.
The separate 13-label example uses the grouped search from
[Two base defectives](TWO_BASE.md) with the total weight set to five.
