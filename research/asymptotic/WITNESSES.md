# Disjoint positive pools along a single path

Unreviewed local research draft. This uses only the unrestricted weighted policies and numerical estimate in ADAPTIVE_BLOCKS.md §§2–3. It does not assume a conjecture about exact group testing or any computer lower bound.

## Result

Consider any deterministic adaptive OR tree identifying exactly d defectives among n items, with 2d<n≤3d. At a history delete every item occurring in any negative test from all past positive pools. Set aside singleton pools and every pool containing a singleton positive. Call the remaining sets live. These definitions use just the answers, without deductions from the total. In particular, live does not mean that every member is logically ambiguous.

Suppose the depth T≤(1−ε)n, with 0<ε≤1 and ε³n≥32768. Put

    L = ceil(ε²n/1024),    q = floor(εL/24),
    K = ceil((4n/q) ln(8L/q)).

On one feasible path there are at least εn/(18L) disjoint time intervals of L consecutive post-test histories each. At **every** such history, the live pools from the current epoch alone require more than q items to hit them, even allowing arbitrary labels as witnesses. They include more than q/(2K) pairwise disjoint sets of sizes 2 through K. The epoch starts at most L tests before the first history of its interval. The sets may change with time.

Moreover, put s=floor(q/(2K))+1 and h=max(1,floor(εs/100)). For h consecutive histories the **same** collection of at least s/2 disjoint pools survives unchanged, with every member individually ambiguous. In at least s²/(4(s+4L)) of those pools we can designate two members each and independently swap which one is defective, keeping all other labels fixed, without changing any answer through the end of the interval.

For fixed ε these are linear lower bounds on the packing size, duration and number of independent choices. One huge pool or many pools sharing a common member cannot supply the required packing. This does not exclude linear savings in general, or even address savings of a single test.

## Checkpoints with no extra physical queries

The adversary privately fixes some labels so that every past negative consists of fixed goods and every past positive contains a fixed defective. All other labels are free except for the total. Initially nothing is fixed. Write l for the free population, k for its defective count, v=l−3k. Stop when either count is below B=22L.

Otherwise run an epoch of at most 2L actual queries. For analysis extend the tree to arbitrary assignments of the free bits, ending at original leaves or missing branches if necessary. At a prefix of this epoch let G count distinct newly negative labels, meaning free labels in negative queries. Ignore positives already hit by earlier fixed defectives. In the remaining positive pools remove earlier fixed goods and the G negatives. Take all resulting singleton labels F, write f=|F|, and omit all pools they hit. Write r for the minimum hitting number of what remains, with r=0 for an empty family. Only unrestricted consistent prefixes matter, so no residual pool is empty before singleton processing.

These remaining pools are live in the original history. Earlier fixed goods are precisely the earlier negatives. Any older positive reduced to a singleton still contains its earlier fixed defective, which cannot occur in a remaining pool. The same applies to new positives already covered by an earlier fixed defective. Thus no singleton was missed. We may ignore additional live pools already privately explained.

End the epoch at the first t≥L with r≤q, or at t=2L, whichever comes first. For any unrestricted transcript with G≤20L, fix those goods and the D=f+r defectives given by F and a minimum hitting set. Each singleton needs its own positive test, so D≤t. These private choices certify the transcript and leave m=D+G≤B newly fixed labels. Both initial counts were at least B, so every such transcript extends to the exact total. There remain at least 20L defectives and 2L goods free. Hence this transcript cannot reach a missing branch or a final identification leaf, even at an intermediate prefix. Along the selected path epochs therefore have length at least L. The free labels can include arbitrarily many previously tested items.

## A local inequality

For any 0≤u≤1 put a=1+2u, b=1−u. There is an epoch outcome with G≤20L and

    t ≥ aD+bG−3r−2 = m+uX−3r−2,      X=3D−m.                 (1)

For u≤.5 use the pending-pair policy of ADAPTIVE_BLOCKS §2. For .5<u≤.697 use its §3 middle policy. They operate on free bits without the total. Forced answers may consume actual queries without earning score. Both policies fix at most two goods per test and preserve consistency. The following detail allows an arbitrary stopping time instead of a reset.

Let A,C count actual private defective and good fixings of the policy, and P count pending pairs. For the first policy each pending creation books two tests against a≤2 and each singleton miss pays b≤1. For the middle policy drop the nonnegative active-clause and end charges from its invariant. In either case

    t+P ≥ a(A+P)+bC.

Indeed only P future credits remain unredeemed. Since a≥1 we can discard the pending term. Every negative label and every forced singleton must be fixed by the policy. Otherwise all ones on its unfixed labels, or changing just one of those ones to zero, would contradict an answer. Both assignments satisfy all residual clauses including pending pairs, which have size at least two. Thus C≥G and A≥f. Discard all auxiliary policy restrictions, keeping only the original answers, and use the checkpoint construction. This proves (1) since a≤3. It is essential that no private choice within this epoch was promised to a future epoch.

