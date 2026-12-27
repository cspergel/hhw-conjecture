# Paying for a predictable positive test in an induced K₂,₃

Unreviewed local extension of DENSE_BLOCKS. This changes the obstruction statistic and the upper probability argument. It does not exclude every K₂,₃.

## Proposed statement

At each history of the original tree, remove all labels in negative tests from earlier positive pools. Call the results residual sources, before dropping supersets or repetitions. Form the minimal family and its pair graph as in DENSE_BLOCKS. For an induced K₂,₃ on S, say it has a qualifying test if one positive test Q satisfies all the following.

1. Its residual source **now** is one cross edge xy, with x in the two-vertex side. Other tested labels may have been removed by later negative tests.
2. Immediately **before Q**, each of the five other cross edges was already a residual source.
3. Immediately before Q, every residual source meeting S outside {x,y} contains one of those five edges. In particular extra requirements on the two tested endpoints and exterior labels alone are allowed.

Count only induced K₂,₃ without a qualifying test, along with all induced four-paths and minimal pools of size at least three. As usual pack on individually ambiguous labels and let J be the maximum path sum of the packing numbers. Under J=o(n²) the proposed conclusion for 2d<n≤3d is T≥n−o(n).

The test must be checked against the history, not inferred from the final graph. In particular formation of several edges by one later miss need not qualify. The raw-source convention avoids inferring independence from a graph that omits earlier constraints.

## Why qualifying tests are predictable

Use the projected ordinary tree and product law of DENSE_BLOCKS. For now apply the three conditions within this tree, treating incoming fork edges as initial sources. All five other pairs must be present before Q, so it is a genuine ordinary query in this definition.

For independent p-bits on S the full six-edge event has mass H=p²+p³−p⁵. With just the five edges, failure of xy requires x,y good and every other vertex defective, of mass q²p³ with q=1−p. Condition on exterior bits. The other requirements, apart from supersets of the five, impose only increasing restrictions on x,y. They either allow their joint zero and impose nothing, or exclude that zero. Thus the conditional probability h of a hit on Q is at least

    H/(H+q²p³) ≥ 1/(1+pq²) > .89,

since p≤.185 and p(1−p)² increases up to 1/3. Extra positions in Q cannot lower this bound. There is no conditioning on the future answers in the calculation of h.

## Overlaps and the terminal plan

At the epoch endpoint remove singletons and the exceptional cover of the new obstructions. The induced graph has no four-path and every remaining induced K₂,₃ qualifies, with tests evaluated before the deletions. The same holds on induced subgraphs.

Two different independent pairs cannot both make qualifying K₂,₃ graphs with the same independent triple. Order their qualifying source tests by time, breaking ties arbitrarily. Take a vertex of the earlier pair outside the later pair. Its three edges to the triple all have sources at or before the earlier test. Choose an edge to a triple vertex other than the later tested triple endpoint. Its source is strictly earlier than the later test even in a tie, since its final residual differs. Before the later test it touches a protected vertex and cannot contain any of the five required edges, as those edges survive intact and its own final residual is a different pair. This contradicts condition 3.

Use the recursive graph proof of DENSE_BLOCKS, separating connected components and fixing universal vertices when needed. Whenever a connected component has no induced K₂,₃ use the former plans unchanged. For a component containing one, a universal vertex if present is outside that copy. Fix it and recurse. At size six its child is the five-vertex copy of mass at least p², so the extra mass ratio above p times child mass is at most 1+qp², covered by r₀⁵/R. At larger sizes use the earlier universal-vertex induction, carrying along any extra factors below.

Otherwise the complement has at least two connected components, none singleton. An independent triple lies within one complement component. Every other complement component contains a nonedge of the original graph. The overlap argument forces exactly one such outside component consisting of a single pair A, since a connected complement component of size at least three provides two distinct nonedges. Hence A is joined to all vertices of the remaining graph B, of size l≥3. Fix both vertices of A defective, recurse on B, and charge one qualifying source for A and the triple. Charges are distinct. That source ends in an edge using A, whereas further charges use only vertices of B. Separate components have disjoint edges.

Write P_B for the product mass of B. Since an independent triple can be left free, P_B≥p^(l−3). The original mass is at most

    p² P_B + p^l ≤ (1+p)p² P_B.

