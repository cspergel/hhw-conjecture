# Fractional pruning in the one-queue argument

Unreviewed AI-assisted research draft. The asymptotic cutoff remains
open. This strengthens the all-path pruning condition of
[Support packing](SUPPORT_PACKING.md) and gives another way to avoid
starting a pending group. The [checks](test_fractional_pruning.py)
cover local arithmetic and a separating example.

## 1. Result

The inequality of [One queue](ONE_QUEUE.md) still holds with the
optional zero-load blocks below. For example, on a mixed triple with
two old anchors and one fresh label b (J1), consider the hit branch
under each of b defective and b good. If in both restrictions one
can save a test on all but a tenth of the continuation weight, the
opening needs no load or pending group. The exceptional paths can
reach full height. No support clauses are required.

Weight here comes from the proof's local comparisons. It is neither
a fraction of all physical assignments nor generally a fraction of
leaves. This distinction is important for adaptive trees. Section 5
gives an example with a full-height exception. Section 6 explains
what repeated obstruction would require.

## 2. Composition at a cut

Let W be the nonnegative coefficient weight of One queue, including
the current booking and counter factors but excluding elapsed time.
Use its entry phase, lift, cutoff and common multiplier. For a paid
query write its local comparison as

    W <= (1+eta) 2 sum_i c_i W_i,       eta = O(n^(-2/3)).

The c_i are nonnegative, but need not sum to one. For example a
boost on a rejected action multiplies its coefficient. Two different
restrictions on one physical answer can have different children.
All comparisons must hold after summing the bounded fibers, with
one common set of coefficients. Use only a fixed finite list of
local inequalities. At a forced answer with state unchanged use
c=1/2. For an exterior-only test use 1/2 on each answer by partition.

Build a finite tree of comparison actions to a prefix-free cut. It
can have different depths on different histories. End by the ordinary
stopping rule at the latest. Give a surviving cut node cost 1, an
empty branch cost 0, and an internal node cost

    C = sum_i c_i C_i.

One may drop branches of zero coefficient weight. In particular
actual impossibility implies zero weight by the lift at the states
used here. Do not discard a supported action merely because it is
unfavorable. For a cut node v write t_v for its number of tests and
c(v) for the product of coefficients on its path. By substitution,

    W_root <= sum_v c(v) (1+eta)^t_v 2^t_v W_v
           <= C_root max_v [(1+eta)^t_v 2^t_v W_v].

Thus if C_root <= 1 and W_root > 0 there is a legal positive-weight
exit with no loss beyond the usual error. Select an exit maximizing
the bracket among surviving positive-coefficient paths. This uses
only the length actually taken, even if the other paths are much
longer. Successive disjoint blocks therefore cost O(n^(1/3)) in
logarithmic error altogether. An off-cut continuation is never
charged a second time.

For the local applications use continuation trees made of zero-load
actions with unchanged counter and coefficient sum at most one,
or already certified zero-load blocks. One may always stop sooner.
A single forced test followed by a stop costs 1/2. A unit-sum
comparison with a forced saving on all but reference mass e costs
at most (1+e)/2 if all exceptional continuations cost at most one.
More generally d contracted tests on a path discount it by 2^(-d).
Count an actual test either as a forced step or as an ordinary
comparison, never both. A residual tree pruned in advance can
equivalently be used when its reduced height budget is justified
on the entire restriction, as in Support packing.

For exterior-only continuations this reduces to a Kraft sum over
feasible transcripts, each weighted by 2^(-length). A missing answer
costs nothing. For general actions use the stated recursion. Each
continuation must preserve the comparison state and respect its
priorities, or stop before an unsupported test. No positive request
is hidden in a zero-load continuation.

## 3. Splitting the hit by the fresh label

Use x=z^30, u=1+x and w=2z^10. At an ordinary M or J1 opening let
V be old mass on nonempty anchors and R old mass on all-good anchors.
One, two or zero supporting pairs are counted as in Support packing
section 3. For j anchors and m such pairs it suffices to check R=0,
V>0 and the endpoint

    R=(u/(u+1))^m,    V=x for j=1 or xu+xR for j=2.

These follow by the same increasing-family argument. For m=0 they
are just the usual forced and unrestricted tests.

On the miss fix all tested labels good and stop. On a hit fix b
defective, or fix b good and retain the positive clause on the
anchors. Let C_D,C_G bound the continuation costs on these two
restrictions. The opening uses coefficients a,2b1,2c respectively,
where b1 is a number distinct from the label b. Check

    2a R + 4b1 x(V+R) + 4c V >= w(V+R),
    a + 2b1 C_D + 2c C_G <= 1.

The first line is a formal local inequality before coefficient
extraction. The second is the cost of the entire comparison tree.
The following decimals are exact.

| group | m | a | b1 | c | C_D at most | C_G at most |
|---|---:|---:|---:|---:|---:|---:|
| J1 | 0 | .34050 | .07420 | .52400 | .550 | .550 |
| J1 | 0 | .31280 | .06070 | .56790 | .980 | .500 |
| J1 | 0 | .33750 | .07220 | .53100 | .600 | .540 |
| M | 1 | .31800 | .07700 | .60080 | .503 | .503 |
| M | 0 | .45500 | .35830 | .22750 | .465 | .465 |

The second row needs only 4% of reference mass to save a test
under b defective if the other restriction always saves one.
For unsupported M, one forced test on every path would give .500,
which is insufficient for the last row. One test everywhere plus
a second on 14% of the mass suffices in each restriction.

