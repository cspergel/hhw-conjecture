# A linear saving requires more than disjoint positive pairs

Local unreviewed research draft. Uses the partial-tree weighted inequality and potential calculation of WITNESSES.md with the policies of ADAPTIVE_BLOCKS.md. The delayed redemption construction follows the idea of DEFERRED.md §1. No isolated-pair theorem about optimal trees is needed here.

## Statement

Take a deterministic noiseless OR tree with exactly d defectives among n, 2d<n≤3d, height T≤(1−ε)n, 0<ε≤1 and ε³n≥32768. At any actual history remove every item in a negative test from all earlier positive tests. Keep only distinct inclusion-minimal residual positive sets. Call an obstruction either

* a minimal set of size at least three, or
* two distinct minimal pairs sharing a label, counted together on their three labels.

Thus many independent positive pairs, even with arbitrary redundant larger positives, supply no obstructions. Write

    L=ceil(ε²n/1024),   q=floor(εL/24),   K=ceil((4n/q) ln(8L/q)).

On a single feasible path at least εn/18 distinct post-test histories each have **more than q/(2K) disjoint obstructions** on at most K labels apiece. Every label in them is individually ambiguous given the full history and total. For fixed ε both counts grow at least linearly with n. This does not rule out such structures or settle strict HHW.

## What to retain at a checkpoint

Privately maintain fixed goods (exactly the negative labels), fixed defectives, disjoint pending positive pairs, and otherwise free labels. Every past positive is certified by a fixed defective or contains a pending pair. Count each pending pair as one reserved defective and one virtual free slot. Let l count free slots including virtual ones, k be the remaining defective count after fixed and reserved defectives. An assignment to the slots extends by inserting one defective per pair and assigning the slot's bit to the other member. Either orientation works. Each pair has one outstanding test credit.

During an epoch spend actual queries as follows, in priority order.

1. Skip any test containing a fixed defective or both members of a pending pair, answering positive. Remove fixed goods.
2. On a test touching any pending pair, choose just one touched pair deterministically. Fix the queried member defective and release its partner as the free label for its slot. Answer positive, redeeming exactly one credit. Other touched pairs have no new restrictions. Neither l nor k changes.
3. All other queries are ordinary, including forced ones if desired. They act on currently accessible free slots. Only these count toward the epoch length t.

Fixed labels here are those from earlier checkpoints and redemptions. Within an epoch, ordinary answers are retained as a transcript until the checkpoint. A hidden slot is inaccessible until released, so its physical name can be assigned at release without changing any earlier ordinary query. Skips and redemptions are deterministic given the ordinary answers. Thus the tree projected onto ordinary queries is a binary tree on the initial l slots, with no probabilistic assumption on their eventual physical orientation.

Use v=l−3k, B=22L. Begin an epoch only with both k and l−k at least B. As in WITNESSES, let G count distinct newly negative slots, F be the set of singletons after removing those negatives from ordinary positives, f=|F|. Remove pools hit by F, supersets and duplicates. Write H for the remaining family. Define r as the minimum number of labels meeting every obstruction in H, where meeting the union of two intersecting pairs suffices. After fixing a minimum such set R defective, every surviving member of H is a pair and these pairs are disjoint. Denote their number by P.

End at the first ordinary time t≥L with r≤q, or at 2L. Fix the G goods and F and R defectives and make the P pairs pending. No previous hidden slot occurs in these fixings unless already released. Write D=f+r+P, m=D+G, X=3D−m. Then D≤t. Indeed each singleton and surviving pair has its own test, and each member of R uniquely hits some removed member of H relative to R. For the latter fact take a private obstruction of that member and one constituent pool containing it. These pools are distinct. Old nonminimal positives are covered by a minimal subset. The new counts are l−m,k−D, with one new virtual slot per new pair.

Any unrestricted consistent prefix with G≤20L therefore extends to the exact total and leaves at least 20L defectives and 2L goods in the slots. It cannot be a missing branch or identification leaf. This also applies between ordinary tests since redemption preserves the slot counts. For analysis stop on missing branches or leaves even if short, exactly as in WITNESSES. Only transcripts with G≤20L will be selected.

## Local estimate with the pair credits

For 0≤u≤1 put a=1+2u and b=1−u. Some ordinary transcript has G≤20L and

    t+P ≥ af + aP + bG − 1 ≥ m+uX−3r−1.                    (1)

