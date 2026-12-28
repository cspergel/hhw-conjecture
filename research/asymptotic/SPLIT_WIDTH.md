# Paying first separations with other tested positions

Unreviewed research draft with AI assistance. This is an alternative
to counting exceptional doubles in [Delayed pair](DELAYED_PAIR.md).
The cost here is per observation, not per separated triple. The
proof allows previously examined items in the test. It does not
bound the frequency of the remaining narrow tests.

## 1. Result

Use the delayed-pair law, mean and prefix. Distinguish x in a
packet as in that draft, calling b,c its other positions. A first
separation tests exactly one of b,c for the first time as a split
while x,b,c are all still present. Previous tests of both b,c
together do not count. Mark a packet spent on its first separation
whether the answer hits or misses. A first touch is never a
separation by the choice of x.

Count the proposed first separations r of a real query after
removing fixed goods and skipping forced tests. Calculate K by
counting **other tested positions** as follows.

* Do not count any of the three positions of the r packets.
* Count each remaining exterior position, projected spare and
  nonpivot packet position as one. A pivot means x.
* Count a newly assigned pivot as one. Count an older pivot
  in a packet already spent as zero, and any other older pivot
  as one half. An omitted pivot does not count.

All counts are of distinct slots in the restricted problem.
For r=0 take the real test. For 1<=r<=4 also take the real
test. For r>=5 select four separating packets by label, **omit
all tested positions of the other r-4 packets**, and observe
only the resulting subset. A private hit earns one depth unit
and a private miss earns none. Re-optimize on the new family
either way. Leave omitted packets unspent. Thus r and K refer
to the proposed query, not a literal transcript of a single
fixed decision tree.

Subject to the earlier prefix and exterior lemmas, the estimate is

    n-T + (3d-n+F)/2 + max(-D0,.001 D0)
        + E[sum g(r,K)] <= .045 E + O(sqrt(n)).

E without brackets is the exposed-arm count. Use g=0 for r=0.
Read the following entries in thousandths. Beyond the last
entry in a row, repeat its last value.

| r / K | 0 | .5 | 1 | 1.5 | 2 | 2.5 | 3 | 3.5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | -166 | -144 | -120 | -94 | -66 | -37 | -5 | 30 |
| 2 | -173 | -141 | -108 | -72 | -35 | 5 | 5 | 5 |
| 3 | -166 | -126 | -85 | -43 | 0 | 0 | 0 | 0 |
| 4 | -157 | -115 | -74 | -34 | 4 | 4 | 4 | 4 |
| 5 or more | -434 | -363 | -292 | -223 | -157 | -94 | -37 | 14 |

In particular all proposed separations are paid when K>=3.5.
The last row has bounded cost even for arbitrarily many proposed
separations. This is a different comparison policy from Delayed
pair. It intentionally overcharges some harmless separations.

## 2. Book the risk once

Use the type construction of Delayed pair section 2 with
p=(3-sqrt(5))/4, q=1-p and mu=7/2-sqrt(5). At first touch
assign the next ordered packet. Make the tested site x if
one position is touched and the omitted site x if two are
touched. The private rule only omits positions in previously
touched packets. As usual a query containing a whole fresh
triple would be forced. Fix unused packet order at termination.

Contract only unspent pairs on missing x when b,c are still
present. Every earlier positive involving one of b,c then
contains both, so after the miss the pair is isolated after
deleting supersets. Its projection is a spare labeled by its
double indicator. Keep the wide last miss argument of Delayed
pair section 3. On a private last miss the same cube still
works, and even the basic observation costs zero depth there.
Each private miss fixes a new good and each hit drops height,
so the number of observations is O(n).

For each observation put D equal to the number of newly spent
packets with x good and both b,c defective. Any such configuration
never spent is credited upon missing x. It cannot survive to
a singleton without that miss, since exchanging x for b would
preserve every positive involving b and violate no negative.
Consequently the total unpaid packet count is bounded by the
sum of D. This argument permits ignored padding because only
the actual observations are retained in the new families.

Write y for the conditional miss probability at the public
history. Write e=1 for the private rule and zero otherwise.
The net payment after entropy and the new risk is at least

    1-h2(y) - e y - E[D | public history].

The first two terms are the expected depth payment above the
binary observation entropy. Projection payments are already
used in the type identity. For a cut 0<z<1/2 use the lower bound

    1+log2(1-z) + y (log2(z/(1-z))-e) - E[D | public history].

No hidden data are used in selecting a query or cut.

## 3. Independent comparison with earlier tests retained

For the reference experiment use independent ordered packets
with the exact seven probabilities of Delayed pair and the
product exterior conditioned on its positive clauses before
conditioning on its total. Run exactly the same rules, using
the actual-law families to choose continuations. Follow them
only at histories possible under the actual law. Elsewhere
complete the observation policy deterministically in any way.

For analysis record the pivot bits of the newly spent packets
immediately before the answer. These records are hidden from
the policy. Set m=min(r,4), and let l of the m recorded pivots
be good. Under the reference law, conditional on the public
past, all previous pivot records and the current pivot records,

    Pr(miss) <= q^(m+K) 2^(-l).                         (1)

