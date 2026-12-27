# Keeping the two paths after a central miss

Unreviewed local addendum to GLOBAL.md. All hypotheses and dependencies of that draft remain in force. This changes its final phase. The necessary inequality below replaces the previous one on the new transcript. No simultaneous assertion on the old transcript is intended.

## 1. Odd paths at the entropy comparison

Take independent bits with p=(3−√5)/4 and q=1−p. A positive edge requires at least one of its two bits to be one. Give each required edge one unit of credit in the score, which is credits plus log₂ of the probability of satisfying all requirements.

Replace an edge xy by a path of 2m+1 edges with the same endpoints and fresh interior labels. If no other clause contains both endpoints, the score drops by at most .182m. There is no restriction on the total number of such replacements. Apply this separately to distinct ordinary links of GLOBAL, counting dangling links too. This comparison concerns the unconditioned product measure. The fixed total will be handled on the actual graph.

It suffices to replace xy by x–b–c–y. Condition on all bits other than these four. The other clauses either fail already or force a subset of x,y to be one. For the three possible numbers of forced endpoints the probability ratios, including the factor four for the extra credits, are

    0      4p²(1+2q)/(1−q²)
    1      4(p+qp²)
    2      4(1−q²).

For example if x is forced, the remaining requirements are bc and cy, satisfied when c is defective or when c is good and both neighbors defective. With neither endpoint forced, partition by the middle bits 11,10,01. All ratios exceed 2^(−.182). Summing preserves the bound. Repeat on a path edge for longer paths. No other clause contains that edge's two labels. Independent unused labels can be integrated out. The constant for one forced endpoint is sharp up to rounding. If a second clause is allowed to impose x OR y, this proof fails and the corresponding ratio can be below the stated bound.

## 2. A policy with paths of length three

Only in the final phase, keep a matching of virtual links between triple positions or to outside labels as before. A link is ordinary or represents the three real edges x–b–c–y. Its two interior labels are live, distinct and used nowhere else. A virtual link imposes no additional clause. Skip forced hits using **actual** clauses only. In particular xy alone need not hit. Keep the original pending-pair priority and the final four-free priority.

Apply these changes in order.

* If a query touches an interior label, say b, fix b defective, drop xb and bc, and keep cy as an ordinary link. Release x from this link. If y was outside, cy goes through the usual cleanup. Count this move by Q. Count one new outside endpoint c in s, even on cleanup, and count x in z if it was outside.
* On a singleton query of a directly shared position with D≤−1, inspect the four remaining positions of its two triples. Require all four positions to have ordinary links out to surviving triples, and require the two destinations on each side to belong to distinct triples. If so, answer good, remove the queried position and replace each shortened triple by its positive pair. Each side now gives a three-edge path between the two destination positions. Count this by J, separately from K. No endpoint has been detached in the virtual matching. For all other cases follow GLOBAL with the virtual matching.
* For an endpoint fixed defective by a main move, if its link is long, also fix the farther interior label defective and free the nearer one. This satisfies the entire path. For cleanup of a long link with both ends outside, fix b defective, release x and use cy as the pending pair. Each such additional fixing counts once in X. Mere detachment at one end keeps the path intact.

In the second rule J is a new counter, unrelated to the opening count called J in GLOBAL §3. Interior touches take precedence over ordinary occupied moves. An outside singleton miss still forces the opposite virtual port defective **by restriction**. On a long link this means also choosing the interior next to the missed label defective. The actual miss and all path edges are then satisfied. The same convention applies if a private singleton miss forces a port. No argument assumes that the end bits of a long link must hit.

If V is the number of surviving long links then

    V+X+Q = 2J,            u+R+2c+z = P+s.

The first identity counts their lifetimes. The second follows from GLOBAL with the extra Q update. A Q can expose one new outside endpoint and can isolate at most one triple. Every new long link has distinct destination triples. Later updates cannot merge two old triples or attach a dangling endpoint to a new triple.

## 3. Score and range checks

Use the actual number of pair clauses in W, so a long link counts three. The virtual population l still includes all interior bits. Let C=k−l/3−δh. With the conventions of GLOBAL, beyond the old moves the changes are

| event | ΔW | Δ(k−l/3) | ΔD | upper bound on Δh |
|---|---:|---:|---:|---:|
| J | 2/3 | 1/3 | 1/3+δ | 0 |
| Q before cleanup | 2/3 | −2/3 | −2/3 | 1 |
| X additional to base move | −1/3 | −2/3 | −2/3 | 0 |

Indeed J trades two triples for two more real pairs, removes one good and deletes an entire direct component. Q deletes two incident edges. X accounts for two more deleted edges and one additional fixed defective relative to ordinary processing. The base move counts its own edge deletion or cleanup as usual. Thus both W alone and W+λC pay at least .66J+.58Q−.39X beyond the old rates. In the no-crossing case the original allowance at opening exit is unchanged.

