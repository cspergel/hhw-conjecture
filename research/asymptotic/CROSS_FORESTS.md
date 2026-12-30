# Overlapping cross tests via paths and cycles

Unreviewed AI-assisted research draft. This removes the
consistent endpoint hypothesis of [Cross count](CROSS_COUNT.md)
for a class of graphs, and gives a separate extension for
denser components. The asymptotic question remains open.

## 1. Schedules excluded

Start with all items tested in disjoint pairs. On a particular
path m pairs hit and the rest miss. For each of e more real
tests answered positively, select two endpoints from different
positive pairs in that query. Ignore any extras. Make a
multigraph G on the m positive pairs with these e selected
edges. Include isolated vertices. Parallel edges count with
multiplicity. An endpoint may be selected repeatedly and both
ends of the same pair may be used at different times.

Here are three sufficient conditions. Each row is for any
integer k>=1. A pseudoforest has at most one cycle per
component, allowing a cycle of two parallel edges.

| Items | Defectives | m | e | Condition | Worst depth strictly exceeds |
|---:|---:|---:|---:|---|---:|
| 90k | 30k | 24k | 16k | G is a pseudoforest | 90k+k/2 |
| 900k | 300k | 260k | 130k | subgraph induced by pairs using both endpoints is a pseudoforest | 900k+k/4 |
| 900k | 300k | 240k | 240k | sum over components of max(0,edges-vertices) at most 35k | 905k |

For the last row it suffices that at most 35k vertices have
degree below two. When e=m the excess sum equals the number
of tree components, and each such component has a vertex of
degree below two.

These are path conditions, not fixed schedules required in
advance. The pairing and tests can adapt to previous answers.
The displayed tests account for the full prefix. They may
be interleaved if the path meets these conditions. The
counts below certify feasibility of each completed schedule
and hence every prefix of it. They do not force a strategy
to continue the schedule. Section 5 gives a variant allowing
unrelated intervening queries.

## 2. Minimum at one cycle and isolated pairs

Let z mark doubles beyond the m required defectives, U=2+z.
Write A_r for the polynomial for a path on 2r items, with
every adjacent pair positive. Write C_r for the corresponding
cycle polynomial. Take A_0=1, A_1=U, C_0=2 and C_1=U. For
r>=2 these sequences each satisfy X_r=U X_(r-1)-X_(r-2).
In particular C_2=U^2-2. Explicitly

    [z^j] A_r = binom(r+j+1,2j+1),
    [z^j] C_r = (2r/(r+j)) binom(r+j,2j)    (r>=1).

Indeed the goods form an independent set of size r-j. On
a path remove one gap per consecutive pair of chosen sites.
On a cycle with r+j defectives, mark a defective, cut there,
and divide the resulting count by r+j. The recurrences also
follow from the usual one-vertex recurrence in the goods
variable by taking two steps and reversing coefficients.

**Claim.** For 2 <= e <= m and G a pseudoforest, the number
of assignments meeting the selected constraints is at least,
coefficient by coefficient,

    U^(m-e) C_e.                                               (1)

Equality is attained by one alternating cycle on e pairs
and m-e untouched pairs. In particular this is a bound for
all assignments if the named ORs are the whole queries,
and a lower bound if extras were ignored.

**First reduce each component.** The graph on actual items
includes a matching edge for each positive pair and the
selected edges. A component on r pair vertices becomes a
tree or a connected unicyclic graph on 2r items. Repeated
identical edges can be removed. If this turns a unicyclic
component into a tree, the path bound below dominates the
cycle bound.

For clarity, in the variable x counting goods let P_n and
Q_n count independent sets of paths and cycles on n vertices.
A forest dominates P_n coefficientwise. Join components by
edges to make a tree, then induct on n by deleting a leaf
or that leaf and its neighbor. This gives at least
P_(n-1)+x P_(n-2)=P_n, starting at n=0,1.

A connected unicyclic simple graph similarly dominates Q_n.
For a cycle this is equality. Otherwise delete a leaf,
or the leaf and its neighbor. The first graph is connected
unicyclic, the second a forest or a unicyclic component
and trees. In the latter case join the trees to the component
before using induction. A forest dominates a path and hence
a cycle. Use Q_2=1+2x for the small case. The sum is at least
Q_(n-1)+x Q_(n-2)=Q_n for n>=4. This argument allows an odd
cycle with trees attached. All original components have a
perfect matching, so converting to powers of z by the number
of doubles loses no terms.

**Then combine components.** There are m-e tree components.
The following identities follow from the recurrences
(by induction in the first index, or the second for the
first identity).

    A_a A_b - U A_(a+b-1) = A_(a-2) A_(b-2)      (a,b>=2),
    C_a C_b = C_(a+b) + C_|a-b|,
    A_r = C_r + A_(r-2)                          (r>=2).

