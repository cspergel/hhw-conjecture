# The early rise forces a four-label third test

Unreviewed AI-assisted research draft. We narrow the early-rise
exception in [Moving a crossing](SHIFT_LINK.md) section 5 and
explain a limitation of simultaneous optimal openings. Neither
the remaining configuration nor the asymptotic cutoff is settled.

## 1. Setup

Use [Crossing pairs](CROSS_MIN.md) and [Moving a crossing](SHIFT_LINK.md).
Write j=k-1, h=F(k,g), f=h-2=F(j,g), and assume the same absence
of tight excess four nearby. Consider case A with a crossing xy,
a follow-up triple U meeting R, and the early rise F(j,g-1)=f.
Here R is the triple left over after the original xy miss and
pair contractions. U is the entire second query, since four or
more labels are excluded in Crossing pairs. For the actual height
T of a positive four-pool at (j,g-3), the early rise forces

    T = f+1.

We use this strict obstruction on both branches of U. All the
bounds below count actual tests unless explicitly normalized.

## 2. The second query must make two contacts

For original rows (4,3), the contact with R is in the four-row.
The other two labels of U are outside both rows. On an xy hit
and U miss the rows become linked triples with budget h.
For original rows (3,3,3), R is the third row. If U touches R
only, the same branch leaves linked triples with budget h
after contracting the shortened third row. In either case
project both link endpoints by [Star lift](STAR_LIFT.md).
The result is a four-pool at (j,g-3) within h-2=f tests,
a contradiction. All projections here keep the goods count.

Thus up to symmetry the rows, link and follow-up must be

    X=xab,   Y=ycd,   Z=zeu,   xy,   U=azw,

where w is outside the original rows. There are k+3 defectives.

## 3. After both hits

The next query S exists and must have exactly four labels, at
least three outside the displayed configuration.

After the two hits the budget is h+1. Fix x,z defective to
leave Y, or y,z to leave X, or y,a to leave Z. In each case
the remaining triple at (k,g) costs at least h+1 by contraction.
Thus S avoids x,y,z,a. By any of these restrictions it can
touch at most one label of the surviving triple: requiring a
queried pair there positive would retain the full budget.
If S has five or more labels select five. On their hit, one
surviving triple and the five-set are disjoint or meet once.
Merge at the contact if present. The resulting excess four
at (j,g) has normalized budget h-2=f, impossible.

For the other direction fix y alone. This leaves X,U,Z.
Project a then z to obtain the five-pool xbweu at (j,g)
within h-1=f+1 tests, hence tight. If S takes two members
of this five-pool, impose positivity of their pair on the
S hit before projecting. The pair avoids the projected labels,
and now the five-pool could be solved on that restricted family
in h-2 tests, below the pair bound. Thus at most one is taken.
If S has size at most three, use its miss after fixing y,
then project a and z. Both contacts remain, even when w is
removed and U becomes az. The resulting pool has at least four
labels and costs at most h-2=f. Shortening to four and padding
outside goods gives T<=f, impossible.

To see that S touches at most one of b,c,d,e,u,w, fixing z
then projecting x,y similarly excludes two in abcd. This
leaves only a contact in c,d together with one in e,u,w.
Call the first c by symmetry. With e or u, say e, require
the consecutive pairs of the cycle a,x,y,c,e,z,a positive.
They witness X,xy,Y,S,Z,U. The [cycle bound](VERTICAL_FORESTS.md)
requires 1+F(k,g)=h+1 tests after the S hit, against h.
With w, use a,x,y,c,w,a and require a disjoint pair inside
Z positive as well. The five-cycle and pair together cost
at least 2+1+F(j,g)=h+1. This covers all contacts.

## 4. One more step for a contact in X, Y or Z

If S takes v in b,c,d,e,u, follow its hit. Fix the two labels
from section 3 that leave v's triple. Known positive are now
this triple and S, sharing only v. Fixing v defective as well
leaves the ordinary problem of cost h, the whole remaining
budget. Thus the next query V avoids all three fixed labels.
It has size at most five: a six-hit on the ordinary restriction
would give a tight six-pool at (j,g).

In the two-fixing restriction, instead project v, merging
the triple and S to a tight five-pool at (j,g). As above the
V hit cannot include two labels from that pool. A miss of
size at most three would leave at least a four-pool after
projection, of height at most h-2 at goods g-|V|, again
contradicting T. Thus V has size four or five. This argument
does not cover contact only in w or a wholly fresh S.

## 5. A limitation of the shifted case

Separately assume the shift hypothesis of Moving a crossing
and use its P, q', g and f. On this unlinked P, all singletons
and all pairs are optimal openings. Indeed fixing any label
defective costs at most f+q'-1 further tests by section 3
there. A singleton miss costs at most f+q' by padding and
restoring a shortened row. A pair hit needs only one more
test to identify a defective in it, and its miss restricts
a singleton miss. Both budgets give the optimum f+q'+1.
Thus multiplicity of optimal openings by itself is weak.

There is a more specific restriction inside a triple hit.
Let Y be an incident triple, with y,z distinct members and
x the opposite endpoint. After xyz hits, the height is f+q'.
For P=(5,3) with Y the triple, the only optimal queries of
size at most two containing x are xy and xz. Indeed x alone
or with an outsider or the last Y member could miss, forcing
yz positive. Contract yz and the remaining four-pool costs
at least f+1 by the missing shape bound at g-2 and padding.
Including the contraction retains f+2, too much. Taking x
and another five-row member instead permits imposing both
their positive pair and yz on the hit, again retaining f+2.
Finally xy and xz work by symmetry of the linked budget,
and on their miss the third label is defective and the
remaining four-pool at g-2 costs f+1.

Run python -B -m unittest test_shadow_equality test_shift_link.
Tests check contacts, cycles and small families. The infinite
implications above depend on the stated prior lemmas.
