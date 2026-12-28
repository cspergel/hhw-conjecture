# Joint draws for a fresh triple and free items

Unreviewed research draft with AI assistance. This changes the
terminal law in [Split width](SPLIT_WIDTH.md). It pays the example
in section 6 there, including its continuation with two new free
items. The previous local shortfall was for a different law.

## 1. Scope and estimate

Keep the stopping mean mu=7/2-sqrt(5)=1/2+4p per isolated triple,
where p=(3-sqrt(5))/4, q=1-p. The terminal comparison starts
after the usual exterior restrictions and contractions. A fresh
free item below is an unexamined, unreserved slot with no initial
exterior clause. A fresh packet is an untouched isolated triple.

Suppose the next query is x+y, with x in a fresh packet x,b,c
and y fresh free. Inspect deterministic optimal continuations
on the full restricted families, before assigning any bits.
If a row of section 3 or 4 applies, consume the whole indicated
group at once. Choose the first matching row, with fixed label
tie breaks. Otherwise use Split width. This is a public rule.
Only the entropy law is allowed to see hidden data.

In particular a follow-up after a hit consisting of b plus
**any number** of additional fresh free items is covered.
Exchange b,c as needed. For two or more extras it suffices
to use b and two of them. This includes the narrow example.

Subject to the same earlier dependencies the resulting bound is

    n-T + (3d-n+F)/2 + max(-D0,.001 D0)
        + E[sum g(r,K)] + .007 E[L] <= .045 E + O(sqrt(n)).

L counts selections of section 3, even on a first miss.
Section 4 selections cost zero. Sum g only over ordinary
Split width observations. **Exclude all slots of selected groups
from K and from future packet accounting**, including their
projected spares and reserved free items even on a first miss.
This can reduce later credits. The change is not pointwise
dominance. E without brackets is the exposed-arm count.

## 2. Two outcome classes

For a selected group of n0 slots, put M=mu+(n0-3)p. Use one
of two classes of assignments. Both require x+b+c positive.
All sums of items in queries denote OR.

* Class 0 misses x+y. Contract the isolated positive pair b,c
  and credit a double when both are defective.
* Class 1 hits x+y and follows the specified preferred continuation.
  No contraction unless specifically listed.

Write d for the depth earned by the observed answers excluding
contractions, and h for the double credit (zero or one).
A private final observation tests only a listed subset of an
optimal query, earning one on a hit and zero on a miss. Re-optimize
on its restricted family either way. Ignored positions are not
inspected. All preferred private outcomes below are hits.
On other outcomes in the final rounding stage just follow the
actual block until a miss or its end and re-optimize. Use the
same contractions where applicable. As in Packets the case
of no goods remaining can cost a bounded exception only once.

For an assignment of weight w in a class put

    V = 2^(1+d+h) p^w q^(n0-w) t^w.

Within each class draw proportionally to V. The tilt t is one
except for the listed class 1 tilts. Let Z_i be the class sum,
M_i its mean weight, and G_i=log2 Z_i - M_i log2 t. All rows have

    M_0 < M < M_1,     Z_0=1,     G_0=0.

Indeed the miss leaves two good items, a positive pair tilted
by the double credit, and n0-4 unrestricted items. Its normalized
mass is 4 q^2 (2pq+2p^2)=1 and M_0=1+(n0-3)p. Choose class 1
with probability lambda=(M-M_0)/(M_1-M_0). The draw has exactly
the required mean M. This is not a draw from a fixed count layer
yet. Section 5 handles that distinction.

For the block payment use a binary comparison code on the two
answer strings with probabilities 1-lambda and lambda. Within
either class the string is fixed. Conditional assignment entropy
plus d+h minus answer entropy, averaged at these probabilities,
equals

    a M + B(n0-M) - 1 + lambda G_1,

where a=-log2 p and B=-log2 q. This follows by taking logs of
V/Z_i. The first three terms are the unit-price target. The
same expected lower bound holds for the net contribution when
the code lengths upper bound the answer entropy as in section 5.
If x+y hits and the second observation also hits there need
not be any probability on the intervening hit-miss string in
this law. The optimization is on full families, never on the
support of the draw.

