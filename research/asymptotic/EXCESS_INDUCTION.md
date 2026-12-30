# An induction for arbitrary excess

Unreviewed AI-assisted research draft. We replace the case
analysis of [Four excess](FOUR_EXCESS.md) by a single argument
for all targets. It uses a window of ordinary minimax heights
that grows with the target. We do not know that a failure of
the asymptotic cutoff would provide such windows.

## 1. Statement

Use F(k,G)=M(k,k+G), with k defectives and G goods.
At this base, give a problem m additional defectives and
m additional labels, and impose m positive pools. The total
is exactly k+m defectives and G goods. No particular label
is required to be defective. Each positive pool must contain
at least one defective. We call the problem tight when its
height is F(k,G)+m. For the forests below this is the
lower bound from positive-pool contractions. The excess E
is the sum over all pools of their sizes minus two per pool.

Fix any integer N>=2. Take d>=4N, g>=2N+2 and t=F(d,g).
Write [b,r] for the following base and cost.

    k = d-2b-r,    G = g-2b,    H = t-5b-2r.

Assume for every 0<=b<N that

    F(k,G)   = H    for 0<=r<=2N-2,
    F(k,G-1) = H    for 0<=r<=N-1-b,
    F(k,G-2) = H    for r=0,1.                              (1)

**Theorem.** At some [b,r] in the first range, there is a
tight list of disjoint positive pools, each of size at least
three, with excess exactly N. The proof takes at most 5N-4
transitions, each starting at an optimal root. Projections
may change the tree. This is not a bound on the height.

For example N=4 gives the five lists in Four excess. For any
N the possible sizes are two plus the parts of a partition
of N. We need not enumerate partitions. We do not claim
that every partition is tight, or specify the terminal r.
In particular (1) does not require the middle equality for
every r in the first range.

### A shorter check on the hypotheses

For the real F it suffices to check t<=d+g-3 and just
four entries for each b: both ends of the first range and
the **right** end of each of the other two. The inequality
on t itself follows from (1) by individual testing.

Indeed the predicted cost H at each column G-j is at most
k+G-j-1 since the predicted saving is d+g-1-t+b+r-j.
Starting at r=0 for j=0 there is a saving. Downward transfer
from the [project paper](../../paper/HHW.typ) gives the
upper bound H at each next r, still with a saving. Removing
goods gives the same upper bound for j=1,2. If any value is
strictly smaller than H, it has a saving, so downward transfer
propagates the strict inequality to the right end of its range,
a contradiction. This reduces the number of ordinary values
needed to at most 4N, but still requires nontrivial equalities.

## 2. Keep the links

The state has V disjoint positive pools called cores of size
at least two. In addition there are J positive pairs called
links. A link uses one member of each of two different cores.
The graph on cores with these links is a forest. Link endpoints
are all distinct. An isolated two-item core is contracted
immediately by the isolated-pair lemma. A two-item core still
attached to another core **stays**. The total number of
positive pools is m=V+J. Only cores contribute excess.

We maintain tightness at [b,r] with J<=r. Put

    delta = r-J.

A label shared by two positive pools is a link endpoint. A
private label belongs to exactly one core and to no link.
Other labels are outside the forest.

We use two results proved in [Four excess, section 2](FOUR_EXCESS.md).

* The forest lower bound is H+m. Applying [Star lift](STAR_LIFT.md)
  at a shared label spends one test, removes one defective and
  replaces its two incident pools by the union of their
  remainders. This preserves excess. Eliminating all shared
  labels and dropping isolated pairs gives a disjoint tight
  list at the same base if the original forest was tight.
* An optimal root avoids all shared labels and meets each
  component in at most one label. The matching hypothesis
  there holds because every adjacency of pools involves a
  link, so the matching number is at most J<=r. All required
  comparisons toward smaller r use the first line of (1).

Here is the extra size restriction needed even when some cores
have only two labels. Suppose delta<=N-1-b and let Q be an
optimal root. In each component choose a representative core.
If Q meets a two-item core there, choose a different core.
This is possible by the root rule and because isolated pairs
were dropped. Root each component at its representative and
fix the child-side endpoint of each link defective. These J
labels cover the links and the nonrepresentatives. None was
queried. The remaining problem is precisely the disjoint
representatives at [b,delta], since

    H + V + J = (H+2J) + (V-J).

The first parenthesis is the ordinary height at [b,delta].
On a singleton miss every representative still has at least
two members, hence by (1) the full budget is still necessary.
The same holds for a pair miss if delta<=1. Thus every root
has size at least two, and **at least three if delta<=1**.
Representatives here may themselves be pairs. The important
point is that a two-item representative is untouched by Q.
The empty forest is covered by the same argument. All the
miss restrictions are feasible since they leave at least two
members per disjoint representative and at least one good,
and one can fill to the prescribed total.

## 3. Three transitions

Begin at [0,0] with the empty forest. At each step use a
minimum-height strategy on the current tight family. Once
E=N project to a disjoint list and stop.

