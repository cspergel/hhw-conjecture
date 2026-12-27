# A global cost bound for mixed tests

Local unreviewed research draft. Conditional on the isolated-pair lemma (DRAFT §1), the exact-count packet estimate (PACKETS §§1–5) and the threshold law in the [project paper](https://doi.org/10.5281/zenodo.25612611). This adapts the literal pending pairs of DEFERRED §1, the degree-two coupling of CHAINS §3 and the insertion method of NETWORKS. No priority claim.

## 1. Result

Write m=N(d) for the last population at which individual testing is optimal. Suppose N(d+1)=m+2, n=m+2≥2.999d, and H=floor(d/1000). For all sufficiently large d, in every tree at (d+1,n+1) of depth at most n−1, or at (d,n) of depth at most n−3, the following policy produces a literal prefix on which

    B = .047u₁ + .183u₂ + .25u₃ + .412R + .39c − .51K − .230L − .022s ≥ .0001H.      (1)

The counters are defined below. In particular there is no cost in (1) for simply connecting two marked groups, no matter how often this happens. The charge depends on what happens to the endpoints over the entire prefix. This is a different policy from OVERLAP or SHORT_PATHS. The paths they guarantee need not coincide.

The bound is a necessary condition. It does not show that B must be small. At a sufficiently large first strict failure beyond the established boundary failures, n=3d+1, so the statement would apply. There is no effective bound here at d=13.

## 2. State and policy

Use the exact pending-pair implementation of DEFERRED §1. In the original tree require a pair positive inside the first nonforced query, since a singleton miss would cost at least 1+M(d+1,n)=n. Reserve its defective and deduct two from the initial credit. In both versions the virtual population l, virtual defective count k and depth credit T start at n,d,0. The supplied tree follows real answers. Every outstanding pending pair reserves a defective and contributes one virtual free spare and one unit of credit. On first nonforced touch choose the queried member defective, release its partner and redeem the credit with the actual query. At a depth comparison contract all outstanding pending pairs by the lemma. Thus T plus the contracted residual cost is at most n−3. Pending pairs are disjoint from everything else.

Active constraints are positive triples, isolated positive four-sets and positive pairs called links. Links form a matching on labels. Each link joins private positions of two different triples, or a triple position and an outside label. The latter label is called a dangling endpoint. A triple position in a link is a port. Two triples may also overlap directly in one position. Direct overlaps form a forest, with no label in three constraints. Private positions are in only one constraint, a triple or four-set. Free labels are unconstrained, and virtual spares cannot be queried as free labels.

Write t,b,lₚ,e for counts of triples, four-sets, links and direct overlaps. Let h count isolated triples, v=t−h and u the current number of dangling endpoints. Let F count all free labels including virtual spares. Put

    μ=1.270715, δ=μ−1, D=k−l/3−δ(t−e),
    W=T+2k+l/3−t−b−lₚ−n.

Here t−e counts direct forest components, including vertices connected by links only. Initially D₀=d−n/3≥−2/3 and W=2D₀.

Skip tests containing fixed defectives or an entire required positive group, and those empty after deleting fixed goods. Handle pending pairs before the rules below. In correction, if there are two free queried labels, require a fresh pending pair positive. In the final phase, if four free labels are queried, require a new positive four-set on them. These two priorities apply with any padding. Otherwise use the first applicable rule.

1. On a queried port or direct shared label fix it defective and remove its two constraints. On two private positions in the same group require their positive pair, book a pending pair and remove the group. Count either by K.
2. On a singleton dangling endpoint take a miss and fix the opposite port defective, deleting link and triple. Count L. On any other test containing a dangling endpoint fix one such endpoint defective, deleting just its link. Count R.
3. On private positions in two distinct groups require a positive link between them, ignoring any other queried labels. On one private position and one free label only, require a positive link with that free label as its dangling endpoint. Count the latter creations by P.
4. On one private position and at least two free positions require a triple on that private position and two free ones. This creates exactly one direct edge. On a singleton private position take a miss. If its triple has a port, fix a port defective and delete that link and triple. Otherwise if it has a direct overlap, fix a shared member defective and delete both triples. Otherwise the remaining pair becomes pending. Count each singleton move by L.
5. On free-only tests follow §3.

When a four-set is selected in rules 3 or 4 first restrict it to a positive triple retaining the selected position, releasing the omitted member. This conversion changes W by zero and decreases D by δ. It occurs only on groups actually used. In rule 1 on a four-set the pair directly replaces the whole group. A mixed addition attaches one new leaf of the direct forest. All other direct graph changes delete vertices. No later moves add an edge between two existing vertices.

After a deletion, any link with no surviving attached vertex becomes a pending pair. Count each such cleanup by c. It adds one credit without another creation test, since the link was already positive. Count by s every endpoint newly detached from a removed triple on a link not itself hit or forced by the main move. Count both if both ends are detached at once, even on immediate cleanup. Consequently

    u + R + 2c + z = P + s,                                  (2)

where z counts deletions of a dangling link via its port or a forcing move of L, consuming its outside endpoint. Only these events remove outside endpoints. In (2) R counts only rule 2 on nonsingletons. Thus (1) distinguishes links that remain useful from links later dissolved.

## 3. Opening and switching

Require positive triples on free-only tests of width at least three, missing smaller free tests until the number J of triple creations (including mixed additions) plus the opening count R₀ of R moves reaches H. If D>0 enter correction, requiring a pending pair whenever possible as above, otherwise missing free singletons and applying the occupied rules. End correction at D≤0. No triples are added in correction.

For a range and budget check form the incidence graph on all triples and links, with an edge for each shared label, including ports. Let ν be its maximum matching size, w=t+lₚ. Fix the matched labels defective and restrict each unmatched constraint to a positive pair, then contract. Unmatched constraints are disjoint and avoid every matched label. This removes r=d−k+w−ν defectives overall with j=w−2ν further charges. During these phases

    T+j−2r = a+S+K+L,

where a counts small free misses in opening, S free singleton misses in correction. This follows by substituting T−2(d−k)−w. In particular R and cleanup add nothing. The quantity r never decreases. Adding a vertex increases ν by at most one. Deleting two adjacent vertices loses at least one matching edge from a maximum matching. Each deletion removes one virtual defective.

After the first creation a+S+K+L<r. Otherwise at first equality there are 3r charges, with at most 2r goods removed. For r<d, the upper step of three gives N(d−r+1)≥n−3r+1. The step criterion then gives M(d−r,n−3r)≥n−3r−2, contradicting budget n−3. At r=0 a first free miss on at most two labels fails by M(d,m)=m−1. Before equality or at a proposed equality there are multiple feasible lifts from n−3r or more labels with d−r defectives, since n>2d+r in the range used here. This verifies feasibility as well as the comparisons.

Let X count correction R moves and Y fresh correction pair hits. At most 3J+R₀+X links have been created. Charge surviving links to occupied slots, and removed links to slots lost on a deletion of an incident triple, including earlier detachments. The exception is an R removal, which can release a slot for reuse and is counted separately. Each deletion or cleanup consumes at least one constraint, so r≤d−k+w≤4J+R₀+X+Y≤4H+X+Y. All occupied moves have nonpositive ΔD. For deletions this follows since deleting one vertex or two adjacent vertices lowers the forest component count by at most one. Fixing one defective reduces k−l/3 by 2/3, or by 1/3 on a singleton miss with an additional good removed. An R move decreases D by exactly 2/3. Thus before each correction move

    0 < 3D ≤ 3D₀+2a+S−2Y−2X ≤ 3D₀+8H−Y−X.

Use a≤4H and a+S≤4H+X+Y. Since 3D₀≤H+1, this inductively gives X+Y≤10H and r≤14H including a proposed move for large H. This closes the range check. The phases finish by finiteness. Correction overshoot is bounded by a constant since at most two triples and four incident links are affected. At final entry k≥d−14H.

In the final phase take all free-only misses of size at most three until D reaches zero or above, including entry. After crossing use independent free counters. Singletons repeat miss, miss, hit. Pairs alternate miss and pending hit. Free triples hit when their own cumulative D change is nonnegative and miss otherwise. Their D changes are −δ on a hit and 1 on a miss. The three counters have combined cumulative ΔD in [−1,3] and cumulative ΔW≥0. All other moves have nonpositive ΔD, so D≤4.

## 4. A different reference probability

Use p=(3−√5)/4, q=1−p, λ=log₂(q/(4p)). Then .082<λ<.083 and pq²=1/8. The exact identity

    −log₂(p^i q^(a−i)) = (2+λ)i+(1−λ)a/3

will remove the loss proportional to the free population.

On all labels except the h isolated triples take independent Bernoulli(p) bits conditioned on all their positive constraints. Write m* for their expected total. Stop at the first final-phase state with

    A=k−μh−m* ≤ 100.

At entry A is large since the number of constrained labels is at most 6H and k≥d−14H. A single move changes A by less than 50. Indeed the degree-two coupling of CHAINS §3 bounds the mean change on addition or deletion of a clause by one. Include isolated triples temporarily in the conditional law, delete old clauses, remove unused fixed labels, then insert new clauses. At most two principal constraints and four links are removed, at most two four-sets shortened, and at most one new constraint added. The isolated-triple correction per triple is less than .06 in absolute value. Only the altered constraints and their immediate neighbors can change isolation. The bound 50 allows for all such changes and the virtual deletions.

For feasibility one must compare with the **minimum** weight, not just the full Gibbs mean. Each isolated triple needs just one defective, below μ. The outside minimum is at most m*. While A>100 there is therefore a hitting set with more than 100 units of slack. Discard removed labels and satisfy newly inserted constraints by adding one member each. This takes fewer than ten units, including the drop in k. Also k≤l/3+δt+4≤(1+2δ)l/3+4, so there are ample goods. Padding to the required total gives multiple possible inputs. These lift through the pending pairs. A finite tree must reach the stop, with 50≤A≤100.

## 5. Global network estimate

Let E* denote the exterior hit event before conditioning. We claim

    v+b+lₚ+log₂ Pr(E*) + U ≥ .014v+.193b,                 (3)

where uᵢ counts dangling endpoints whose triple has i ports, and U=.047u₁+.183u₂+.25u₃. Thus u=u₁+u₂+u₃. A port is counted whether its link is dangling or genuine.

An isolated four-set contributes 1+log₂(1−q⁴)>.193. Split direct overlaps as in NETWORKS §1. Conditional on other labels, replacing a shared bit with independent copies can only decrease the hit probability. Among unlinked triples with an unlinked neighbor retain a minimal edge cover of that induced graph, hence disjoint stars. Attach every other unlinked nonisolated triple by one direct overlap to a linked vertex. Split all other direct overlaps. The links are preserved. Put f=1−q², g=1−q³. A pure star with j=1,2,3 leaves has probability g^j−q³ f^j and earns more than .099 per vertex including the unit test credits.

Condition on successes of all links and attached leaves. These events use disjoint labels. For a linked vertex with i ports, a dangling links and j attached leaves, its probability of failure now is

    y(i,j)=(q/(1+q))^i q^(3−i) (f/g)^j.

The score before its own hit is 1+(i+a)log₂(2f)/2 + j log₂(2g)+a/4. Each genuine link is shared equally between its endpoints. Insert the linked vertices' hit requirements in decreasing i, with a uniform order among ties. If r distinct neighbors precede the vertex and all preceding degrees are at least m, its conditional failure probability is at most y(i,j)/c_m^r with c₁=.707, c₂=.79, c₃=.88. Remove those neighbors first. Nonneighbors do not affect the vertex, and reinserting neighbors costs at most the stated denominator. Induct on the number of conditioned vertices: a reinserted degree-k neighbor sees at most k−1 neighbors since the new vertex is absent, and 1−y(k,0)/c_m^(k−1)>c_m for k≥m. For a degree-one vertex with a higher-degree neighbor the denominator can be improved to .77 by the same estimate at k≥2,m=1.

Add the following lower bounds for log success, writing G(c,r)=log₂(1−y(i,j)/c^r).

* Degree one with a dangling link uses G(1,0). Otherwise take the lesser of G(.77,1) and the average of G(1,0),G(.707,1).
* Degree two uses G(.79,2−a).
* Degree three averages G(.88,r) over integers 0≤r≤3−a. The vertex has uniform rank among itself and its distinct neighbors, all of degree at most three. Lower-degree neighbors appear later and parallel links only reduce the number of preceding neighbors.

The sum of log successes is independent of insertion order. With the provisional a/4 allowance, all sixteen local cases give more than .014 per vertex including the attached leaves. The smallest is about .014988 at i=a=3. Now deduct .203a if i=1 and .067a if i=2, before dividing by 1+j. Each case still exceeds .014. test_network.py verifies both sets of inequalities with rational enclosures. Thus (3) applies to arbitrary sizes and cycles.

## 6. Terminal cost and history

Take an exterior layer at ceiling(m*), increasing by a bounded amount as available to meet k. The log of its size is at least the expression in §4 for its weight and length, plus log₂ Pr(E*)−o(n). This follows from the concentration and padding argument of NETWORKS §3, which uses only degree two and fixed odds. In detail, at least 1/(l+1) of conditional mass lies at or below ceiling(m*), while a deviation below the mean by l^(2/3) has exponentially small probability by the bounded increments of CHAINS §3. Pick a layer of inverse-polynomial probability in this window and add ones, losing at most O(l^(2/3)log(l+2)) in log multiplicity. If the exterior has bounded size its whole error can be absorbed.

Start the isolated triples at floor(μh), adjusting this total upward by any remaining bounded discrepancy. There is enough total room since k≤l. Use PACKETS §§1–5 with this independent uniform exterior. Changing the packet total by O(1) changes only boundedly many rounded counts and costs o(n) in that proof. Bounded h is absorbed in the error. The subtotals are only for the distribution. The decision problem has one global total. The resulting excess over n in charged plus remaining height is at least

    W + λ(k−l/3−δh) + .00039h + .014v + .193b − U − o(n).    (4)

In particular there is no remaining loss proportional to F. The link reserve in (3) is a debit in (4).

To track (4), count s per move as in §2. A K move exposes at most four link endpoints. Newly isolated triples number at most 4−s for that move, since two directly adjacent triples have at most four other incidences in total. A port hit deleting its link may additionally isolate the opposite vertex, but there are at most two other incidences on the deleted triple. A same-group subpair frees at most one other incidence. L exposes at most three endpoints and isolates at most 3−s triples, since one removed vertex has a private queried slot. In the dangling singleton case only two other incidences are available. R can isolate at most one triple. Cleanup cannot isolate another triple. A mixed addition or link creation never increases h, even when first shortening a four-set.

For K the W gain is 2/3, and for L it is 1/3. The changes in k−l/3 are −2/3 and −1/3 respectively. R and cleanup each cost 1/3 in W and 2/3 in k−l/3. Consequently after the crossing the respective lower bounds on the change of W+λ(k−l/3−δh) are

    K: .52+.022s,    L: .235+.022s,    R: −.412,    cleanup: −.39.

Here s denotes the increment on the move. Use λδ<.0225. Free four-set creation is neutral. The free counters together cost only O(1) since free triple hits create one isolated triple and the counters' cumulative changes are bounded below.

Before the crossing use W alone. Small opening misses gain at least 1/3. In correction a free pair hit loses 1/3 but leaves W−D/2 unchanged. Hence by using W−D/2 from the start if correction occurs, W at final entry pays at least the displayed rates up to O(1), since occupied moves have ΔD≤0, the initial D₀≥−2/3 and correction exit is bounded. Without correction use W directly. Final free misses before crossing have nonnegative ΔW. At the crossing k−l/3−δh≥D≥0, because h≤t−e.

If there is no crossing but correction occurred, begin tracking the combined quantity at correction exit instead, losing only O(1). If neither occurred, begin at opening exit. At this point k−l/3 is at least D₀ minus 2/3 per K,R,cleanup and 1/3 per L, and h≤H. Thus allowing .023H extra loss pays for λδh. The rates above still hold, since they already allow for the drops in k−l/3 and .52+.022·4<2/3−.083·2/3, .235+.022·3<1/3−.083/3. Free misses have nonnegative combined change.

Substitution into (4) gives at least

    .00039h+.014v+.193b+.01K+.005L − B − .023H·I − o(n),

where I indicates neither correction nor crossing. Suppose B<.0001H. Then .412R≤.0001H+.598K+.296L by s≤4K+3L. With I=0 the surviving or removed opening triples give H≤h+v+2(K+L)+R, hence .999H≤h+v+4(K+L). This contradicts the budget for large enough d. With I=1 the same contradiction follows if v+b+K+L≥5H. Otherwise (1)'s definition and s≤4K+3L give R+c≤8H for large H. No final free hits of sizes one through three were used. Thus h≤H+4K+3L+R≤29H, k≥d−K−L−R−c≥d−13H. But the stop gives k≤100+μh+pn+3v+4b+u, with u≤3v. This is below d−13H for large H. This proves (1).

## 7. Where the calculation stops

Using (2), the same necessary cost is

    B = .25P + .228s + .162R − .11c − .25z − .51K − .230L − .203u₁ − .067u₂.

In particular write Kᵢ,Lᵢ for main moves detaching i endpoints. Only deleting two directly intersecting triples can contribute K₃ or K₄. Every L detaches at most two endpoints: on a private singleton, if a port is present its own link is forced, and otherwise only the neighboring triple can lose links. Thus a necessary condition is

    .25P + .162R + .174K₃ + .402K₄ + .226L₂ ≥ .0001H.

Even concentrated releases cannot suffice when P=R=c=0 and every surviving dangling endpoint is on a one-port triple. Indeed u≤s and .047u−.022s≤.025s≤.1K+.05L. As an example, removing a shared label's two triples can expose four one-port neighbors. With no other charges the uniform quarter allowance gives B=.402, while the refined allowance gives B=−.410. The estimates apply to the whole history, so the status at termination is what matters.

For example, if P=R=0 and each K exposes at most two endpoints and each L at most one, B≤0. The number of genuine links made in that case is unrestricted. The proof does not exclude many one-sided link creations, expensive later contacts with dangling endpoints, or concentrated releases. A sufficient upper bound on this signed sum for all candidate trees is still missing. Independently audit the packet lemma, opening comparison and endpoint counts before relying on the estimate.