For u≤.697 follow the corresponding unrestricted policy of ADAPTIVE_BLOCKS §§2–3 on ordinary slots. It fixes at most two goods per ordinary query. At the checkpoint, in this auxiliary calculation only, append one singleton query on one member of each of the P surviving pairs. Continue the policy, counting even forced answers. Either answer forces a defective in that pair, since the ordinary answers already imply its positivity. The pairs are disjoint and avoid F. Thus the policy now fixes at least f+P defectives and at least G goods. As in WITNESSES, an unfixed bit can take either value under the auxiliary clauses. The partial score inequality with auxiliary pending count J gives

    t+P+J ≥ a(f+P+J)+bG.

Drop J since a≥1. Discard all auxiliary choices including the appended answers. Only the original transcript and its checkpoint restrictions are passed forward. The P artificial queries are paid by the P new credits, never counted again as ordinary tests.

For u≥.697 use the independent product distribution on initial slots from WITNESSES, with p=2^(−a)/Z, Z=2^(−a)+2^(−b)≥1. A transcript requires the singletons, negatives and disjoint positive pairs on disjoint labels, so its probability is at most

    p^f (1−p)^G (2p−p²)^P ≤ 2^(−af−bG−(a−1)P).

As before p≥1/9, and at most 2^(2L) terminal transcripts give total mass below 1/2 for G>20L. Kraft's inequality gives a remaining transcript of mass at least 2^(−t−1), proving (1). The product measure concerns ordinary answers only.

## Summation on the actual path

For v≥0 use (1) with u=Φ′(v) from WITNESSES. For v<0 take all ordinary slots defective, giving G=0 and t≥D, so (1) holds at u=0. Stop when either count drops below B. The same potential calculation, with H₀=2√(Bn) and Φ quadratic up to H₀ then linear, gives

    Σ(t+P) ≥ n−l_stop + Φ(v_stop) − √(Bn) − Σ(3r+1).

The initial potential vanishes. The Taylor loss is at most 2Bn/H₀=√(Bn). The terminal bound when k<B uses l_stop≤3B+Φ(v_stop)+H₀/2, so the two square-root losses together are 2√(Bn).

Let U be outstanding pairs at the stop. The actual prefix cost is at least Σ(t+P)−U by redemption. If k<B, assign as many of the U virtual slots good as possible, filling other slots to the total. At least U−k pairs have a good partner. Their orientations are independently distinguishable, requiring at least U−k more tests on some continuation. If the good count is below B, l_stop≤2B as in WITNESSES, and U≤l_stop. Thus in the first case the terminal cost loss including the remaining population is bounded by 4B+Φ(v_stop)+H₀/2, and in the second by 4B. Consequently

    T ≥ n − 4B − 2√(Bn) − Σ(3r+1).                            (2)

There are at most n/L epochs. Since r≤2L, if J₀ epochs ended with r>q, the sum is at most (3q+1)n/L+6LJ₀. From L≥32/ε and B≤.023ε²n the losses other than 6LJ₀ are at most (.092+.304+.125+.03125)εn < (2/3)εn. Hence J₀≥εn/(18L). Each such epoch has r>q at all ordinary times L+1 through 2L.

## Returning to literal pools

At these times the minimal sets in H are actual minimal residual positives. Earlier or skipped positives contain a fixed defective or an entire still hidden pair, or a member fixed defective at redemption. None can be contained in a pool on the current accessible slots. Ordinary positives are reduced by exactly the actual negatives. Every member of H is individually ambiguous by the one-label completion argument of WITNESSES, using one witness per ordinary positive and arbitrary orientations on outstanding pairs.

There are at most 2L large minimal pools. Independent sampling with probability q/(4n) per item plus one label per missed pool larger than K covers all such pools for cost at most q/2 in expectation, as in WITNESSES. No intersecting pair union is larger than K≥3. Take a maximal disjoint collection of obstructions of size at most K. Its union hits all small obstructions, even if there are quadratically many intersecting pair unions. Since r>q, that union has more than q/2 items. This proves the stated packing.

## Limits

This is a structural restriction on linear savings. It does not assert that the same obstruction remains minimal after further queries. The proof needs no independence among the actual input bits. The artificial product distribution and auxiliary singleton answers are used only to select an ordinary transcript. See test_beyond_pairs.py for finite checks.
