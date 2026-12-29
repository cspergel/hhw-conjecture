# The shape of a remaining two-component query

Unreviewed AI-assisted research draft using [Narrow](NARROW.md).
The conclusion is a sufficient coverage test. No necessity
of spending a charge on any listed exception is claimed.

## Reduction

Use the revised inventory only. Suppose exactly two ordinary
components are touched and no free items are touched. Allow
arbitrary assigned padding. Except in the list below the query
has a paid response. This includes every such query involving
an ordinary untouched positive triple A_0. The exceptions have
**exactly one** position in each component.

Use the following three kinds of position.

* A in A_m for 1<=m<=56 is b or c, the two triple positions
  off the arm. Write J for the case m=1.
* E is an endpoint of P_2.
* B denotes the position of mask 2 in (5,9,14), and G an
  endpoint of P_4.

The exceptions are all pairs drawn from A and E, allowing
repetition on different components, together with one of B,G
paired with one of J,E. In particular two B positions are
covered. This list is deliberately larger than the set where
the verifier could not find a private hit.

For private hits all other padding, even an open gate, can
be ignored. For the three real-answer checks below, any extra
padding must be assigned. A query meeting two ordinary components
and a free item is already covered by Narrow.

## Enumeration

First remove all submasks individually paid by a private
hit on their own component. In the small menu test every
nonempty subset not containing an entire positive clause,
pruning supersets of paid masks. For the long menus of
Pending it suffices to retain b or the final endpoint in
an arm, and one endpoint in a path, by the private-hit
checks in Narrow and symmetry. The long arm mask consisting
of b and the final endpoint already has its own private hit.
In particular we do not infer payment for a larger mask
by silently using a negative answer on a subset.

For each remaining mask use its component and exception
class, total word counts by weight and miss counts by weight.
Equal records can share the next numerical check because no
projection or preservation of the component is needed there.
For masks on two distinct components convolve total counts
and separately convolve miss counts. Their difference is the
hit polynomial. Use the same check as in Narrow at total
mean M_1+M_2 and price H_1+H_2, requiring a nonnegative
score. This assigns both components on a private hit.

## Three real-answer cases

Write Y for the final endpoint of A_1 and D for the mask
consisting of both endpoints of P_2. Here these names
describe masks, not random variables. For J with Y, E with
Y, or E with D, use the actual OR answer including any
assigned padding. Predict a miss with probability 1/8.

Given the old hidden assignment, if the padding misses, take
seven times the hit polynomial plus the miss polynomial.
If the padding hits take seven times the total polynomial.
In each case divide by eight, implemented by subtracting
three from the price. These are precisely the weights of
the public prediction. Tilt each separately to the required
common total mean. Both checks pass for each case. The
coefficient scaling adds no approximation error. This
calculation counts each labeled word once with its prediction
weight, not seven distinguishable copies.

Indeed, conditional on the old list, append a word drawn in
proportion to its product weight times its prediction weight
times the tilt to its original weight. Its entropy plus
expected log prediction gives the tilted log mass minus the
mean times log tilt and the usual linear terms from Pending.
The actual answer entropy is at most the cross entropy of the
one public prediction. Hence the tested inequality pays the
depth and entropy comparison as in Switch exit. All positions
newly involved are assigned. Keep the actual public answer,
without revealing whether the old padding hit. These three
cases require no new pending state.

## Check

Run python -B -m unittest test_two_contacts test_narrow.
There are 148 records and 11,026 unordered pairs with repetition.
Of these 9,366 use the private-hit check and three use real
answers. The remaining 1,657 are skipped by the stated list.
These counts describe the enumerator after pruning and merging,
not frequencies in a group testing algorithm. At most 118
positions occur in the contact polynomials. The arithmetic
and cutoff explanations of Narrow apply unchanged.
