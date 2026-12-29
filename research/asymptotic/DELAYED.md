# One optional outside item suffices for recovery, two can defeat it

Unreviewed AI-assisted research draft. This settles the number of
successive outside items needed to defeat one particular local
bound. The asymptotic group testing conjecture remains open.

## 1. Precise scope

Use the auxiliary product experiment of [Paired side tests](SIDE_MATCH.md).
Keep its disjoint openings, matching, two side tests, prescribed draws
and scoring. After a side hit continue until the component and every
outside item introduced to it have been identified. The policy may
delay or omit any introduction. Each additional item is an independent
p-bit and joins just one component. A new one can be introduced only
after all previous outside items on that component are determined.
Local tests are noiseless ORs and earn one minus the conditional
answer entropy in bits. No further projections or private moves
are used. Neither the numbers of tests nor the times of introduction
are prescribed.

In this experiment the smallest uniform allowance per component
that permits a negative linear total score is **two**.

* With at most one, every such continuation covers the linear loss
  with a strict margin, up to an additive constant.
* With at most two there are explicit complete local continuations
  with total expected score below -.00025 m for m openings.
  This improves the three-item example of [Renewal](RENEWAL.md).

The statement concerns the two positive successor shapes and their
combined score with the openings and side tests. The experiment
leaves the same other positions unpriced as in Renewal. It imposes
no exact total on its draws. A negative score here does not give a
saving tree in the original problem.

## 2. Numerical comparison

| Successor | Lower bound, one optional item | Upper witness, two optional items | Witness depth | Expected outside count below |
|---|---:|---:|---:|---:|
| First hit, joined triples | .08998 | .07947 | 16 | 1.063 |
| Second hit, five-edge path | .09998 | .08728 | 13 | 1.290 |

These are bounds, with no assertion of optimality of either witness.
Interleaving disjoint components by public history is allowed. The
posterior factors across components since each actual test is local.
One may freeze independent exterior data to view the policy as a
local adaptive tree. Unused outside bits remain independent.

The expected number of matches lies between (.519 m-1)/2 and
.26 m. By Paired side tests an opening loses at least .01696
and by Shadow at most .01717816. The two further side tests earn
between zero and .0034 per match. The two successor probabilities
are respectively in (.466,.467) and (.271,.272). Thus for the
one-item lower bound use

    .466(.08998) + .271(.09998) > 2(.01717816)/.519.

For the opposite direction use

    -.01696 + .26[.0034 + .467(.07947) + .272(.08728)] < -.00025.

The two-item policy needs fewer than .221 m additional bits in
expectation. By the common-pool argument of Renewal, ceil(.222 m)
additional bits suffice for the same linear upper bound up to
O(1). For this argument use the same independent matched trials,
each using at most two additional items. The expected use is below
.26 m [.467(1.063)+.272(1.290)]. If the pool is exhausted, finish
the remaining components individually. The count excludes the m
original partners.

## 3. Two-item witnesses

The diagrams delay0.json and delay1.json are for the first and
second hits respectively. Start at the last row. Row zero is
terminal. Other rows contain an introduction flag, OR mask, miss
child and hit child in that order. The flag is applied before the
test. Both children have smaller indices. Use the eight positions
and positive clauses of [Six local observations](LOCAL_SIX.md).
Bit 256 denotes the most recently introduced outside item.

The search kept several splits close to a balanced answer and
compared estimated continuation costs. Crucially, it compared
introducing an item now with delaying the decision separately
in the two subtrees. Search choices are not trusted by the proof.

The replay in test_delayed.py samples both outside items at the
start and keeps their labels distinct. No mask may use a future
item, and all surviving words must agree on the first outside
item at any second introduction. A leaf fixes all introduced
bits and all local positions. The verifier also checks that every
unused suffix is still possible. It explores both answers,
checking masks, nonempty children and every reachable history
of a shared diagram node.

Use the proxy weights from Renewal with up to ten factors. Put
f=99997/100003. Each bit weight has relative error below .000002,
so both the true probability of a node and the conditional
probability of either answer there are between f and 1/f times
their proxy counterparts. For the smaller proxy answer probability
s use the upper gain bound of Renewal at y=fs. Multiply by the
proxy mass of the node and round up. Sum, divide by the proxy
root mass and then by f. This last factor is needed only once
since a node corresponds to an event on the same ten positions.
The same weighting bounds the expected number of introductions.

## 4. One-item lower bound

The Rust program verify_one_item.rs uses two bitsets of feasible
core words, one per possible value of the outside bit. Before
introduction use just the zero set as a placeholder. A state V
includes the remaining introduction count k. When k=1 it can
replace the placeholder with both values and decrement k. Tests
on the placeholder are equivalent to dropping it. An informative
test partitions V into two nonempty proper subsets. These moves
decrease (k,|V|) lexicographically. Redundant tests can be deleted.
Stopping at a singleton costs zero. Thus there is no artificial
test horizon.

Use masks as in Six local observations. For each joint word start
with 10^14 and successively multiply by each proxy bit probability,
rounding down after each factor. At most nine units are lost, and
each feasible rounded weight is checked to exceed 30 million.
Together with the bit errors, the ratio of the true to rounded
word weight, after accounting for scale, is in [.99997,1.00003].
Within a period between introductions the comparison simply
conditions on the answers. A history in a period has probability
ratio at least f. At introduction restart with rounded weights
restricted to the surviving core and both possible outside
values. The true law restarts in the same manner with exact
weights since the old placeholder was constant. Thus the ratio
for reaching any node in the two periods is at least f^2>.9998.

For a test take the smaller rounded conditional answer probability,
round down to units of .0001, add two units and cap at .5.
This bounds the smaller true answer probability above since
1/f-1<.0001. At this value q lower bound the gain by

    1-H(q) = sum over j>=1 of (1-2q)^(2j) / [2j(2j-1) ln 2].

The series follows by integrating the derivative of binary
divergence from one half. Keep 256 terms, rounding powers and
terms down in units of 10^(-14), and use .693148 for the upper
bound on ln 2. Call the result rounded down in units of 10^(-8)
g. It is nonnegative.

For M(V) the sum of rounded weights, minimize integer costs over
all possible actions.

* For each nontrivial OR split take M(V) g plus both child costs.
* For introduction to W take the floor of M(V) times the cost
  at W divided by M(W). There is no answer gain for introducing
  a bit.
* Also allow stopping at cost 40000000 M(V), which only lowers
  the minimum.

Normalize by the root mass and 10^8 and multiply by .9998. This
lower bounds the true expected score by summing over the nodes
of any fixed policy and then minimizing. The introduction rescaling
implements the restart of the rounded distribution.

Each request only needs the cost up to a specified budget. At a
split skip any immediate cost reaching the incumbent, and request
the two child costs successively up to the remaining amount.
At an introduction request the child up to the ceiling of the
budget times M(W)/M(V). Thus a result below the clipped request
is exact for the capped recurrence. Equality is a reusable lower
bound. Hash collisions can evict entries, and only matching
bitsets and introduction counts can return cached results.
Modular multiplication is used only in hashing.

## 5. Verification

From this directory run

    python -B -m unittest test_delayed test_renewal test_side_match test_local_six
    rustc -O -C overflow-checks=yes verify_one_item.rs

Then run the resulting verify_one_item executable. The two roots
have 21 and 96 core words. The respective lower bounds in billionths
are 99980000 and 89982000. The Rust search is a separate verification
step outside Python test discovery. The certificates and these
checks are local to this comparison.