## 4. Keeping slots free or releasing raw

There is also an opening with only one hit action. Write j,h for
the old and fresh counts. The miss fixes all tested bits good.
On a retained-slot hit require a positive test on the j old anchors
alone. Keep all h fresh slots free. On a raw hit instead require
the actual full positive clause and move the fresh bits into the
exterior. Use a single representation per row.

Set (P,Q)=(w^h,0) for retention or (u^h,u^h-1) for raw release.
The hit price is VP+RQ. If the miss stops and the hit continuation
has cost at most C, the two checks are

    2aR + 2b1(VP+RQ) >= w^h(V+R),    a + b1 C <= 1.

Here R=0 or the entire cube is allowed when the other exterior bits
are fixed, so use V=u^j-1 at R=1. No supports are needed.

| group | j | h | representation | a | b1 | C at most |
|---|---:|---:|---|---:|---:|---:|
| M | 1 | 1 | retain | .544 | .829 | .550 |
| J1 | 2 | 1 | retain | .485 | .710 | .720 |
| M | 1 | 1 | raw | .476 | .581 | .900 |
| J1 | 2 | 1 | raw | .401 | .613 | .975 |
| J2 | 1 | 2 | raw | .295 | .736 | .950 |

In particular M can keep its fresh slot when forcing the old
anchor defective makes a subsequent test redundant on at least
90% of the reference mass. The redundant test can be **any** query
containing that anchor. It need not be a singleton. In J1 retention
a query containing both anchors is forced. These restrictions are
made before the intervening comparisons. On raw hits a missing
transcript must be justified without the extra restriction.

## 5. A strict difference in the local pruning criteria

Take nine labels numbered from 0 to 8 and exactly four defectives.
The first test is on 0,1,2 with 2 the fresh label. On a miss use
individual testing on the rest. On a hit read labels 5 through 8
individually as exterior controls. On 14 of the 16 patterns then
query 2 alone followed by 0,1,3, inferring the final bit from the
count. Allow redundant queries. The two exceptions are control
masks 3 and 5 in low-to-high bit order starting at label 5.
They leave two defectives on 0 through 4.

For either exception use the tree below. Each triple means
(query mask, hit child, miss child), and an integer leaf names
the remaining five-bit word.

    (9, (1, (6, (2,3,5), (8,9,17)), (2,10,12)), (2,(4,6,18),20))

The checker enumerates all 126 inputs. The hit subtree has height
eight even after forced-answer contraction under label 2 good.
Consequently the earlier two-restriction test at budget nine fails.

In either restriction at most 15 control patterns are feasible
since the opening hit excludes four defective controls. Stop on
the exceptions. Otherwise take the forced test of label 2 and
stop. The continuation cost is at most

    (2 + 13/2) / 16 = 17/32 < .550.

Thus the first split comparison passes. This is a finite example
about the cut criterion only. It is neither an instance above the
asymptotic stopping threshold nor a saving in worst-case height.

## 6. Which narrow contacts still need a request?

Use the numerical rejection comparisons of One queue as candidate
zero-load blocks, without changing the counter. If p is the hit
probability and g the boost on both answers, the cut cost is at most

    g [p C_hit + (1-p) C_miss].

Apply the block only when that expression is at most one. Otherwise
use the ordinary policy, including its usual acceptance or rejection.
The last column gives a sufficient local condition. On one answer
let at least one binary transcript of length k be impossible among
the next k exterior-only tests. The comparison on the other answer
can stop immediately.

| satellite contact | p | g | k |
|---|---:|---:|---:|
| M alone | .61322 | 1.08525 | 2 |
| M with old | .63870 | 1.01196 | 4 |
| J1 alone | .33966 | 1.01780 | 4 |
| J1 with old | .64459 | 1.00911 | 5 |

Indeed g[1-min(p,1-p)2^(-k)] <= 1. Only prefixes leading toward
the missing transcript have to use exterior comparisons. Other
branches can stop earlier. A branch reaching the stopping threshold
is a **surviving** cut node and cannot be extended to claim a missing
transcript. For M with fresh, using the rotation hit, the condition
is .693 C_hit + .307(1.0177) C_miss <= 1. One missing five-bit
transcript on the miss side suffices.

For the path argument, mark each test actually taken inside a
successful zero-load block with load zero. Else use One queue.
Disjoint blocks preserve its entry and terminal estimates, and the
same interval bound follows. For a fixed positive deficit in n/d
below three, taking a sufficiently small linear queue capacity as
in One queue would still force linearly many positive requests.
If the listed local rules are tried whenever applicable, those
requests must survive the corresponding cut checks. This is a
necessary condition on a witness prefix, not a proof that the
prefix is impossible. In particular a dense run of mixed contacts
may offer very few exterior-only tests.

## 7. Sources and checks

The starting point is [Support packing](SUPPORT_PACKING.md) section
4. The cut sum is related to [Fibre Kraft](FIBRE_KRAFT.md), but this
argument works on the one-queue comparison states and allows different
representations of the same answer. The role of binary prefix lengths
is the ordinary [Kraft inequality](https://www.cs.purdue.edu/homes/spa/talks/aofa13.pdf).
The general weighted recursion is proved directly in section 2.

Run python -B -m unittest test_fractional_pruning test_support_packing
test_one_queue on one line. The arithmetic uses rational polynomial
checks and exact rational cut costs. The tests do not formally check
the general adaptive argument or resolve the conjecture.
