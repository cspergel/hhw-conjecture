# Removing interior branches and an endpoint obstruction

Unreviewed AI-assisted research draft. The asymptotic cutoff is open.
See [exact tests](test_path_surgery.py), [Branches](BRANCHES.md) and
[Path chains](PATH_CHAINS.md). The following comparisons use precisely
those prices. The negative result concerns a restricted proof method.

## Classification

Test one ordinary vertex of an isolated positive pair path on n
vertices together with f free slots and nothing else. Allow one
physical test, and require the children to use only fixed labels,
ordinary isolated paths (including singletons), free slots, bookings,
isolated T triples and isolated Q quartets on these labels. The
positive-axis comparison must hold with nonnegative coefficients
independent of y, of total at most one. Repeated exits for the same
answer are allowed. Require the represented words to imply the old
clauses and the claimed answer before imposing a defect count.

| Position | f=1 | f=2 | f=3 |
|---|---|---|---|
| Interior, all lengths | yes | yes | yes |
| Endpoint, n=1,2,4 | yes | yes | yes |
| Endpoint, n=3 or n>=5 | yes | impossible | impossible |

Here "impossible" does not rule out additional ordinary clauses,
other prices, outside labels, later tests or exact-layer arguments.
In particular it is not an impossibility result about real testing
strategies. For interior contacts even T and Q are unnecessary.
Instead of activating a branch we remove the tested vertex on both
answers. No restriction on how often the covered moves occur is needed.

## 1. Interior vertices

Use L=2.091, R=1.0224, x=y³, u=1+x, w=Ly, B=Lxw,
T=7.15 y⁴, Q=w⁴/L and path polynomials

    P_0=1, P_1=u, P_n=x(P_(n-1)+P_(n-2)).

The path price is P_n/(R^n D_n), with D_n from Path chains and
D_0=1. Write D=1.017. Let i,j be the lengths on either side of
the tested vertex, k the number of sides of length exactly two.
Write V=P_i P_j, Z=x² P_(i-1) P_(j-1), and W for V with each
two-vertex factor replaced by B. The old polynomial is Z+xV.

Use the following actions. Numbers in the table are thousandths
before the D adjustments below.

* b. Miss, remove the tested goods and fix both neighbors defective.
* a. Hit by fixing the tested vertex defective. Keep the fresh slots
  free and book every two-vertex side.
* h. As for a, but release the fresh labels as unrestricted ordinary
  singletons. This gives the alternative factor (u/R)^f.
* c. As for h but leave both sides as ordinary paths.

| f | k | b | a | h | c |
|---|---|---:|---:|---:|---:|
|1|0|182|0|786|0|
|1|1|441|286|197|2|
|1|2|476|0|373|35|
|2|0|41|188|741|0|
|2|1|237|0|740|0|
|2|2|469|373|103|0|
|3|0|0|397|566|0|
|3|1|80|0|903|0|
|3|2|274|0|728|0|

For integer entries the exact check is

    L [ b R³ Z + x R^(1+2k) W (a w^f + h (u/R)^f)
        + c x R V (u/R)^f ] >= 1000 w^f (Z+xV).

Freeze beyond the fourth position on each side. A forced fourth
defective contributes a common x and leaves effective length three.
Otherwise the length is at most four as tested. This does not
change which sides have length two. The same actions therefore
work on every fiber with a fixed finite list of comparisons.

Multiply each coefficient by the product of child D factors divided
by D_n, using **actual** lengths. Booked sides had D_2=1. Both
ratios D_i D_j/D_n and D_(i-1) D_(j-1)/D_n are bounded by 1.023,
1.01 and 1/D_5 for k=0,1,2 respectively. The test checks the table
and uses D_n>=1.016(1-.61^18) beyond it. Each adjusted sum is at
most one. New ordinary singletons contribute D_1=1. All restrictions
are kept when subsequently testing these labels, including fixed
answers and the usual priority for a booked pair.

## 2. Short endpoints

For f=1 use Path chains. For n=1 and f=2,3 the respective child sums
before the factor L, in thousandths, are

    331 + 606 T + 11 x (u/R)²,
    148 + 618 Q + 224 T u/R.

The constants are misses. Use the entire tested packet on hit,
or in the last term respectively fix the old bit defective and
release two singletons, or keep it ordinary and use the fresh triple.
Compare against 1000(u/R)w^f after multiplying the sums by L.

