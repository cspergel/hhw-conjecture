# Even cycles at the fifth query

Unreviewed AI-assisted research draft. Conditional on the early
rise in [Next forest](NEXT_FOREST.md), retain all its assumptions,
including the local exclusion of tight excess four. Use its notation

    X=xab, Y=ycd, Z=zeu, L=xy, U=azw, S=s123, s in {b,c,e,w,4}.

After a fourth hit V the seven rows form a forest, and the
remaining budget is h-1. A fifth query W exists since one
witness per row leaves many completions.

## 1. A finite check

If |V|>=3, **W avoids shared labels and takes at most two
private labels per component, in opposite color classes if
two**. Thus every simple cycle introduced is odd. This still
allows W to be fresh.

On a hit of W there are h-2 tests left. For a shared label
in W fix it defective and remove W and the two incident rows.
Choose m disjoint edges of the remaining forest, fixing their
shared labels defective. Put l=2+m.

For two private labels in W in the same component take the
unique path between their rows, possibly just one vertex.
With W this gives a cycle of length c equal to one plus the
number of path vertices. Require consecutive cycle labels
positive as pairs, with c=2 meaning one pair. Remove the
cycle, choose m matching edges as before and put l=floor(c/2)+m.
Additional contacts of W are irrelevant to this restriction.

In either case let E be the sum of size minus two over rows
left outside the removal and matching. Project the remaining
forest edges. By [Mixed histories](MIXED_FOREST.md) the base
and normalized budget are

    k-5+l,    h-11+2l.

Indeed K=1 and x=5-l. Equivalently in the cycle case subtract
1+(c mod 2) and then 8-c-2m from h-2. As in Next forest:

* l=4 gives h-3 below F(j,g). No larger l is possible.
* l=3 gives F(i,g), impossible for E>=3 by D(i,g)=.995<3a.
* l=2 gives F(k-3,g), impossible for E>=4 by hypothesis.
* For s=w, |V|=3, l=3, even two remaining disjoint triples
  are impossible. Tightness at (i,g) would give tightness at
  (i,g-1) by padding and F(i,g-1)=F(i,g), excluded in Next forest.

Run python -B -m unittest test_fifth. For V of width four
the check uses all 71 contact choices (nine each for b,c,e,w
and 35 for 4). For width three there are 31 (three for w
and 28 for 4), using the required S contact. For every shared
label and every private pair giving even c, some matching
suffices. Width five is checked too. For larger widths reduce
to four retaining all old contacts and up to two designated
fresh labels in V. The graph stays the same and excess can
only increase on restoring width. Even c means the two old
rows have the same color, so the result follows by pigeonhole.
For width two the check leaves c=2 examples in both w and 4.
These are failures of the exclusions, not feasible strategies.

## 2. A stronger link restriction when s=b

Here two disjoint positive triples at base (j,G), with a
positive pair joining them, cost exactly h-1 for G=g-3,g-2.
Unlike [Reversing the links](REVERSE_LINK.md) no additional
positive pair row is needed.

On the first three hits strengthen S to the triple b12 and
project b by [Star lift](STAR_LIFT.md). This merges X and b12
to P=xa12, leaving Y,Z,L,U at j+3 defectives within h-1 tests.

Now try to solve the unlinked P,Y,Z at (j,g) within f+3=h+1,
forbidden by the excess-four assumption. Open xy. Its miss
leaves two triples and a pair within h more tests by case A
of [Ordered codes](DYADIC_EDGE.md) at (j,g-2). On its hit
test azw. Two hits fit by the projection. A second miss
leaves x12 and Y linked by xy, plus the isolated pair eu at
goods g-3. Thus the linked triples alone must cost more than
h-2 by pair reinsertion. Ignoring the link and padding from
g-2 gives the matching upper bound h-1. Monotonicity gives
the same equality at g-2. At either population an optimal
opening on the two unlinked triples cannot meet both, since
its hit would include this full-height linked family.