With the old notation x=s^a, R=(1−s)/s, p≤Rx and r₀ the graph rate, the ratio above the desired price for fixing A is at most

    (1+p) R² r₀^(−2l) (R/r₀)^(2 floor(l/3)) ≤ s^(−.1).

Here 2l new edges pay the rate, and bare fork children need the displayed correction. The maximum bound is at l=3 since r₀²≥R/r₀. The script checks both choices of s at the smallest corresponding rate. Thus for m non-bare edges the old bound r₀^m s^C on the non-bare component mass acquires only a factor s^(−.1W), with W the number of charged tests. The price bound C≤am still holds. No new inventory is needed.

## Paying for all charges at once

Use the actual node divergences of SPLIT_GAP with z=1−s and τ=−log₂ s. Write K for the expectation of their path sum. On each path every charged node contributes at least 2.8(.89−.515)² bits by the quadratic divergence inequality. This pathwise comparison is valid even though the choice of charges depends on the leaf.

In the short interval of SPLIT_GAP the mass inequality of UNIVERSAL_VERTICES §5 becomes

    E[C−t] ≤ .000032 E[G] − K/τ − .03 E[e] − .009 E[m] + .1 E[W].

Here C now denotes the full signed leaf cost of that section. The mean and label arguments still use only bare forks. In particular they never need product independence inside B at the leaf. Improve .755 to .746 in the node inequality (5) of SPLIT_GAP by the same four quadratic checks. The resulting second bound is

    .8 E[C−t] ≤ −.054 E[t] + 500 K + 10 E[e] + 4.5 E[m].

Add .00125 times this bound. Since E[G]≤2E[t], the t term absorbs the negative-label loss. The coefficients of e and m remain negative. Finally

    (1/1.1−.625) · 2.8(.89−.515)² > .1,

so τ<1.1 leaves enough divergence to absorb the entire W term. Outside the short interval use the same expected log-ratio identity instead of picking a leaf by reference mass alone. The direct graph and negative estimates give E[C−t]≤−K/τ+.1 E[W]≤0. The safe-tail selection of SPLIT_GAP applies in both cases. In deterministic epochs the surviving auxiliary graph still has maximum degree two after the fixed vertices are removed, so the four-cycle argument is unchanged.

## Relating the ordinary and original histories

Use the exceptional cover and stopping time in the ordinary tree, evaluating qualifications there. For the packing comparison we need only that a literal qualification for an ordinary copy also qualifies in the ordinary tree. At the selected safe prefix all its vertices are accessible. Every pre-epoch positive is certified by a fixed defective, a hidden edge or an incoming fork edge, as in AVERAGED_CONFIGURATIONS and CYCLE_SLOTS. A hidden edge that is redeemed has a permanent witness. Thus pre-epoch sources becoming pairs on these five accessible vertices must be incoming edges. Skipped positives during the epoch likewise cannot become such pairs if certified by a fixed or hidden witness. A literal qualifying Q cannot precede the epoch, since all six edges would then have to be incoming fork edges, impossible in a disjoint fork forest. It cannot be a redemption or forced hidden hit. Keep ordinary queries even if their answer is determined by other ordinary positives. Tests already hit by permanent witnesses may be skipped.

At the time of Q the five previous literal pairs on these vertices therefore occur among the incoming edges or earlier ordinary sources. Every incoming edge has a literal pair source at epoch start, and ordinary hits have their physical sources with negative labels removed. A projected source meeting a protected vertex must consequently contain one of the same five pairs. No negative label used for this comparison is omitted. Future release of virtual slots names previously hidden labels and does not change an earlier ordinary pool. Thus all three conditions pass to the projection. This direction suffices to count ordinary unqualified copies among the original unqualified copies. Use the earlier ambiguity, reserve, averaging and extraction proofs. The classification of a copy refers to the original history before any independent restriction.

## Scope and checks

test_closing_pairs.py checks constants by rational arithmetic, two endpoint examples with 256 exterior and endpoint restrictions each, and the overlap argument for shared and disjoint pairs. It does not certify the general proof. The remaining alternatives are large minimal pools, induced four-paths, and copies of K₂,₃ without the specified history. Even for the latter the conclusion requires high packing at many histories, not merely one late miss.