**A. A query of size at least three.** Impose positivity of
any three selected query labels. This guarantees the hit.
The new triple touches p distinct components on private
labels, 0<=p<=3. Apply Star lift at each of these p labels
to merge the triple with the touched cores. The resulting
core has size three plus the excess of the touched cores.
It inherits all their links, with endpoints unchanged.
The graph stays a forest because the components were distinct.
With p=0 simply add a new core. The new base is [b,r+1],
with H reduced by two and m changed to m+1-p. This matches
the remaining budget H+m-1-p. The lower bound proves
tightness. E increases by one, J is unchanged and delta
increases by one.

**B. A pair joining two components.** Take the hit and keep
the pair as a link. The endpoints were private. We get
[b,r+1], m+1 pools, J+1 links and the same E and delta.
The budget H+m-1 again matches.

**C. Any other pair.** It has at most one private contact.
Take its miss. By section 2, delta>=2. The following cases
exhaust the possibilities.

* With no contact, or contact on a core of size at least
  three, remove the two goods and shorten that core if
  touched. Before any isolated-pair cleanup the base is
  [b+1,r-2]. Its ordinary height is H-1 by (1), as required.
  E falls by at most one and J is unchanged.
* A private contact on a two-item core means that core
  has degree exactly one. Its other member is forced
  defective and covers both the core and its unique link.
  Remove the forced label, the core and that link. The
  neighboring core retains its member of the link. There
  are now m-2 pools and the total weight fell by one,
  so the new base is [b+1,r-3], with ordinary height H+1.
  Indeed r>=3 since J>=1 and delta>=2. The total budget
  is H+1+m-2=H+m-1. E is unchanged and J falls by one.

Thus in both cases delta falls by exactly two. Removing an
isolated two-item core by contraction changes neither the
base nor the excess nor J. In particular it does not undo
the decrease in delta. Feasibility follows also directly:
after deleting forced labels the residual pools fit and
one defective per pool suffices before filling to the
total. Tightness follows by the same forest lower bound.

## 4. Why this cannot cycle

Let T count A transitions, P count B transitions and b count
C transitions. Write L for the number of C transitions that
shortened a core of size at least three. Directly from the
rules,

    delta = T-2b,      E = T-L,       0<=L<=b,
    E >= delta+b.                                            (2)

Only A can add a component, at most one. Each B consumes
one, and C never increases the component count. In particular
P<=T, and for T>0 even P<=T-1: at the last B at least one
component remains, and no B precedes the first A.
Since J<=P, for T>0

    r = delta+J <= 2T-2b-1 <= 2E-1.                          (3)

These are also the checks that the transitions stay inside
the window. Before termination E<=N-1. Thus b<N and
delta<=N-1-b, exactly what section 2 used. A pair miss
requires delta>=2, hence b<=N-3 before that miss.
By (3), r<=2N-3 before a step, including r=0 initially,
so the increment by one is available. In C the new r is
nonnegative and still at least the new J. These arguments
apply inductively, without presuming future entries.

As long as E<=N, we have b<=N-1 (also at the first arrival
at N, which must be by A), T<=E+b<=2N-1 and P<=2N-2.
Hence T+P+b<=5N-4. Every nonterminal state has a next
test since H is positive. An infinite sequence is impossible.
At termination convert the tight forest to a tight disjoint
list as in section 2. This proves the theorem.

## 5. Scale and limitations

In the numerical table of [Vertical forests](VERTICAL_FORESTS.md)
all nine marks through row 520 at C=1 satisfy the equalities
in (1) for N=50. They fail the N=51 check at b=0,r=100.
These calculations illustrate the size of the pattern.
They do **not** establish excess 50 at any real instance.

For example at the first mark (300,900) the N=50 window
predicts M(104,606)=456 at b=49,r=98. Yet

    F(k,G) <= 3k + floor(G/4)

by testing four labels, removing four goods on a miss
or locating one defective by two further tests on a hit.
Other labels can be retained as padding. The base cases
k=0 or G<4 follow from the trivial bound or individual
testing. This gives at most 437 here. In particular the
first synthetic window is impossible for a reason independent
of the new theorem.

Arbitrarily large patterns can be written down numerically.
Take Q=2N, d=5Q, g=10Q. At base (k,G) prescribe the saving
to be the maximum of zero, ceil(G/2)-k and

    floor(((N+1)G-(2N+1)k)/Q)-1.

As in the earlier model round the last term up from zero
to one at remainder Q-1. At [b,r] the numerator before
division is Q(5+b+r)+r. Thus the last term is 4+b+r,
and dominates the other terms. For one fewer good in the
required range its value falls by one since r<=N-1-b.
For two fewer goods at r=0,1 it falls by two. These give
exactly (1). This is just an arithmetic example, with no
claim of a general height table or valid strategies.

One can also check a limitation of the proof itself.
The number of columns r used grows with N. The argument
does not let one iterate indefinitely in a fixed small
window, nor show that positive density of marks implies
the required equalities. Even unbounded excess would
still need to be compared with the available height to
yield a contradiction. Those are separate open steps.

## 6. Reproduction

Run python -B -m unittest test_excess_induction test_four_excess
test_cross_or_miss test_vertical_forests on one line.
The first test module explores the abstract core forests
for N=5, including all three transitions, all four possible
triple contact counts, and the forced-defective case.
It checks the arithmetic invariants and the window examples.
It is not an exact solver for the large instances or a formal
proof of the decision-tree inputs. The earlier modules include
small exact searches for related lemmas. No priority claim.
