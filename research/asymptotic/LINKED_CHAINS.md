# Joining arbitrarily many triples along paths and closing rings

Unreviewed research draft with AI assistance. This extends [Double arms](DOUBLE_ARMS.md)
within the [smooth inventory](SMOOTH_INVENTORY.md) comparison. The global
number of unpaid moves remains uncontrolled.

## States and prices

Use [Third arm](THIRD_ARM.md) for the old components. Write a chain as
(a0,...,ah) with h disjoint triples in order. Each interior length counts
the positive pair edges between consecutive triples and is at least one.
The outer lengths count pendant edges and may vanish. The two incident paths
use different positions in a triple. All other vertices are distinct.
Use P for h=0, T or D for h=1 with a zero end, and E for h=1 with both ends
positive. In particular (1,1) is Z. A ring has h cyclic connecting lengths,
each positive, with length at least three when h=1. Write m for total pair edges.

For chains with h>=2 and all rings use

    H = m + 1.324h,    L = .40m + .50h.

E retains H=m+1.324 and L=.40m+.20. A free item moved into a path
already occupied a slot, so extension does not change the total slot count.

## Terminal estimate

Assign each connecting path in full to the triple preceding it and give each
pendant to its own triple. The event assigned to one triple has at most two
arms. With zero arms its product probability is 1-q^3. With one or two arms
use the recurrence of Double arms. For lengths including zero, the nine
bases with each length in {0,1,2} give probability at least
2^(-1.324-i-j) by exact rational checks and monotonicity. Use the true
golden p for the convex recurrence. For a one-triple ring the far end is
identified with a different triple position. Identification cannot decrease
the probability. Conditional on all other bits, two increasing requirements
on independent copies hold jointly with probability at most that for one
shared copy. Each copy appears in a separate clause, so the only strict
case is when both are required, replacing p squared by p.

The assigned events can share endpoints. Increasing events under independent
bits have intersection probability at least the product of their probabilities.
Indeed condition on one bit and induct on the rest, using the nonnegative
covariance of two increasing functions of that bit, then iterate over events.
Multiplication gives the required 2^(-H). The single-triple T returned by
simplification still uses the earlier packet estimate at its own price.

## Moves

Call an outer vertex at the end of a positive-length pendant a leaf.
The following new rules apply to E and chains with at least two triples,
and where applicable to rings. Keep all earlier paid choices on old states.

* Join two distinct such chains at queried leaves by requiring their pair.
  Closing two leaves of one chain gives a ring. Extend a leaf by a queried
  free item or join it to an endpoint of P of length at least two.
  These hits allow arbitrary padding. The high price increases by at most
  one. The low increase on a chain join is .40 plus .30 per E input,
  at most one. Closure adds at most .70. A free path of length r costs
  at least .40r-.43 at low and at least r at high, which suffices.
* At any degree-two position fix it defective. Inside a pair path remove
  two edges and split there. At a triple attachment remove the triple and
  the incident edge. Keep all remaining paths, including the other arm.
  On a ring this opens a chain. At a private triple position a fixed hit
  deletes just the triple. For a singleton there is also a miss replacing
  the triple by the pair between its remaining positions, merging the
  adjacent paths. A ring with no triple left becomes an ordinary cycle.
* At a leaf a fixed hit shortens its pendant by one. A singleton miss
  forces its neighbor defective, deleting two edges if available. With
  length one it deletes that edge and the terminal triple, retaining the
  next connecting path as a pendant.

## Cost verification

Use excess in (1) of Smooth inventory divided by z, written high plus
s times low with s=(1-z)/z. A fixed hit contributes 2-2B <= 1.38850
at high and zero at low after the test. For E the exact checks in
test_linked_chains.py cover all cuts, singletons and fixed hits by capping
each arm at five for endpoint moves. For interior cuts cap the two pieces
independently at three and the other arm at three. All prices beyond these
thresholds have identical slopes on both sides. The private miss gives
P(i+j+1), already affine. The private hit leaves Pi and Pj, with excess
at most 1.38850+.778-1.324=.84250. A leaf hit costs at most .38850
in excess. Neither increases L.

For the other new shapes compare each output with the displayed linear
prices, including zero triples. P contributes corrections at most (.389,0),
D or T at most (0,.10), and E at most (0,0). The only strictly positive
low correction is D1, whose high correction is -.283. A cut inside a path
therefore has high excess at most 1.38850-2+.778 if both outputs were P.
In fact at least one retains a triple, so the upper bound improves to
1.38850-2+.389 < 0. Low excess is at most -.80+.20. A junction hit has
high excess at most 1.38850-1-1.324+.778 and low at most -.90+.20.

A private hit leaves at most one P. Its excess is at most .45350-.50s
unless D1 occurs, in which case it is at most .17050-.30s. The singleton
miss costs at most B-1+1-1.324+.389+1.0s. The .389 correction is needed
only for the ordinary cycle output, where the actual high correction is
.140 and low correction zero. Thus the miss pays through s=.91 for
noncycles (B-1.324+.91<0) and for cycles (B-1.324+.140+.90*.91<0).
The hit pays thereafter. A leaf hit costs .38850-.40s or less. For a
singleton miss with two edges available the excess is at most
2-B-2+.20s (the triple count stays at least two). With one edge it is
at most 2-B-1-1.324+.20s. Both pay through s=1. At z=0 use fixed hits.

All fixed hits on remaining queries in these states thus have excess at
most .844z before division. Each move changes boundedly many clauses,
and the linear terms cancel up to bounded changes even for a large split.
Every label has degree at most two. H-L is bounded by the number of slots
since a ring has m+2h vertices and a chain has m+2h+1. The mean, layer
and stopping reductions of [Smooth paths](SMOOTH_PATHS.md) apply under
their stated hypotheses. This preserves the conditional estimate
T >= n-.844R-O(sqrt(n)) on the modified path. For instance a query on
private positions of two internal triples can require a third incident
path on each, outside these join rules. There is no sublinear estimate
for R here.