For n=2 force a hit on the endpoint and one free label, appending
that label. Keep the others free. Use .803 as in Path chains.
For n=4 and f=2 use .069 on miss fixing the neighbor defective
and .919 on the same append action. For n=4 and f=3 use only
append actions, .823 leaving the other two free and .163 releasing
both as ordinary singletons. These coefficients include D adjustments.

## 3. A price obstruction that survives products

The replication argument was inspired by the use of repeated networks
in [Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf).
The following proof uses only elementary positive weights. No
arithmetic tensor theorem or geometric encoding is assumed.

Take y=.59. For a run of old path vertices define upper prices

    C_0=1, C_1=w, C_2=B, C_i=P_i/R^i for i>=3.

At this value u/R<=w, P_2/R²<=B<=w², and

    x w² <= B w <= T <= w³,     T w <= Q <= w⁴.
    x C_i C_j <= .981 C_(i+j+1)  for all i,j>=0.

Check the last assertion through i,j=4. In either index from 5
onward both sides satisfy the same positive recurrence with
coefficients x/R and x/R². This accounts for all longer runs.

Here is why these are upper bounds. In a system of positive clauses
and fixed bits, every required positive set must contain a fixed
defective or a whole retained positive clause. Otherwise set its
unfixed members good and all other unfixed labels defective.
Thus each old pair with neither endpoint fixed must itself be
retained, and a fixed good forces its neighbors defective. Splitting
at fixed defectives costs at most the unsplit bound by the inequality
above. A remaining fixed good is isolated and costs 1<=w.
Extra ordinary edges may be dropped for an upper bound by ignoring
the child D discounts and counting raw words. A booked pair or
isolated packet cannot share a vertex with a required surviving
edge, except a booking witnessing that edge itself. Unneeded
packets can be bounded by w per vertex.

For a tested endpoint with f=2 or 3, put H_2=B,H_3=T,H_4=Q.
Each possible child has price at most one of

    x C_(n-2)                          miss
    x C_(n-1) w^f                      endpoint fixed defective
    C_n H_f                            fresh-only hit witness
    C_(n+1) w^(f-1)                    ordinary edge extending the path
    x C_(n-2) H_(f+1)                  isolated witness using endpoint.

In the last case the neighbor must be fixed defective and the witness
may leave fresh labels unused. A booked edge involving the endpoint
is included here. For the extension case the longer run bound permits
other fixed defects. A fixed fresh defective is covered by the
fresh-only line.

For n=3 with f=3 and n>=5 with either f, every displayed upper
price times L D_n is strictly below .99 C_n w^f. Use actual D_n
through 6 and replace it by D from 7 on. Check 7 and 8 as the two
initial values for the positive recurrence in n. Thus the scaled
child to parent ratio is below .99 on this one evaluation.

In fact take m disjoint such inputs with one prescribed query in
each and compare their product to final exits after those m tests.
Allow rearrangements across inputs in the final representation,
but no other labels or tests. Each required old edge and hit still
needs a witness within its input. Cross-input ordinary edges may
therefore be dropped for the upper estimate. Cross-input bookings
and packets witness no required set and cost at most w per label.
The same product bound applies even if the order of the prescribed
queries varies. Every exit has scaled ratio below .99^m. Consequently
the coefficient sum must exceed (.99)^(-m). This statement concerns
the formal positive-axis comparison, not the number of tests needed
on these instances. Later tests reusing labels can escape it.

### Allowing arbitrary ordinary clauses

There is a stronger consequence suggested by the common pricing
argument in [Paths, trees and grids, section on different cuts](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/cuts.tex).
We use the same evaluation for every summand, even when they
choose different places to keep complex constraints.

Allow arbitrary ordinary positive clauses on the batch, with the
ordinary discount and J as in Branches. For each exit mark any
input in which an ordinary clause contained in its tested set
contains the endpoint and at least two fresh labels. Count the
input only once. If the coefficient sum is at most one, **some
positive-coefficient exit must mark more than m/77 inputs**.

