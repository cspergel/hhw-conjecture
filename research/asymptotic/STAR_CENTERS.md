# Removing overlapping positive pairs supported by stars

Unreviewed local extension of BEYOND_PAIRS.md. The checkpoint and summation conventions there apply. No priority claim. The conclusion is necessary for a linear saving, not a resolution of strict HHW.

## Statement

Use 2d<n≤3d, T≤(1−ε)n, 0<ε≤1, ε³n≥32768 and the same L,q,K as BEYOND_PAIRS. At an actual history keep only distinct minimal residual positives as there. Form the graph of the two-element sets. In this graph apply the following operation until it no longer applies.

* If a center has at least j neighbors of degree one, delete the center and all incident edges. Ignore isolated vertices. The operation never deletes an edge of a different component.

Use j=4. On one feasible path at least εn/18 different histories each have more than q/(2K) pairwise disjoint obstructions drawn from

1. original minimal residual sets of size 3 through K, and
2. two incident edges **still present after the operation** on the graph induced by accessible labels of the current epoch, defined below.

The same path has the stronger j thresholds below on the ordinary histories selected in each epoch. The first type uses the original minimal sets, without modifying them when graph vertices are deleted. Every label in the counted obstructions is individually ambiguous. In particular, in this induced graph an arbitrary number of separate stars with four or more leaves, even with extra edges between their centers, cannot by themselves account for a linear saving.

The epoch slope u is chosen by the path construction and kept fixed through the epoch.

    0 ≤ u ≤ .70          j=2
    .70 < u < .72        j=4
    .72 ≤ u < .76        j=3
    .76 ≤ u ≤ 1          j=2

When j=2, only components beyond isolated edges and isolated stars can contribute a surviving fork. At larger j, smaller stars can also survive. A literal path still has many other histories with no asserted restrictions.

## A point about the actual pair graph

The ordinary graph on accessible slots at an epoch prefix need not be a union of components of the literal graph. An already privately explained positive can be an edge from an earlier fixed defective to a current slot. Restricting a four-leaf star to two leaves and its center already changes the j=4 result. The deletion process is monotone under *deleting eligible centers*, not under arbitrary vertex removal.

To see order independence, an eligible center retains all its private leaves until it is itself deleted. No such leaf can become eligible while its edge to the center is present. Thus eligibility persists through other eligible deletions. By induction every sequence continued to exhaustion deletes the same centers. The same argument shows that decreasing j can only enlarge the eventual deleted set.

## Checkpoint rule

Use the ordinary transcript, the singletons F and the minimal family H after removing them as in BEYOND_PAIRS. For the moment run the deletion operation on the **ordinary** pair graph in H. Let C be the deleted centers. Record j private leaves at the instant each is deleted. These recorded stars are vertex-disjoint, since recorded leaves become isolated and cannot later be centers or leaves. They are disjoint from all remaining edges.

Discard every set of H hit by C. For the family left, use r,R,P as in BEYOND_PAIRS. Thus R hits all remaining large sets and all intersecting pair unions, and P counts the residual matching. End the epoch at the first ordinary time t≥L with r≤q, or at 2L. Fix C defective in addition to F and R. The recorded leaves need no fixing unless used in R. With c=|C|,

    D=f+c+r+P ≤ t,     m=D+G,     X=3D−m.

Charge each center one distinct recorded edge, separate from the tests used for the other terms. The slot and feasibility bounds are unchanged. No credit is claimed for the centers. Only the matching gets pending credits.

## Weighted inequality

Put a=1+2u, b=1−u. As before it suffices to find a terminal transcript with G≤20L and

    t+P ≥ a(f+c+P)+bG−1.                                     (1)

For u≤.70 run the unrestricted auxiliary policy from ADAPTIVE_BLOCKS §§2–3 and append one singleton per matching edge as in BEYOND_PAIRS. The middle policy remains nonnegative through b=.30 since 2b−3(.5−b)≥0 there. No strict margin is needed. In particular at the endpoint a degree-two hit exposing three ends may have zero gain.

Every recorded star with any auxiliary fixed defective can use one such defective to pay a. These charges are disjoint from F and the matching. Consider a recorded star with no such defective. For any recorded edge its positivity must be implied by the auxiliary restrictions. Since all unfixed positions can be set to one, and constraints have size at least two, neither endpoint can be fixed good and the edge itself must be a required pair. Otherwise set both endpoints to zero and all other unfixed labels to one. In the pending-only policy this is impossible for two intersecting edges. In the middle policy a pending pair also cannot meet another required pair. Hence both edges occur among the active clauses. They use the entire degree of their center.