The opening and correction do not change. A J move leaves D negative. After the crossing, looking from the last J if one occurred, the free counters can add at most four by their cumulative interval [−1,3]. Thus D≤4 still holds. In the terminal stopping rule use the mean on the actual exterior, including path interiors. The degree bound is still two. The original 50-unit tolerance suffices. At most two principal triples and four incident paths disappear, costing at most fourteen clause deletions. A move can also shorten at most two four-sets and add at most two clauses in their place plus one query clause, or create two middle edges on J. At most four extra defectives are fixed, on top of at most one main removal and four pending cleanups. Even allowing two more labels for goods, the clause and label changes plus the isolation corrections stay below 50 by the same coupling. For the minimum hitting set check, fewer than 20 units of slack suffice by keeping all surviving labels of the old hitting set and adding one per new clause. Constraints involving a removed label are deleted or satisfied by restriction. The original 100 units suffice.

Apply the concentration and padding argument on the actual graph. Only in the unconditional probability term of GLOBAL (4) use §1, compressing each long link and forgetting its two unconstrained interior bits. The resulting ordinary network has the same v,h,b,uᵢ. Hence (4) loses at most .182V. There is no change of total weight or population in the entropy identity.

## 4. Result

Define B by GLOBAL (1), with s including Q contributions. Then for sufficiently large d under the same jump and depth hypotheses,

    B′ = B + .39X + .182V − .65J − .54Q ≥ .0001H.

Indeed the lower bound at the end of GLOBAL §6 becomes

    .00039h+.014v+.193b+.01K+.005L+.01J+.018Q − B′ − .023H·I − o(n).

Here .022Q was used to include the new s contributions. For clarity, write A₀=K+L+J+Q. If B′<.0001H, the flow bounds s≤4K+3L+Q and X≤2J give

    .412R+.39c ≤ .0001H+.598K+.296L+.65J.

If I=0, H≤h+v+2A₀+R, hence .999H≤h+v+4A₀ and the lower bound contradicts the depth budget. If I=1 and v+b+A₀≥5H, the same contradiction follows. Otherwise R+c≤9H, X≤10H, V≤10H. We have h≤H+4A₀+R≤30H and k≥d−A₀−R−c−X≥d−24H. But the stop implies

    k ≤ 100+μh+pn+3v+4b+u+2V,

with u≤3v. This is impossible for large d since n≤3d+2 and H=floor(d/1000).

Equivalently the correction to B is

    B′−B = .208X − .286J − .722Q.

Thus the path construction earns a surplus when retained or touched internally. Dissolving both paths by endpoint moves can still cost .130 per central miss before the other terms in B. There is no bound here excluding all adverse histories.

## 5. Which later tests can pay for the loss?

The same argument permits replacing B′ by B′−.015Kₚ, where Kₚ counts K moves hitting a port. Indeed s plus the number newly isolated on this move is at most three, including the opposite triple. Thus 2/3−.083·2/3−.0225(3−s) exceeds .535+.022s. The contradiction with a small adjusted B′ is unchanged except that .598K becomes .613K, still below .65K.

By the lifetime identity the correction to B equals .065X−.143V−.865Q. Each X is charged to a port hit, an L forcing a port on a long link, an R, or a cleanup. Let L* count the second kind. Hence X≤Kₚ+L*+R+c. Substituting the outside endpoint identity gives the simpler necessary condition

    .25P + .227R + .174K₃ + .402K₄ + .226L₂ + .065L* ≥ .0001H.

Here subscripts count detachments on the main move. In detail s contributes .228 per detachment after substitution. A port K has at most two and contributes at most .456−.51+.065−.015<0. All other K with at most two also contribute negatively. L with at most one contributes at most −.002 before the L* allowance. Q contributes at most .228−.865 and cleanup at most −.11+.065. The dropped V,z and endpoint discounts all have nonpositive signs. This shows why repeated cuts at interior labels, or endpoint hits alone, do not suffice to evade the bound. L* can overlap L₂.

## 6. The repeated example

In OBSTRUCTION.md the opening contributes at most .402H/6 to B′. Every complete component whose center is tested in the final phase qualifies for J. At that test D≤−1 because the five direct components just created decrease D by 5δ, and between complete components D decreases overall. No endpoint is touched again. Each such component gives V=2 and contributes −.286 to B′. In particular this repeated test schedule cannot be the prefix of a tree with the proposed saving for sufficiently large d.

For the last assertion, after a completed component at most 17 labels have been used apart from the recycled free fourth labels. Thus A falls by at most 17 per component from d−pn, up to a bounded incomplete component. The stop therefore needs more than .02d complete components for large d. It is reached with labels to spare since each completed component still requires at least eight defectives on its 16 remaining labels by the eight disjoint original links. The contribution of the opening is too small to offset the negative linear sum. The argument is about this specific repeated schedule under the modified answers. A tester can change queries in response to a central miss.