## 3. Two observations

R_k denotes k additional fresh free items. A private row only
requires containment of its displayed second query. An exact
row requires equality. The table gives class 1 after the first
hit. Each row has lambda G_1 > .007.

| Second query | Mode | Answer | t |
|---|---|---|---:|
| x | private | hit | 1 |
| b | exact | miss | 1 |
| b+R_1 | exact | miss | 2 |
| b+R_2 | private | hit | 1 |
| b+c | exact | hit | 1 |
| b+c+R_1 | private | hit | 1 |
| b+y+R_1 | private | hit | 1 |
| b+c+y | private | hit | 1 |
| y | exact | miss | 3/2 |
| y+R_2 | private | hit | 1 |
| R_1 | exact | miss | 1 |
| R_2 | exact | miss | 3/2 |
| R_4 | private | hit | 1 |

Only on the exact b+c hit also contract b,c in class 1.
It implies the original triple and is disjoint from x+y.
Charge h accordingly.

For b+R_2 the preferred mass is

    Z_1 = 8 [p + pq(1-q^2) - q^3(p+qp^2)] > 1.0208.

The term subtracted is the joint probability of the original
triple, the first hit and the second miss. The preferred branch
has excess mean about .78935 and lambda about .2506, giving
over .0074 above target. The earlier adverse calculation fixed
the seven packet probabilities before deciding how to use the
outside bits. Here the outside bits and packet are drawn jointly.

## 4. Three observations

Consider the exact second tests b+y and y+z, where z is another
fresh free item. Inspect the proposed third query after two hits.
Allow a subset of the four or five group positions and j additional
fresh free items. Use t=1 throughout. Omit empty or forced queries.
For j>=4 take only four fresh items as a private third hit.
Otherwise use the exact third test.

* Prefer a miss when the third test consists only of one to
  three fresh items, or is just c in the b+y case, or is just
  b, c or z in the y+z case.
* Also prefer a miss for c plus one fresh item in the b+y case,
  and b or c plus one fresh item in the y+z case.
* **Exception.** For y+z followed by z plus one fresh item,
  do not select a block by this table.
* Prefer a hit in all remaining listed cases.

There is no class 1 contraction here. The second bullet gives
Z_1 exactly one. Elsewhere in the covered cases Z_1 exceeds
one. All preferred means exceed M. The test enumerates 132
nonforced third masks with j=0 through 4, counting the group
subset separately even when four fresh items alone suffice.
For the private reduction use the empty group subset with j=4.
The exact calculation reduces powers using 4p^2=6p-1.
The exception is a limit of the table, not an impossibility
claim. The exact second query R_3 is also outside these tables.

## 5. Exact count under adaptive grouping

Here are details because separate fixed types for the packet
and free populations would not justify the joint draws.

First sample the constrained exterior on its near-mean layer
using [Layer](LAYER.md), leaving all initially free exterior
slots for the process below. Choose the exterior count within
O(1) of its mean so the leftover total for packets and free
items is feasible. This is possible by the same bounded
rounding convention as for the separate packet layer. In more
detail the remaining slots have every weight from the number
of packets to their size. For a growing remaining population
the desired mean is linearly far from both endpoints. For a
bounded one clamp its residual count to this interval and shift
the large exterior layer by O(1). A bounded constrained exterior
can be assigned an attainable count near its mean. If both
populations are bounded absorb the whole terminal estimate in
the constant error.

Draw a selected group before observing its first query, including
any items reserved for later tests. For ordinary observations
draw each needed new packet separately with the seven probabilities
of Delayed pair and each new free bit with parameter p. Use
deterministic ordering within a query. Until the cutoff below,
each draw given all earlier data has expected weight equal to
the sum of its individual targets, regardless of the past.
The maximum group size is nine. All choices of groups are
public, including which labels are reserved. At termination
complete any unused items in canonical order.

Stop random drawing at the first draw boundary where the residual
required weight is within 10 of either feasible endpoint, or at
exhaustion. At the cutoff fill all still unused labels
deterministically to achieve that weight, respecting positivity.
This filling is hidden. Continue making public selections as
before, as if the bits were assigned when needed. Before cutoff
any draw leaves a feasible residual weight since it consumes at
most nine slots. Previously observed answers are witnessed by
the assigned data. Pair projections preserve the total by
subtracting one from the required count and keeping a spare
equal to the double indicator. Thus all public observations
with positive probability have completions in the full family.