Thus all but one tree can be reduced to isolated pairs,
and all cycles to a single cycle. A remaining path of size
r>=3 in pair units dominates U C_(r-1), since
U C_(r-1) = C_r + C_(r-2) and A_(r-2) >= C_(r-2).
A size-two path together with a cycle of size s>=2 gives

    A_2 C_s = U C_(s+1) + C_(s-2).

The only unhandled size-two path alone with isolates would
have e=1, excluded. This proves (1) and its sharpness.

For the second row, split any repeated single-endpoint
vertex into degree-one vertices using isolated pairs, as in
Cross count. The injection there only needs the split vertex
itself to use one endpoint. It imposes no condition on its
neighbors. Since 2e<=m an isolate is available whenever
some degree exceeds one. After splitting, all cycles lie in
the indicated induced subgraph and adjoining leaves does
not create further cycles. This proves (1) in that case too.

## 3. Handling excess cycles

In any component with more edges than vertices choose a
vertex of degree at least three on its core after repeatedly
removing leaves. Such a vertex exists by the degree sum.
Force its original pair double and delete that vertex and
all incident edges. The total excess drops by at least one.
Here are details to account for possible disconnection.
In the core, let h be the deleted degree. Each resulting
tree component had at least two edges to the vertex since
every core vertex had degree at least two. Thus there are
at most floor(h/2) such trees. The new excess in this part
is at most the old excess minus (h-1) plus floor(h/2), a
strict decrease for h>=3. The previously pruned trees
can only reattach as trees or become detached trees.

After b deletions the residual pseudoforest has m-b vertices
and at most e-3b edges. For the last row b<=35k. Add edges
if necessary to attain e-3b while keeping a pseudoforest.
Indeed while there is a tree component, join it to another
component, or close the last tree on at least two vertices
with an extra edge. This strengthening is legitimate for
counting. Apply (1) to the resulting graph. The b doubles
are already charged against the total.

## 4. Integer certificates

For a product lower bound cut a cycle at a specified item,
requiring that item defective. The resulting polynomial V_r
has coefficients binom(r+j,2j) by the path count on 2r-1
items. C_r >= V_r, and V_(a+b) >= V_a V_b by requiring
a second defective cut at distance 2a. All comparisons
here are coefficientwise. Write

    L(m,e,D) = [z^D] U^(m-e) V_e.

The required number of doubles D is d-m. A prefix of t tests
retaining N candidates needs worst depth at least t+log2 N.

* Row one has 61k tests. L(24,16,6)=804569584 > 2^(29+1/2).
  Multiply k blocks using the cut inequality.
* Row two has 580k tests. At k=1 use the full coefficient
  [z^40] U^130 C_130 > 2^(320+1/4). For k>=2 write k as
  a sum of twos and threes. For i in {2,3} use
  L(260i,130i,40i) > 2^((320+1/4)i), then multiply.
* Row three has 690k tests. Distribute b as a sum of k
  integers i between 0 and 35. For every such integer
  L(240-i,240-3i,60-i) > 2^215. Multiplication gives
  more than 2^(215k) survivors.

## 5. Selecting only some of the tests

After the initial partition, suppose a fixed batch of tests
on the current branch includes selected cross edges of a
row above. Restrict to the counted family. On this family
those tests are forced hits, so at least log2 N **other**
tests are needed on some path. More generally the batch
can be adaptive provided every path on the counted family
contains the required number of forced tests, recognizable
at their nodes. Contract these nodes before counting leaves.
The certificates used for this contraction must hold on
one common family. One cannot ignore arbitrary tests and
choose a different family after seeing their answers.

For example, after 45k pair tests with 24k hits form a
graph by choosing one cross edge from each eligible query
of a fixed batch. If the graph has at most 8k tree components
including isolated vertices, select 16k edges forming a
pseudoforest. In each connected component take a spanning
tree plus one more edge if available, then trim to size.
The first row applies even if the full graph is far denser.

## 6. Scope and sources

The use of two pairings was prompted by the alternating
involutions in GLN's [MatchingTwoColoring](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AbcConjecture/Foundations/DiagonalArgument/Rearrangement/ClosStages/MatchingTwoColoring.lean)
and [EulerSplittingRound](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AbcConjecture/Foundations/DiagonalArgument/Rearrangement/ClosStages/EulerSplittingRound.lean).
No GLN code or theorem is used. For related extremal
work on total independent set counts see [Pedersen and
Vestergaard (2005)](https://vbn.aau.dk/en/publications/the-number-of-independent-sets-in-unicyclic-graphs/).
The coefficient argument above is included in full. No
priority claim is intended.

Run python -B -m unittest test_cross_forests test_cross_count.
The checks cover small signed multigraphs through four pairs
with 2<=e<=m up to independent endpoint flips, equality
examples, the cut comparisons on small parameters and all
numerical certificates. A component containing all four
endpoint choices on two pairs can force a double, so (1)
does not hold without a graph condition. The tests include
this counterexample. The general proof is not formalized.