Write ρ=.5−b. The two clauses pay 2 toward a=2+2ρ. Each degree-one leaf contributes its end charge ρ. For each degree-two leaf use ρ from its other clause. This is never one of the two reserved clauses of any unpaid star, by disjointness. A clause pays at most 3ρ≤.6 out of its unit charge this way. Thus even simultaneously all unpaid stars are covered. In the partial score inequality keep these active charges before dropping auxiliary pending credits. This proves (1) at low and middle slopes.

For u>.70 use independent bits as in BEYOND_PAIRS but change the probability to

    p=max(1/9,1−2^(−b)),     x=2^(−a).

Then 1−p≤2^(−b) and each recorded star costs probability at most

    p+(1−p)p^j ≤ x.                                            (2)

Indeed in the constant-p region even j=2 gives 1/9+8/729<1/8≤x. Otherwise x=1/(8(1−p)²). For p≤.188 its derivative in p is at most 1/(4(.812)³)<1, while the derivative of the left side is ≥1 for j≥2. It therefore suffices to check the largest p in each range. Rational upper bounds .188, .177, .154 for b≤.30,.28,.24 respectively suffice, with j=4,3,2. See the exact integer checks in test_star_centers.py.

In particular p≤x. The singletons, recorded stars, matching edges and negatives use disjoint labels. Ignoring all other requirements bounds transcript probability by

    x^(f+c) (2x)^P 2^(−bG).

The same tail and prefix-code calculation gives (1). The summation of BEYOND_PAIRS now applies unchanged, giving εn/18 ordinary histories with r>q. For v<0 use u=0 with the all-defective ordinary transcript as before.

## Which graph is certified?

Apply the sampling and maximal packing proof of BEYOND_PAIRS to the family remaining after removing the centers. Its graph is the terminal ordinary graph. Accessible labels here are those free at epoch start or released during the epoch, excluding current negatives and F. Every earlier or skipped positive still contains an earlier fixed defective, a redeemed defective or an entire hidden pair. Hence no such positive reduces to an edge or singleton entirely on accessible labels. The ordinary graph really is induced. Order independence and the threshold comparison give the j=4 conclusion even where the proof uses smaller j.

## A separate full-history bound

Define W as the maximum number of disjoint configurations in any actual history where a configuration is a minimal residual set of size at least three, a triangle of minimal pairs, or a path of three edges on four distinct vertices made of minimal pairs. The path need not be induced. For a sequence of trees with W=o(n) we obtain

    T ≥ .96n − o(n).

In particular this allows an arbitrary number of overlapping pairs in separate stars of any size. It leaves smaller proportional savings open.

Here is a finite version for T≤n. Choose any positive integer L, set B=22L, and use fixed epochs of L ordinary tests with j=2 throughout. At each endpoint fix a set R hitting all large minimal sets and all triangles and three-edge paths before taking centers. The surviving graph is a forest of stars and isolated edges. Indeed cycles are forbidden and each component has diameter at most two. Take all nontrivial star centers and the remaining matching. The accounting proof is unchanged with this order. Use a minimum R so each of its members has a private configuration, thus a distinct removed pool. The residual stars and pairs are disjoint from R.

For any integer A≥4 and 0<δ≤1, we can take

    r=|R| ≤ A W + δn + L exp(−δA) = Q.

Take a maximal disjoint packing of configurations of size ≤A and use their union. Independent sampling at rate δ and repairing uncovered large sets covers the rest with the stated expected additional cost. These configurations persist as literal configurations even if extra edges exist outside the ordinary graph.

Given potential slope u, use the policy at u itself outside (.70,.76). Inside that gap use .70 up to and including .72, and .76 thereafter. Call the actual slope used w. Both endpoints support j=2. Then

    t+P ≥ m+wX−3r−1 ≥ m+uX−.04m−3r−1,

since −m≤X≤2m and the two rounding errors are at most .02 and .04 respectively. The all-defective choice at negative v is unchanged. Summing as in BEYOND_PAIRS and using Σm≤n gives

    T ≥ .96n − 4B − 2√(Bn) − (3Q+1)n/L.

For W=o(n) take A=max(4,floor((n/(W+1))^(1/4))), δ=1/√A and L=ceil(n/A^(1/4)). Then B=o(n) and Q=o(L), giving the stated result. This uses no claims of persistence of minimality across different histories.

## Remaining gap

At u=.70 the independent product route alone fails even for a single two-leaf star. It requires p≥1−2^(−.30)>.187 to pay for negative labels. The star probability is then greater than .187+.813(.187)²>.19>2^(−2.4). This refutes that specific product estimate, not the desired stronger lower bound. The deterministic argument covers .70 itself. Extending it past .70 or narrowing the rounding gap would improve the full-history coefficient. The finite checks in test_star_centers.py do not certify the general proof.
