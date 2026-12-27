# Balancing singleton tests at shared positions

Local unreviewed extension of SELF_LINKS and ALL_LENGTHS. This is a necessary condition for a saving tree, conditional on the earlier lemmas. It uses a new policy. The counts on earlier transcripts are not asserted simultaneously.

## 1. Result

Use the setting of NO_OPENING. Write Δ=3d−n, a for the saving and S for the initial singleton misses. With the policy below,

    .260P₃ + .196K₃ᵖ + .434K₄ᵖ + .196E + .238L₂ⁱ
        ≥ a + (Δ+S)/2 − O(1).                                  (1)

Here Kᵖ counts only K hits with at least two queried items after deleting fixed goods. E counts one exceptional kind of singleton port test in §4. L₂ⁱ counts only the L moves exposing two ends on a **private** singleton. P₃ retains the meaning in FRESH_PAIRS after cancellations and shortenings. Thus no singleton test of a directly shared label appears, even if it could expose four endpoints. Nor is a singleton test of an outside endpoint counted.

The earlier coefficient of a four-end hit was .434. Merely looking at the hit misses the opportunity to shorten both triples on the opposite answer. A sequence of misses alone can also break the range check. The proof controls both quantities together.

## 2. Three bounded counters

Keep the previous policies except as stated below. Use this rule before the older shared singleton shortening or hit. Suppose the query consists of the common position of two triples and at least three of their four other positions are ports. Paths include self-links. Use the following table, with one independent counter for each row, initially zero. Distinction refers to the F₊ flag of FRESH_PAIRS, not merely a fresh origin.

| Row | Other positions | Price α |
|---|---|---:|
| A | Four ports, no distinguished arms | 1.10 |
| B | Four ports, at least one distinguished arm | .95 |
| C | Three ports, last position private or a direct overlap | .52 |

Write b=2/3−δ and g=1/3+δ. If the row counter is nonnegative, hit the common label and fix it defective. Subtract b from the counter. If negative, miss the common label and replace both shortened triples with their two positive edges. Add g−δj to the counter, where j counts newly formed separate cycles of length at least four. These rules apply irrespective of D′. The number j is at most two, and g−2δ>0. Thus each counter stays in [−b,g], an interval of length one.

The hit changes D′ by at most −b. Deleting two adjacent vertices decreases the direct forest component count by at most one. The miss changes D′ by at most g−δj before any extra triangle contraction or cleanup. Additional contractions decrease D′. In particular there is no assumption that a preceding path was short or that it led outside.

After the crossing the three new counters can add at most three over **any** interval. From the crossing itself the old three free counters contribute at most three and the F counter less than 2/3. Crossing overshoot is at most one. From the most recent guarded miss leaving D′ negative, or cancellation leaving D′≤δ, the old free counters contribute at most four and the F counter less than 2/3. Thus D′≤9 throughout. This replaces five by nine in the goods bound and changes no limiting constants.

## 3. Wiring a miss and paying for both answers

Delete the common label as good. Insert the two new pair edges on the four remaining positions. Each port continues its old path, a private position becomes an outside end and a direct overlap becomes a port on the surviving triple. There is at most one such private or direct position. The new graph has maximum pair degree two.

A closed pair component uses at least one new edge. With one new edge its other portion was a self-link of length at least three. With two new edges it uses at least two old edges. Thus every new separate cycle has length at least four. A path returning to a surviving triple is kept if its length is at least three. A return of length two needs the unique direct position and one old one-edge link leading to that same surviving triple. In this case strengthen the surviving triple to the edge between its two return positions and use the deferred triangle of RETURN_CYCLES. This can happen only in C, at most once. Its unused third position can expose one more end. Since this case uses a direct position it has no new private end. The strengthening is a restriction even if that third position was attached to a path just formed. Process its detachment before short free-path cleanup. Short free paths use the ordinary cleanup. All fresh-origin flags on concatenated arms are removed.

For explicit accounting use the signed expression in ALL_LENGTHS (1), with the changes of SELF_LINKS. A positive contribution there is a loss. Treat a new miss as a singleton shortening but give it coefficient −.693 instead of −.650. Indeed ΔW=2/3 and Δ(k−l/3)=1/3, and h′ does not increase before triangle or cleanup. Each surviving incident connection remains nonignored. Thus the gain before these operations is at least 2/3+.082/3=.694. Debit .161 for each new retained cycle, even if later cut. A triangle strengthening here has the same score increments as a triangle return. The query credit and tested new edge in the usual triangle calculation cancel one another, leaving two deferred credits and three removed clauses. Count its −.160 term and any exposure, without charging another z. The number of new exposures before cleanup is at most one in C and zero in A and B. Lost distinctions cost at most .034 each, at most two total. If a cleanup removes two previously distinguished arms, remove the flags **before** cleanup and charge those losses to w. In general count a lost flag only once.