To prove this, discard J in the upper estimate and choose witnesses
inside each input. Cross-input clauses cannot be necessary witnesses.
Drop those clauses and bound cross-input isolated packets as above.
On unmarked inputs the same five estimates hold. In particular a
fresh-only ordinary triple costs at most (u³-1)/R³ <= T, and a
pair at most B. The remaining ordinary clauses can be dropped after
retaining the necessary witnesses. For marked inputs just ignore
the test and keep the old constraints, bounding the child by C_n w^f
and the scaled ratio by LD. For r marks the combined ratio is at most

    .99^(m-r) (LD)^r.

For r<=m/77 this is strictly below one since .99^76 LD < 1.
This is a necessary condition on a comparison, not a frequency
statement about all branches of an actual adaptive tree.

### The remaining n=3, f=2 case

Use two evaluations of the scaled child to parent ratio, at .575
and 1.114 with weights .843 and .157. The exhaustive test enumerates
all partitions of the five labels into fixed bits, free slots,
ordinary paths, bookings and packets, including path orders up to
reversal. It rejects layouts failing the required edges or answer
by the witness criterion. The weighted ratio of every surviving
layout is below .999, even dropping child D discounts. D_3=1.
Taking the weighted mean of the two necessary inequalities gives
the contradiction. This two-point calculation does not imply the
product bound, which uses a common single evaluation.

## 4. Additional moves if isolated cycles are allowed

A cycle of n>=3 ordinary vertices has J=1 in Branches. Deleting
k>0 vertices creates at most k paths and D<R. The following
coefficients are again in thousandths before child to parent D
adjustments.

**One cycle vertex and f fresh labels.** Either miss fixing both
neighbors defective, or fix the vertex defective leaving the slots
free. For f=1,2,3 use (114,760), (71,796), (52,812), respectively.
Write Z=x²P_(n-3), V=P_(n-1). Check

    L (b R³ Z + a R x V w^f) >= 1000 w^f (Z+xV).

Check n=3,4 and propagate by the path recurrence. Both exits
leave at most one path so the adjustment is at most D.

**Both ends of one path and one fresh label.** For n>=4 a hit
can close the cycle while leaving the free slot. A miss fixes the
two neighbors defective. With Z=x²P_(n-4), use

    L (b R⁴ Z + h w (P_n-Z)) >= 1000 w P_n.

For n=4,6 and n>=7 take (b,h)=(21,690),(150,704),(362,610)
respectively. Check 7 and 8 to start the last recurrence. At n=5
take (440,548) and replace Z in the miss term by R w x²,
returning the remaining vertex to the slots. The sum bound uses
h+D b<=1000. At n=2 the test is forced. No n=3 claim here.

**Endpoints of two distinct paths and one fresh label.** For
lengths i,j>=2 require the endpoints together positive on hit,
joining the paths and leaving the fresh slot. On miss fix their
neighbors defective. A second miss option frees the residual
singleton from each length-three path. With k the number of
length-three paths use (hit, ordinary miss, second miss)

    k=0  (607,374,0)
    k=1  (547,0,440)
    k=2  (533,171,289).

Freeze beyond five labels on each path to leave lengths 2 through
5 without changing k. The exact checks use hit mass
w(P_i P_j-x²P_(i-2)P_(j-2)) and ordinary miss mass
R⁴ x²P_(i-2)P_(j-2), replacing each relevant P_1 by Rw on the
second miss. The hit adjustment is at most D, and one for k=2
since D_6=1. Each shortened path contributes ratio at most 1.001
by the table and tail, exactly one for length three.

For two isolated singletons and a fresh label the four actions
with coefficients scaled by 100000 are miss (52645), book one
old with the fresh (18895), book both old (28210), or force the
fresh defective (250). Untouched labels retain their status.
We make no general claim for a singleton and a longer path.

## Scope and next test

The positive rows are finite polynomial comparisons, or positive
recurrences from finitely many such comparisons. Hence the common
multiplier of [Finite kernel](FINITE_KERNEL.md) applies as in
Branches, with the same asymptotic error order. The obstruction
is for the underlying all-y comparisons. It does not preclude
a different argument directly on exact coefficients.

The next local state to retain is a path with its endpoint in an
additional positive triple or quartet containing fresh labels.
The product obstruction explains why simply joining more disjoint
path calculations is insufficient. Other obstacles include contacts
with several constrained components and paying for packet formation.
There is no global subexponential upper bound here.

Run python -B -m unittest test_path_surgery test_branches test_path_chains.
The checks use rational arithmetic. The general reductions, recurrence
arguments and classification have not been formally verified.
