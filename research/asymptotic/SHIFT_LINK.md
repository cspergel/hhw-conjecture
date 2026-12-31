# Moving a crossing back one column

Unreviewed AI-assisted research draft. This sharpens the two
cases in [Ordered codes](DYADIC_EDGE.md) section 3. It also
applies to the opposite contact choice in the second case.
Neither the full crossing obstruction nor the cutoff is settled.

## 1. A general rule about unused budget

Work at fixed defective count with arbitrary old positive rows.
Vary the population by adding free labels. Suppose a query Q
of size at least two has miss height at most t-1 and hit height
b<=t-1, with both branches feasible and at least one good.

Then up to t-1-b extra labels can be added without exceeding
height t. Include every added label in Q. The miss is unchanged,
and by [Restricted shadow](RESTRICTED_SHADOW.md) each enlargement
of the positive query costs at most one on the hit. If the
original height was optimal, all these heights are equal by
padding. This works with arbitrary contacts.

## 2. The linked and unlinked costs

Assume the crossing setup in [Crossing pairs](CROSS_MIN.md),
with a selectable follow-up triple U, j=k-1, f=F(j,g)=h-2,
and no tight excess four at the nearby bases. The construction
in section 3 there gives a list P of q' disjoint rows of excess
four at (j,g), with a link xy between distinct rows. Let C(G)
be the height on P at (j,G) minus q', and L(G) the same quantity
with the extra link required positive. Do not subtract another
unit for the link.

Let B be (4) if U meets R, or (3,3) otherwise. Write M(G) for
the height of B at (j,G) minus its own row count. There are
ample outsiders for all bounded changes below. We have

    L(g) <= f-1,   M(g-2) >= f,
    C(G) <= 1 + max(L(G), M(G-2)).

Indeed the first bound comes from projecting the two hits.
The second follows because otherwise the opening xy gives
tight excess four. On a miss, contracting the isolated pairs
or reinserting them gives exactly the reduced cost in the
last inequality. Throughout, F(j,g-2)=f-1.

**Shift rule.** If M(g-3)<=f-1, then

| Normalized cost | g-1 | g | g+1 |
|---|---|---|---|
| Ordinary F(j,.) | f-1 | f | f |
| Unlinked C | f | f+1 | f+1 |
| Linked L | f-1 | f-1 | at most f |

Also M(g-2)=f. At g the enlarged link xyz with z an outsider
has normalized cost exactly f, one more than xy.

To prove this, pad one outside good in the linked strategy
and open with xy at g-1. Both branches fit f-1 after normalization.
Thus C(g-1)<=f. Since F(j,g-1)>=f-1 and P cannot be tight,
equality holds and F(j,g-1)=f-1. Restoration and the same
exclusion give C(g)=f+1. In particular xy is optimal at g-1
immediately before a rise. The exact hit budgets of Restricted
shadow give L(g-1)=f-1 and the claimed value for xyz at g.
Monotonicity gives L(g)=f-1. Restoration from g-3 gives
M(g-2)<=f, hence equality. At g, xy now has hit cost f-1
and miss cost f. It is optimal with one spare test on its hit.
Section 1 extends this budget to g+1. Since P is not tight
there, F(j,g+1)=f. The last linked upper bound is restoration.

## 3. Every third label has the same cost

Under the shift hypothesis, at g **every** query xyz with
z distinct from x,y is optimal on P. Its hit has normalized
height f and its miss at most f-1. In particular asking z
alone after this hit is optimal, even for z inside P.

For the miss, remove x,y first and then z. If z was internal,
replace it in the old rows by a spare outside label. Requiring
a hit on the shortened rows is at least as restrictive as
requiring a hit on these restored rows. Thus the previous
miss strategy with goods g-3 and normalized cost at most f-1
suffices. Consequently the hit needs at least f by C(g)=f+1.

On the hit test z. If good, the remaining height is given
by L(g-1) or bounded above by it, restoring any shortened
row by a spare as before. If z was an outsider and is defective,
the old rows remain at one fewer defective on one fewer label.
Restricted shadow applied to xy at g-1 bounds this height
by the unnormalized linked height there.

If z is internal and defective, its row disappears. The
remaining rows at base (j,g) cost at most f+q'-1. Indeed
this holds when deleting either incident row, by fixing its
endpoint defective in the linked problem at g. For an
unlinked row, the same bound follows by shortening and
relabeling the remaining rows after deleting an incident
row of minimum size. Here are all possibilities, with the
first two sizes incident to the link.

| P | Delete a smallest incident row | Delete an unlinked row |
|---|---|---|
| 5,3 | 5 | none |
| 3,3,4 | 3,4 | 3,3 |
| 4,4 | 4 | none |
| 4,3,3 | 4,3 | 4,3 |
| 3,3,3,3 | 3,3,3 | 3,3,3 |