Let L be the signed contribution of the whole move, including immediate cleanup. Let e denote the change of the corresponding row counter. The following bounds give L+αe≤0 for each possible answer.

| Row | Hit upper bound on L | Miss upper bound on L |
|---|---:|---:|
| A | .434 | −.693+.161j |
| B | .434−.096 | −.693+.068+.161j |
| C | .196 | −.693+.238+.068+.161j |

On a B hit each distinguished path has length one or two and loses its only attachment. Its own cleanup earns .096. No w is charged for this ordinary cleanup. On a C miss the optional triangle's negative term may be discarded. The hit inequalities use e=−b and the miss inequalities use e=g−δj. For instance .434−1.10b<−.0015. Summing telescopes to a bounded upper loss over the entire prefix, even for adaptive interleavings.

## 4. Singleton port cuts

Only a triple with three ports, with the queried port on a path of length at least two, could give K₃ on a singleton port hit. For such a query at x choose a miss, fixing its immediate neighbor defective. Delete the first two edges and replace the triple by the pair of its other positions. There is one exception. If the other two positions form a self-link of even length at least four and the queried path has length at least three, retain the old K hit and count E.

For an external queried path of length two the far end loses its incidence, contributing at most one isolation and no exposure. A longer queried path leaves one exposed end. If x itself lies on a self-link, its length is at least three. The surviving segment concatenates with the third arm and has one new outside end. The other two arms, when distinct from the queried path, either concatenate, form a self-link of length at least three at another triple, or close an old self-link into a separate cycle. No resulting self-link can have length two since both arms had at least one edge. A retained cycle costs at most .137 for odd length, and for even length its terminal log score is nonnegative.

Here ΔW=1/3, Δ(k−l/3)=−1/3 and ΔD′≤−1/3+δ<0. Count the move separately, with a gain of .304 before isolation effects, since (1−.083)/3>.305. Allow .023 for a possible new isolation **or** .260 for one exposed end. Allow at most .034 for a lost distinction, plus .138 for a newly closed odd cycle or .001 for an even one. Do not also debit .161 for these cycles. An odd cycle with an exposure is precisely the exception excluded above. The worst net loss in the remaining cases is at most −.304+.260+.034+.001<0. If the far outside end disappeared on a length-two cut it is counted in z. The unused z discount and any cleanup credit can be dropped. These cuts are not L moves.

## 5. Outside singletons and the uniform error

A singleton outside hit is never needed. An L₂ on an outside singleton requires a one-edge path, its attached triple and two additional ports. The miss fixes the port defective, and the other two incidences expose ends without isolating another triple. Its score gain is at least (1−.083)/3>.305. Two ends cost .520 and the consumed outside end supplies at least .226 through z. The net loss is at most .520−.305−.226<0. Here use these direct rates in place of the rounded L and exposure rates in ALL_LENGTHS. No U or join event uses this z.

For clarity, the error absorption in ALL_LENGTHS survives the rule changes. Include the balanced moves, new port cuts and new cycle births in the auxiliary count Z. A balanced miss retains at least .001 before the counter calculation. Its .161 cycle charge pays the terminal loss with slack. The port calculation has at least .001 slack on its base gain and charges at least .001 above each cycle loss. The new moves change only boundedly many clauses. A shared miss removes two triples and adds two edges, with at most one triangle contraction and at most two short cleanups. The real graph has degree at most two. The same stop tolerance of 50 suffices by the addition/deletion coupling and the bounded number of removed labels. Deferred triangle feasibility uses the same spare convention.

More explicitly, the number of new free paths per added operation is bounded by six and its increase in the sum of excess path lengths plus cycle lengths is bounded by twenty. Merging two old segments with one new edge adds at most five to this sum, and closing a cycle adds at most six. A short triangle removes rather than extends its own two-edge path. Thus the original l=O(1+Z) estimate holds with larger absolute constants. The terminal o(l) loss is absorbed as before. Summing the signed contributions leaves just (1). The modified policy does not control multi-item hits at shared labels, nor does it exclude a long sequence of mixed creations P₃.
