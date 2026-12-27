# Global bounds without assuming payment at the last checkpoint

Local unreviewed research draft. This uses the pair accounting in BEYOND_PAIRS and the star-forest reduction of STAR_CENTERS. It does not assume that unresolved stars can always be charged at the end of FIXED_FORK_PRICE.

## A real endpoint obstruction

Take c disjoint forks, each consisting of two positive pairs with a shared center. Take exactly c defectives on these 3c labels. There is just one possible assignment, since every fork needs a defective and only its center hits both edges alone. The remaining depth is zero. More free goods can be appended without changing this fact. The history is feasible by querying the two edges per fork on the all-centers input. This example concerns a residual state, without any claim of an optimal prefix.

In particular no universal terminal inequality can refund even a fixed positive amount per fork in addition to the cost of the center-fixed residual problem. At one fork the two positive tests on three items already illustrate the problem. Along a partial history with no remaining tests one cannot invoke the unrestricted identification inequality. This does not disprove an amortized payment earlier in the tree.

## Two global conclusions

Assume 2d<n≤3d and a deterministic exact-count OR tree of height T≤n. Use the following two statistics.

* W counts the maximum number of disjoint configurations at any one feasible history. Delete negative labels from all positives and keep only distinct inclusion-minimal residual pools. A configuration is one such pool of size at least three, a triangle of pairs, or a simple path of three edges in the pair graph. Vertex sets must be disjoint. No induced-path requirement is imposed.
* For 1≤j≤4 define Hⱼ by taking the maximum over actual inputs and subsequences of positive tests on that input. Each chosen test must have at least four labels outside all earlier negative pools. It must contain j defectives absent from **all later chosen tests**. Hⱼ is the maximum subsequence length. In particular H₄ counts a sequence of pools with disjoint designated groups of four actual defectives. The full pools can overlap.

For W=o(n) the following bounds hold as n grows.

    T ≥ (1−.0383466667)n − o(n).
    T ≥ n − (2.51504j−1)Hⱼ − o(n)       for each j=1,2,3,4.

The second bound rules out a fixed proportional saving if W and any one Hⱼ are sublinear. For example, if W=o(n) and T≤(1−ε)n for fixed ε>0 then some input has H₄≥(εn−o(n))/9.06016. The Hⱼ witnesses can differ between j. At width at most four the H₄ tests are disjoint four-sets consisting entirely of defectives. The first bound holds without any assumption on Hⱼ. Neither conclusion settles the unrestricted problem.

## Finite estimates

Take integer L≥1, B=22L, integer A≥4 and 0<δ≤1. Put

    Q=AW+δn+L exp(−δA),
    E=4B+2√(Bn)+(3Q+1)n/L.

The two finite lower bounds are (1−η)n−E and n−(2.51504j−1)Hⱼ−E with η=2(.75752−.70)/3. The first improves the coefficient .96 in STAR_CENTERS. The second uses a different path, and permits an arbitrarily large forest of stars.

Use fixed L-ordinary-test epochs and the pending matching of BEYOND_PAIRS. At epoch start let l be the number of free slots including pending virtual slots, k the defectives still to place in them and g=l−k. Stop if k or g is below B. There are no retained stars between epochs. At a checkpoint with at most 20L new negatives take all singleton positives after removing negatives, then remove pools they hit and supersets. Fix a minimum set R hitting the configurations defining W on this ordinary family. The remainder is a star forest. Fix the centers of stars with two or more leaves. Book the P separate single edges as pending pairs. These steps apply to the weighted policies below. The alternative direct policy has its own checkpoint rule.

The ordinary configurations are literal configurations on accessible labels. Earlier positives are certified by a fixed defective or a hidden pair. Neither can be a subset of an ordinary pool, including after redemption, since the queried member fixed at redemption certifies that earlier positive. Thus, by maximal packing of configurations of size at most A and independent sampling at rate δ for the remaining large sets, r=|R|≤Q as in STAR_CENTERS. There are at most L large sets. The number D of newly fixed or reserved defectives is at most L, since each member of a minimum R has a private configuration and hence its own removed pool. Write G for new goods, m=D+G and X=3D−m.

## Weight thresholds

For a weight w let a=1+2w and b=1−w. The local inequality

    t+P ≥ m+wX−3r−1

holds for 0≤w≤.70 by the middle and pending policies of STAR_CENTERS, and for .75752≤w≤1 by the following small refinement. Here t counts ordinary tests. Choose p=max(1/9,1−2^(−b)), x=2^(−a). It suffices that p+(1−p)p²≤x, since every nontrivial star then costs probability at most x and p≤x. At p=1/9 the left side is less than 1/8. Otherwise put y=1−p. Then 8y²[y(1−y)²+1−y] is decreasing for y>.8 by differentiating its two summands. At w=.75752 one has y>.845291 and substitution of that rational lower bound gives a value below one. The accompanying test checks these comparisons by integers. The remaining product argument, tail cutoff and singleton accounting are unchanged. This only improves a sufficient threshold.

For a desired slope u∈[0,1] choose w=u outside the gap. Inside choose .70 up to u=.70+η/2, and .75752 above that. Since −m≤X≤2m, this loses at most ηm. This proves the local estimate for the first bound.

## An alternative in the gap

For the second bound use the exact weight u outside the gap. Inside, after the usual pending and fixed-label priorities, follow this rule for each ordinary test. Remove fixed goods, including goods fixed earlier in this epoch. If there are at most three remaining labels, answer negative and fix them good. Otherwise choose j of the labels, fix them defective and answer positive. Further tests containing any of those j are answered positive as fixed-label skips. No pair credit is booked by this rule. All ordinary answers are certified immediately. Hence m≤4L, and every prefix is feasible with ample slack.

A negative step costs one and incurs weight at most 3(1−u)≤.9. A positive step costs one and incurs weight at most 2.51504j. Thus the local deficit is at most (2.51504j−1) times the number of selected hits. Over **all** such epochs the selected hits are an admissible subsequence for Hⱼ. The j fixed defectives remain fixed forever and no later selected hit can include any of them. At selection at least four labels survived removal of every earlier negative, including earlier epochs. Every exact completion contains the designated defectives. No independence of different epochs is used.

## Summing and stopping

Put v=l−3k, H=2√(Bn) and use the potential Φ equal to zero for v≤0, v²/(2H) for 0<v<H and v−H/2 thereafter. Use u=Φ′(v) at nonnegative v. At negative v take the all-defective ordinary branch and certify by the star-forest rule, giving G=0 and t≥D. The potential starts at zero and changes by at most uX+2Bm/H since its derivative is 1/H-Lipschitz and X²≤4Bm. Sum over at most n/L epochs and use Σm≤n.

With U outstanding pairs at the stop the actual prefix costs at least Σ(t+P)−U. If k<B, put as many goods as possible in their virtual slots. At least U−k pairs have two possible orientations independently, so some continuation takes at least U−k further tests. Also l≤3B+Φ(v)+H/2. If g<B, an entry from v≥0 gives v≥−B, so l=(3g−v)/2≤2B. A step starting at v<0 cannot reduce g, and an immediate stop with g<B gives l<2B by 2d<n. Then U≤l suffices. In neither case is any payment claimed for a retained star. These estimates give E and the two finite inequalities.

For W=o(n), take A=max(4,floor((n/(W+1))^(1/4))), δ=1/√A and L=ceil(n/A^(1/4)). Then B=o(n), Q=o(L) and E=o(n). The tests in test_global_exits.py check arithmetic and finite cases, not the general proof.