These exhaust the partitions of excess four with two marked
rows, up to order. All branches after testing z therefore
fit the required budget. In fact any informative query
containing xy has optimal total cost if its hit can be
solved in normalized f, since its miss is no harder than
that of any contained xyz when it has at least three labels.

## 4. Shortening any row recovers tightness at g

Even without the shift hypothesis, shorten any row of P by
one label, retaining the link endpoints. The resulting list
is tight at (j,g). For the proof, first observe that a triple
at (j,g-2) is tight. Indeed an optimal opening on R at
(k,g-2) is a touching pair or a triple. Requiring this
opening positive gives, in the disjoint case, two triples,
one of which can be shortened to a pair and contracted.
In the contact case project the shared label to get a row
of size three or four, then shorten if necessary. In either
case the triple costs at most h-2=f, as required.

Now test xy on the shortened P. The linked strategy still
works on the hit. A miss leaves the previous miss list with
one row shortened by one. Unless a singleton appears, this
is one triple and pairs, solvable in normalized f-1. A
singleton appears only on shortening an incident triple.
In that case fix its remaining member defective and remove
it. The other rows have excess two and are solvable in
normalized f: for a four-pool locate one defective in two
tests and use F(j,g-2)=f-1. For two triples locate one
defective in the first in two tests and use the tight
triple on the second. Isolated pairs can be reinserted.
There is one fewer row to pay for, bringing the overall
normalized cost back to f-1. This proves tightness.

Under the shift hypothesis every such shortened list has
the same actual height at g-1 as at g. Otherwise grow its
shortened row at g using one test, giving tight excess four.
In particular these constrained costs stay flat across the
ordinary rise, even though the original unshortened P rises.

## 5. When the shift is forced

As in Ordered codes, F(k,g-5)=F(k,g-6)=h-2. The proof uses
only the root options on R, so it applies to either contact
choice. Here and below T_r denotes one positive r-pool with
its actual height, including the pool unit.

**Case B: F(k,g-4)=h-2.** The shift applies for either B.
The flat run through g-4 forces an ordinary opening of size
at least three there. A selected triple hit gives
T_3(j,g-4)<=h-3. The ordinary value at (j,g-4) is f-2 by
transfer and two more items to g-2. From this tight triple,
add one good and enlarge it, or first insert a disjoint
positive pair and enlarge that pair. In both cases the new
normalized height at g-3 is at most f-1. This proves the
shift hypothesis without requiring a match of contact types.

If U meets R, we also know F(j,g-3)=f-1 by Ordered codes.
Consequently the entire plateau f-1 is exactly g-3 through
g-1, with rises on both sides. The missing four-pool has
normalized cost f-1 at g-3 and f at g-2. Whether a triple
is tight at (j,g-1) is determined by the upper row:

    T_3(j,g-1)=f  if and only if  F(k,g-1)=h-1.

Indeed a tight triple gives an ordinary three-label opening
with miss cost h-2 at g-4 and hit cost f=h-2. Conversely
if F(k,g-1)=h-1 an opening must contain three labels since
F(k,g-3)=h-1. Its hit supplies the triple.

**Case A: F(k,g-4)=h-1 and U meets R.** The shift applies
unless F(j,g-4)=f-1. To see this, Ordered codes supplies
a tight triple at (k,g-5). Transfer gives F(j,g-5)<=f-2.
A further drop would give weighted D<=.0985-5e below eta
at reserve at least three. Thus the drop is exactly two,
and [List transfer](LIST_TRANSFER.md) preserves the triple.

Suppose F(j,g-4)=f-2. If F(j,g-3)=f-1, two-good enlargement
of that triple gives M(g-3)=f-1. If it is f-2, halving the
known four-pool then solving the remaining ordinary instance
gives M(g-3)<=f-1 directly.

In particular if the ordinary rise already occurs at g-1,
then F(j,g-4)=f-1 and the normalized four-pool costs at
g-4,g-3,g-2,g-1 are respectively

    f-1, f, f, f.

Indeed growth from the tight triple at g-5 gives the first.
The shift would forbid the early rise, so the next is f by
restoration. For the last, a tight triple at (j,g-2) follows
by contracting one of the two tight triples there, as proved
in Ordered codes. Augment at the rise. Monotonicity fills
the remaining entry.

## 6. A small warning

For j=2, g=9, f=7 the ordinary row from g-4 to g is
5,6,6,6,7. Both shapes have normalized height 6 at g-3.
At g-2 the four-pool still costs 6 while two triples cost 7.
Thus even this full ordinary plateau and simultaneous tightness
one column earlier do not imply both shapes remain tight.
This is not a weighted minimizer example.

Run python -B -m unittest test_shift_link test_restricted_shadow
test_cross_min. These are finite checks, not a formal proof.
