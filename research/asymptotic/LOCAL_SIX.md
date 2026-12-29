# Six local observations recover the paired deficit

Unreviewed AI-assisted research note. Continue the auxiliary
experiment of [Paired side tests](SIDE_MATCH.md) on its two
positive successor shapes. Use no projections or disclosures
during these local observations.

## 1. Restricted recovery

Suppose each positive successor receives six informative
assigned-only tests of its own positions, or is identified
locally sooner. Each test may depend on previous answers.
Here informative means that both answers have positive
probability on the current local family before any total is
imposed. Count the expected gain of a test as one minus its
binary answer entropy. Then the following bounds hold under
the conditional product laws in Paired side tests.

| Successor | Six-step expected gain at least |
|---|---:|
| Two A components with positive pair bb' | .080552 |
| Five-edge path | .130620 |

The probability of the first branch exceeds .466. The second
exceeds .271 since .5332(1-.4915)>.271. Thus the unconditional
gain per matched pair from these local continuations exceeds

    .466(.078) + .271(.128) > 2(.01717816)/.519.

This suffices even ignoring the positive gains of the two side
queries themselves. Indeed each opening loses at most .01717816
by Shadow, and the expected number of matches from m openings
is at least (.519 m-1)/2. This covers the linear loss with
a strict margin and at most a constant remainder. Interleaving
disjoint local continuations makes no difference if each
receives its required tests and all selection is by public data.

This result concerns a restricted continuation of a particular
auxiliary experiment. It is not a height bound for the full
logical family. In particular it gives no right to demand six
local observations from an optimal tree. A test can include
outside positions, and in the exact layer an answer can be
forced by the total. To use the recovery more generally one
needs to control early departures or prove a replacement for
the local comparison.

## 2. Finite proof

Use positions in the order x,b,c,e then x',b',c',e'.
On the first branch the positive masks are 7,9,112,144,34.
On the second, delete the two b positions fixed good. The
positive masks are 5,9,80,144,68. The e positions have product
parameter p and all other live positions have parameter z.
Conditioning on these clauses gives the required laws.

For a set V of words let M(V) be the sum of integer proxy
weights. Use independent weights with numerators 190983 for p
and 190648 for z out of a million and clear the common denominator.
By the brackets in Paired side tests, the ratio of each actual
bit weight to its proxy lies in [1-.000002,1+.000002] for
either value. Thus any word or nonempty sum has ratio in
[.99998,1.00002] before conditioning, even for nine positions. Every conditional
probability changes by less than .0001 in absolute value.
The actual probability of reaching any node is at least
99998/100002 times its conditional proxy mass from the root.

For each query take the smaller proxy child fraction, round
down to units of .0001, add two such units and cap at .5.
The resulting y bounds the smaller actual fraction above.
Hence 1-H_bits(y) is a lower bound on the gain at that node.
Use the directed lower logarithms of Pending and truncate
down to units of 10^(-8). Call this nonnegative integer g.

For zero steps or a singleton set take cost zero. Otherwise
minimize over all nontrivial splits into V0,V1 by a local OR
query the following sum for d remaining steps.

    M(V) g + cost(V0,d-1) + cost(V1,d-1).

The verifier stores word sets as bit masks, so two queries
with the same split need only be considered once. It orders
splits by the first term and stops when that term alone reaches
the best complete sum already seen. All continuation terms are
nonnegative. Divide the root cost by 10^8 M(root) and multiply
by 99998/100002. The factor applies once to the sum over nodes
of any fixed policy. Minimizing preserves the lower bound.

Run python -B -m unittest test_local_six test_side_match.
The bounds in the table are rounded down to millionths.

## 3. One outside item is allowed with seven observations

Give each surviving positive shape one additional, distinct,
independent free p-bit. All seven informative queries can mix
this additional position with any local positions, test it
alone, or ignore it. As before stop earlier on local identification,
now of the enlarged set. Use one fixed extra position per component
throughout, without exchanging it for another. The same calculation
with bit 256 included, the p weight on that bit, and depth seven
gives the following certified lower bounds.

| Enlarged component | Seven-step expected gain at least |
|---|---:|
| First side hit plus one free item | .084826 |
| Second side hit plus one free item | .123084 |

The weighted lower bound .466(.084826)+.271(.123084) still
exceeds 2(.01717816)/.519. The verifier checks the proxy errors
using nine positions throughout. No comparison between the
six-step and seven-step numbers is needed.

There is also a stopped version within the auxiliary experiment.
Before the first test crossing the enlarged set, count only the
local observations, up to seven. If the process cuts this sequence
short for any other reason before identification, count that as
a departure too. Let D count the departed components, each once.
Complete each truncated local tree hypothetically by individual
informative tests to its seven-step limit or identification.
At an exit after j local tests the hypothetical continuation
contributes at most 7-j, since each gain is at most one.
Thus the same aggregate bound holds for the counted local
prefixes after subtracting at most 7 E[D]. This uses independent
sets at birth with no prior outside observations on their labels,
and adaptive decisions based on public history. One can freeze
all exterior inputs independently to see the local policy through
its first departure. The estimate gives no control on D and
includes no gains for the crossing tests themselves.