Let R be the number of slots filled at cutoff. The sum of
weight deviations of successive random draws is a stopped
martingale with bounded differences over at most n draws.
Its expected absolute final value is O(sqrt(n)) by the second
moment bound. The target weight on R remaining slots is at
distance at least min(p,(mu-1)/3) R from either endpoint.
The actual residual differs from it by the stopped deviation
and O(1). Hence E[R]=O(sqrt(n)).

The full labeled assignment recovers the sequence of random
draws and the cutoff by replay. The constrained exterior is
part of that assignment. Its entropy therefore adds to the
sum of the conditional draw entropies. Ordinary packet draws
use H(pi)=a mu+B(3-mu)-1-Pr(D) as in Delayed pair. For free
bits use h2(p)=ap+Bq. Deterministic tail slots cost O(R)
in missed initial entropy and any lost initial double
accounting, even if later treated as part of a block.

For clarity on answer entropy, the public history consists of
past answer strings, with all actions determined by these
strings. Projection does not publicly disclose the spare.
Pad the process by null strings at termination. On ordinary
steps keep the unconditional public tangent bounds of Split
width. For special blocks only, upper bound the answer entropy
by that conditional also on the cutoff index plus the conditional
mutual information with this index. The sum of the latter
costs over selected steps is at most the entropy of the cutoff
index, O(log(n+1)), by the chain rule over all steps. The
index is the number of random draws, so it identifies whether
the block was drawn before cutoff. When it was, use the binary
comparison code of section 2. Although additional conditioning
can bias the class probabilities, the expected code length
averaged back over indices on this event is h2(lambda). In
fact the decision to make this random draw precedes its class
choice. After cutoff charge at most three bits per selected
block. This costs O(E[R]) because every such block requires
a still unused packet. Ordinary projection losses and the
singleton exception are handled as in Split width and Packets.

## 6. Transfer of the ordinary steps

Use a reference process with a cutoff index chosen uniformly
from 0 through n, independently at the start. Count draws in
exactly the public ordering above. Always give ordinary packets
and free items their independent base laws. For special blocks
before the reference cutoff use the stated joint law. After it
use a uniform law on group assignments with the original triple
positive. This ensures support even for deterministic tail
choices. For the constrained exterior use the product conditioned
on its positive clauses without the total restriction. Follow
the same public rules on histories possible under the actual
law, completing arbitrarily elsewhere.

The relative entropy of the actual full data against this
reference is O(sqrt(n)). In the reference mixture retain the
summand whose index equals the realized actual cutoff. This
costs at most log2(n+1) in the log likelihood ratio. Before
that cutoff the draw probabilities cancel. Each remaining
slot costs at most a constant in negative log probability,
and the exterior costs O(log(n+1)) by Layer. This argument
compares probabilities of complete data by replay, not laws
conditioned on a future stopping event.

For each fixed reference index the conditional estimates (1)
and (2) of Split width hold on ordinary observations. At a
fixed public history, special groups occupy disjoint sets of
slots and no ordinary packet participates in a special block.
Their assignment factors need not be monotone, but they
involve only excluded positions. Their own earlier restrictions
and projections are internal to each group at creation. Later
OR constraints are increasing on unfixed slots. Conditioning
on all special data therefore leaves the same one-bit upper
bounds for ordinary positions and the same orientation law at
an unseparated good pivot. A private query ignores its extra
positions, including when it ends the block. The bounds hold
uniformly in the reference index and hence for its posterior
mixture as well.

Apply both record-scheme chain rules of Split width section 4.
The constant positive slack of its finite table absorbs small
total variation errors. The expected number above the fixed
tolerance is now O(sqrt(n)), still sufficient. This proves the
estimate under the dependencies stated above. It does not pay
ordinary narrow splits in general or control exposed arms.

Run python -B -m unittest test_joint_draw test_split_width.
The tests check the finite probabilities, means and masks,
not the adaptive proof.
