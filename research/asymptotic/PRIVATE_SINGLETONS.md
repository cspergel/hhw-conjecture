# Removing the private singleton term

Local unreviewed extension of FREE_PATHS. The result is conditional on the earlier estimates in the accompanying notes. It concerns a new policy, not a joint assertion about different adversary transcripts.

## 1. Claim

In the setting of NO_OPENING let a be the saving over n−1, Δ=3d−n and S the initial singleton misses. There is a prefix with

    .260P₃ + .196K₃ᵖ + .434K₄ᵖ ≥ a + (Δ+S)/2 − O(1).            (1)

The counters retain their meaning in FREE_PATHS. The positive terms all come from tests with at least two live items after deletion of known goods. In particular a singleton in a private position can no longer contribute positively to the final list. This does not exclude singletons in a saving strategy.

## 2. Where the intervention is needed

Keep the prior guarded shortenings and cancellations when they apply. Just before the old L rule on a singleton private member x of a triple A, choose a port if possible and prefer a one-edge port. If there is no port, choose an available direct overlap, preferring a neighbor with fewer ports. These choices only select which defective to fix after the miss.

A loss in the old list requires two new ends. With one port there can be at most one, since the other remaining position is not a port. With two ports and a one-edge choice there is at most one because that edge leaves no segment. With no ports, the two new ends must both come from the neighboring triple removed by the forced shared member. Thus the only cases needing a new rule are

* two ports on different paths, both of length at least two,
* two ports of the same self-link,
* no port, at least one direct neighbor, and every direct neighbor has two ports.

A four-set shortened solely for a private singleton has no incidence and poses no issue. Retain ordinary L elsewhere.

## 3. Two different paths

Miss x. Replace A by the pair of its remaining positions. This concatenates two paths of lengths i,j≥2 into a chain of length m=i+j+1≥5. Both far endpoints are outside or attached elsewhere. If one arm is distinguished, start at its outside endpoint. Otherwise use either end. Label the chain 0 through m from there.

Voluntarily fix label 1 defective. This implies the two edges at that label. Drop those edges, leaving position 0 free of its old path and the segment 2 through m. Thus there is exactly one newly exposed end, at position 2. Position 0 either loses an attached incidence or consumes an outside end in z. The far endpoint m can be attached to the very same surviving triple as 0. This does not make a self-link, since position 2 is outside.

No distinction is lost without z. There was at most one distinguished arm on A. The exposed end and any surviving outside end lose their origin flags. If both ends of the segment are outside it is an ordinary free path of length at least three. No previously marked free path can have been an arm of A.

The net changes are ΔT=1, Δk=−1, Δl=−2 and two fewer clauses. Thus ΔW=1/3 and Δ(k−l/3)=−1/3. The removal of A lowers the direct component count by one, so ΔD′=−1/3+δ<0. At most the former attachment at position 0 can increase h′. The score gain exceeds

    (1−.083)/3 − .0225 > .282.

This pays the full .260 for the exposed end even without the z discount. No s or L term is charged again. The move is a restriction after a real miss, not a claim that the test determines label 1.

## 4. Two ports of the same self-link

Let its length be m≥3. Miss x and replace A by the pair of its two other members, closing a cycle of length m+1. There are two options.

* Keep the separate cycle. The change in D′ is 1/3 since one direct component has been exchanged for one cycle. The score gain is at least 2/3+.082/3=.694, before paying .137 for the cycle.
* Immediately fix a cycle vertex defective, remove its two incident edges and keep the free path of length m−1 with the parity reserve of FREE_PATHS. This includes the marked length-two case. The change in D′ is −1/3+δ and the score gain exceeds .305 before paying at most .390 for the path.

Neither option exposes a chargeable ordinary end or changes h′. Do not book the generic retained cycle or cleanup debits on top of these payments. For the first option the eventual cut, if any, is handled by the old cycle rule. For the second use the marked path rules even when the reserve is for an odd path.

Use an independent counter initially zero. When it is negative keep the cycle, otherwise fix a vertex. Add the actual change of D′ to the counter. The counter stays between −(1/3−δ) and 1/3. With e its increment, the upper loss plus 1.45e is bounded above respectively by

    −.694+.137+1.45/3 < −.073,
     .390−.305−1.45(1/3−δ) < −.005.

The sum is bounded above by a constant. This counter adds less than one on any interval, so the previous D′≤9 range proof gives D′≤10. The value of σ used in D′ includes exactly the retained cycles.

## 5. No port and one or two direct neighbors

After missing x, the remaining pair of A meets either one or two direct neighbors. Each neighbor has two ports besides the shared position. Strengthen each such neighbor to the positive pair of its two ports, releasing the shared position. This implies its old positive triple. The remaining pair of A is now genuinely isolated, so book it as a pending pair. In particular it is unnecessary to force either shared member to be defective.

The direct component removed is a single edge or a three-vertex star. The new port edges simply splice the old paths. Every separate cycle formed has length at least four. A cycle using one new edge closes an old self-link of length at least three, and a cycle using both needs two old edges. A return path at a surviving triple uses two old arms of length at least one and a new edge, so it is an allowed self-link. Paths with both ends outside have length at least three. No new outside end is created. The old outside ends persist, losing their origin flags. Connections to surviving triples remain nonignored.

Here ΔT=2, Δk=−1, Δl=−2 and one clause disappears after the pending contraction. Hence ΔW=1/3, Δ(k−l/3)=−1/3 and ΔD′≤−1/3+δ. There is no increase of h′. Write j for new separate cycles and w for lost distinctions. There are at most two new edges, so j≤2. Each cycle consumes at least one of the new edges whose neighbor had no distinguished arm, since such an arm leads outside. Thus j+w≤2. The total terminal cycle and distinction debit is at most

    .137j+.034w ≤ .274 < .305.

This pays for every new cycle and flag loss. Count no further cycle creation debit for them, and use the old hit rule if a retained cycle is later touched.

## 6. Integrating the rules

Each new rule uses just one real test. Apply the bounded-range and stop arguments to the actual graph. In §3 the new pair need not be inserted formally before the restriction, but the intermediate graph has degree at most two. In §5 one can first replace the old three triples by three pairs and then contract the isolated pair. At most three old clauses and three new clauses, plus the bounded fixed or reserved labels, are involved. The minimum hitting-set slack covers the restrictions. The change of the stopping gap remains less than 50. The larger constant ten in the upper bound on D′ still gives ample goods at large population.

For the terminal error include each intervention in the count Z used by ALL_LENGTHS. Each operation increases the path excess sum by at most twenty and creates at most two free paths. The preceding estimates retain more than .001 per operation after the bounded counter telescoping. This suffices for the same uniform error absorption. Ordinary exposures paid in §3 are accounted for as a separately funded outside birth, using the convention in FREE_PATHS for demotion. Their later removal, consumption or cleanup follows the ordinary rules. These observations remove the last L₂ⁱ term and prove (1) subject to the earlier lemmas.