Here is a detailed justification. At a fixed history the order
of packet assignments and the tests are fixed. Their answer
conditions are just positive ORs and fixed zeros. The exact
total used to pick a test is not imposed on the reference bits.
For an unspent pair contracted earlier, the miss fixed its x
good, and all positive clauses touching its b,c are automatic
given b+c positive. The new double indicator before later
constraints has parameter p since conditional on x good the
probabilities of 10,01,11 are q/2,q/2,p. Thus this replacement
leaves a product factor. The old orientations are integrated
out. No record was made on this contracted packet.

Given a newly recorded good pivot, its b,c still have exactly
the three probabilities just displayed, independently of all
other data. No earlier separation examined their orientation
and their OR is one. The queried member misses with probability
q/2. Given a newly recorded defective pivot, the remaining two
bits before the old positive constraints are independent p-bits.
Their individual miss probabilities under those constraints
are at most q.

For other positions, one may expose the required zeros in
sequence. A conditional upper bound given every other bit
also holds given any subset by averaging. Additional positive
clauses can only force the bit to one or leave its full
conditional law unchanged. An exterior bit or spare costs
a factor at most q. In a packet a nonpivot has conditional
good probability at most q, including with its pivot recorded.
Indeed with x good and its partner defective the conditional
odds of a defective are doubled. With its partner good it
is forced defective. With x defective the usual p law applies.
An unrecorded old pivot has good probability at most
2q/(2q+p) < sqrt(q), the worst case being two defective
partners. Previously recorded pivots need no factor. A new
pivot is independent of the past with good probability
2*(2pq^2)+4p^2 q=2q-1 < q. It is the only tested member of
that packet. These bounds give (1), ignoring the tested
pivots in the m packets themselves, which could only make
a miss less likely.

For a **second** reference calculation record the same pivot
bits but also reveal at each first separation whether a newly
spent good pivot has two defective partners. Do this after
recording the pivots and before observing the answer. Then

    E[D | past records and current pivots] = p l.       (2)

Earlier extra records on other packets cannot change the
orientation law at an unseparated good pivot. Equation (1)
is not used with these extra records, since learning a pair
is a single can change later one-bit conditional probabilities.

## 4. Transfer to the fixed total

The relative entropy in bits of the actual underlying draws
against the reference draws is O(log(n+1)). For the packet
sequence this is minus the log probability of its rounded
type under independent draws, by the multinomial estimate.
For the exterior use [Layer](LAYER.md) at the assigned total,
with the same bounded-size conventions as before. The draws
are independent of one another. Adaptive assignment uses only
previous observations. Deterministic history maps therefore
do not increase this bound.

Apply the chain rule separately to the two record schemes,
padding stopped processes by null observations. In the first
scheme compare the conditional law of the answer after the
pivot records. In the second compare the conditional law of
the double records after the pivot records. The expected sum
of the respective conditional divergences is O(log(n+1)) in
each scheme. Both are averaged on **actual** histories. In
particular there is no need to compare the distribution of
l in the two laws. The same actual l occurs in both schemes.

Let d1,d2 denote the corresponding conditional total variation
distances. For each r>0 step the tangent payment from section 2,
after averaging over the hidden records, is bounded below in
expectation by the actual expectation of

    1+log2(1-z) + (log2(z/(1-z))-e) q^(m+K) 2^(-l)
         - p l - |log2(z/(1-z))-e| d1 - 4 d2.

This uses the negative tangent slope, (1), (2) and D<=4.
The tangent was taken at the public history, not at the
possibly more informative recorded history. At r=0 simply use
nonnegativity of the real-test entropy deficit.

## 5. Numerical check and slack

The rational cuts for the table are in test_split_width.py.
For each row and column the displayed expression with d1=d2=0
strictly exceeds g for every integer 0<=l<=m. Larger K at
the same cut improves the bound. The test uses upper bounds
.190984 on p, .809017 on q and .899455 on sqrt(q), and lower
bounds on the logarithms. The minimum slack eta over this
finite list is positive.

All slopes are bounded. For a sufficiently small fixed tolerance,
the two variation costs together are at most eta when both
distances are below tolerance. By Pinsker's inequality the
expected number of other steps is O(log(n+1)), with a bounded
loss each. This absorbs the transfer error without adding a
sqrt(log n) factor to the final bound. Telescoping as in Delayed
pair now proves section 1 under its dependencies.

Run python -B -m unittest test_split_width test_delayed_pair.
These tests check constants, packet conditionals and joint miss
examples. They do not verify the general argument or show that
the narrow rows have sublinear total cost.

## 6. A narrow example with an actual local shortfall

Under the independent reference, take a fresh triple and
three free bits y,u,v. Test x+y. The miss probability is
q(2q-1)=1/2 exactly. On a hit test b+u+v. Put s=2q-1.
Conditional on that first hit, the second miss probability
and expected new D are respectively

    Y = 2 q^2 [(1-s)q + p s q/2],     J = 2 s p^2.

Indeed when x is good the first hit requires y defective,
and when x is defective b has its ordinary p law. Therefore
.466<Y<.468 and J>.045, whereas 1-h2(Y)<.004. Even the
exact entropy deficit loses more than .041 against this
immediate charge on the hit branch. The first answer gives
no slack. Here r=1 and K=2.

This is a local example for the reference and the chosen
charging rule. It neither establishes an optimal continuation
nor rules out recovering credit later. In particular it
identifies a concrete follow-up for which merely optimizing
the tangent in section 2 cannot suffice.