For .697≤u≤1 draw the free bits independently with defective probability p=2^(−a)/Z where Z=2^(−a)+2^(−b)≥1 by ADAPTIVE_BLOCKS §2. Then p≥1/9. A terminal transcript has probability at most

    p^f (1−p)^G ≤ 2^(−af−bG).

There are at most 2^(2L) transcripts. Those with G>20L together have mass at most [2(8/9)^10]^(2L)<1/2. Among the rest some transcript has mass at least 2^(−t−1), by the binary tree inequality Σ2^(−t)≤1. This gives t≥af+bG−1, sufficient for (1). This estimate never assumes the chosen hitting set was present in the random assignment.

## Following one path

Put H=2√(Bn). Let Φ(v) be zero for v≤0, v²/(2H) for 0≤v≤H and v−H/2 above H. Its derivative is 1/H-Lipschitz and lies in [0,1]. At v≥0 choose (1) with u=Φ′(v). At v<0 follow the all-defective assignment on the free labels and certify as above. In that case G=0 and t≥D=m, so (1) holds with u=0. The new v equals v+X. Since X²≤4Bm,

    t ≥ m + Φ(v+X)−Φ(v) − 2Bm/H − 3r − 2.

No distribution or independence across epochs is needed. Initially Φ=0. At the stop, l≤3B+Φ(v)+H/2 if k<B. If the good count falls below B, it did so from v≥0, hence v≥−B and l=(3(l−k)−v)/2≤2B. An immediate stop with too few goods also gives l<2B by 2d<n. The path must stop since each epoch consumes at least L tests and cannot terminate at a leaf. Complete it arbitrarily. Summing over epochs gives

    T ≥ n − 3B − 2√(Bn) − Σ(3r+2).                           (2)

Call an epoch expensive if its terminal r>q. It then lasted 2L tests and all its prefixes at times L+1 through 2L had r>q. If J counts these epochs, Σ(3r+2)≤(3q+2)n/L+6LJ. Now L≥32/ε and L≤(33/32)ε²n/1024. Thus B≤.023ε²n and

    3B+2√(Bn)+(3q+2)n/L ≤ (.069+.304+.125+.0625)εn < (2/3)εn.

Consequently J≥εn/(18L). This argument charges only the witnesses still needed at each checkpoint.

## Extracting disjoint pools

At a specified history there are at most 2L remaining pools and q≥1. Select each label independently with probability q/(4n). The expected number selected plus the number of pools larger than K missed is at most

    q/4 + 2L exp(−Kq/(4n)) ≤ q/2.

Adding one label per missed large pool therefore gives a cover of the large pools of size at most q/2 for some draw. The union of a maximal disjoint collection of small pools covers the small pools. Since r>q this union has size greater than q/2, proving the claim.

In fact every label in the remaining pools is individually ambiguous under the exact total at this history. It is free at epoch start and outside the current negatives and singletons. To make it good, pick one witness avoiding it in each uncovered positive, possible because each has at least two choices. To make it defective, add it to any witness selection. At most 2L+1 defectives and 20L+1 goods have been specified in the epoch, so both choices extend to the total. This proves individual ambiguity, without claiming that arbitrary simultaneous choices are possible.

## Persistence and independent choices

Mark an item when its status first becomes logically determined under the total. There are at most n marks along the path. Partition each L-history interval above into consecutive pieces of h histories, dropping a possible short tail. Here h≤L. There are at least εn/(36h) pieces. For h=1 take any piece. Otherwise some piece has fewer than s/2 marks strictly after its first history through its last. If all had at least that many, the total would be at least εns/(72h)>n.

Start with s disjoint pools at the first history of this piece. Discard any pool receiving a mark in the piece after that history. At least s/2 survive, since all members started ambiguous. None can shrink or acquire a singleton positive member, since either event determines an item. They are still among the remaining pools at the end, with the same epoch-start private fixings.

Choose two labels per survivor. Make a graph on the survivors. For each remaining pool at the last history consisting entirely of chosen labels and containing no complete chosen pair, join two distinct survivors it meets. This is possible since the pool has at least two members. There are at most 2L edges. With z≥s/2 vertices an independent set of size at least z²/(z+4L)≥s²/(4(s+4L)) exists. In a random ordering keep each vertex preceding all its neighbors and use Cauchy–Schwarz on the sum of reciprocal closed-neighborhood sizes.

Retain just the pairs of this independent set. Every remaining pool either contains a full retained pair or has a label outside all retained pairs. Otherwise its graph edge would have both endpoints retained. Fix one such outside label defective wherever needed, along with the singleton labels. Impose exactly one defective on each retained pair. The number of defectives required is at most 2L+s≤3L, the number of goods at most 20L+s≤21L. Neither exceeds the available count. Complete the other labels once to the exact total. Every choice of orientations gives the same history and therefore the same earlier histories. This is a restriction of the feasible family, not an assertion that these pairs were directly queried or that the other labels are unconstrained.

## Scope and tests

The packing statement concerns residual sets. Their original tests may have overlapped in deleted goods. It gives no uniform positive lower bound on ε. Run `python -B -m unittest test_adaptive_blocks test_witnesses` for finite checks. These are local checks and do not certify the general theorem.
