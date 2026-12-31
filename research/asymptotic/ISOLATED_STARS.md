# Isolated triples after covering short tests

Unreviewed AI-assisted research draft. We strengthen the selection
in [Linear triples](LINEAR_TRIPLES.md) at a slightly earlier depth.
This does not prove the cutoff.

## 1. Statement

Use the same setup, including the mixed-history version with
R=(g-z)/k in [2,4] and w>=.3005 z. Use instead

    c=1.38-.32R,   t=ck+O(1).

For all hits take the first floor(ck) queries. At this depth
one witness per row and arbitrary filling still give multiple
completions. Work with the residual t hit rows, setting the three
initial rows aside. Take a minimum set C of labels meeting all
rows of size one or two. Delete all rows meeting C.

Call a remaining triple isolated if it intersects no other
remaining triple. Match as many isolated triples as possible to
distinct remaining rows of size at least four along intersections.
Let b be the number of unmatched isolated triples. Then

    2b + (50/3)|C| > t.                                    (1)

Equivalently b is the maximum over sets of isolated triples of
their size minus the number of large neighbors, by Hall's theorem.
For any choice of one witness per large row, at most the matching
size of isolated triples can be touched, since they are disjoint.

Fix C defective, one such witness per large row and one per
nonisolated triple. Finally fix one per initial row. At least
b-3 disjoint triples remain intact as the only positive conditions
besides fixed labels and the total. Each fixed defective costs
at least one distinct row if we skip rows already covered. One
can also keep fewer triples by fixing one witness per discarded
triple. With b' retained triples there are at most t+3-b' fixed
defectives, leaving at least k-t further defectives beyond one
per retained triple. Thus these restrictions are feasible.

## 2. Blocks

Suppose (1) fails. Pin C to ones. The deleted rows number at
least |C| by minimality. Use the matching above to make blocks
of one triple and one large row, shortening the latter to four
through a shared label. Shorten other large rows to four.

On nonisolated triples take a spanning star forest with no
singleton components minimizing the sum of squared component
sizes. Such a forest exists since an inclusion-minimal edge
cover consists of stars (no edge has two nonsingleton-degree
endpoints). In a star with at least three leaves no two leaves
are adjacent in the original graph, since they could split off
as an edge. Hence at most three leaves occur, using distinct
center labels. With two leaves use distinct contacts when
possible. Otherwise both use the same label.

Use the fixed-weight splitting inequality of Linear triples
to separate all incidences except these specified contacts.
For the three initial rows take one witness each and split
these singleton occurrences off too. If already hit by C they
may be omitted. Add dummy disjoint fours on unused labels to
fill any slots lost by replacing deleted rows with |C| pins.
There is space since 4c<=2.96<1+R. Each change can only reduce
the count. Besides isolated triples, pins and free labels the
blocks are as follows. Z gives trial odds in thousandths at
R=2, in the order of the three corners below.

| block | rows | example | Z |
|---|---|---|---|
| edge | 2 | abc ade | 285,244,275 |
| two leaves | 3 | abc ade bfg | 285,243,274 |
| three leaves | 4 | abc ade bfg chi | 275,237,265 |
| common center | 3 | abc ade afg | 346,282,333 |
| four | 1 | abcd | 239,215,229 |
| matched four | 2 | abc adef | 288,245,277 |

## 3. Entropy check

Write B=b/t, S=|C|/t. The failure region is the triangle
with vertices (0,0), (1/2,0), (0,3/50). For each vertex and
R=2,4 put all remaining rows in one block type. Use Z=234
at R=4. For each block including unpaired triples, let m_j
count weight-j satisfying words and take frequencies proportional
to m_j (Z/1000)^j. Fill remaining weight on free labels.

The exact lower bounds in test_stars_reserve.py exceed the
remaining height rate 2.399+.3005R-c by more than .002 at
all 36 corners. The log routine extracts binary digits by
repeated squaring, rounding the mantissa down each time, so
the output is a lower bound. The test also enumerates every
block polynomial. Interpolate counts per k first within the
triangle, then between block types by their shares of remaining
rows, then between R endpoints at fixed shares and B,S.
Mass, size and defective counts are linear at each step.
Concavity and integer rounding as in Linear triples give the
contradiction. A bounded number of extra pins or rounding
changes are absorbed by the strictly interior free counts.

Run python -B -m unittest test_stars_reserve. See also
[First contact](FIRST_CONTACT.md) for a continuation bound.
The guaranteed b can be too small for that bound.
