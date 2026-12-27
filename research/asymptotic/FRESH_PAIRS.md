# Paying for mixed tests on untouched four-sets

Unreviewed local extension of ODD_PATHS.md and GLOBAL.md. Their jump, depth, and asymptotic hypotheses apply. This is a necessary condition on a new prefix. It does not settle the strict conjecture.

## 1. What changes

In GLOBAL a test of one private item and one free item creates a dangling link (counter P). Distinguish P₃, where the group is already a triple, from a test on a still intact positive four-set. Use the size before any shortening. Only the second case changes. Four-sets exist only in the final phase.

Keep a counter E starting at zero. Write δ=.270715 and ρ=2/3−δ. On the specified two-item test, after the usual forced and pending priorities, do the following.

* When E≥0, use the original hit. Shorten the four-set retaining the queried item, and link that item to the free one. Subtract δ from E. Count this by F₊.
* When E<0, take a miss. Both items are good and the other three members of the four-set form a positive isolated triple. Add ρ to E. Count this by F₋.

These are all the updates of E. The hit makes a distinguished dangling link. Once its outside endpoint or its attached position is removed, it loses this distinction permanently. A later link at the same position has no inherited discount. At most one distinguished link ever originates at a given triple, since no move restores a four-set. Write u★ for the number surviving.

The changes in D are exactly the counter changes. The changes in W are zero and 1/3, respectively. The changes in C=k−l/3−δh are zero and ρ. Thus

    −δ ≤ E = ρF₋−δF₊ < ρ,
    F₋/3 ≥ .2278F₊ − O(1).

Indeed δ/(3ρ)>.2278. This payment holds whether a move is charged using W alone or W+λC. It even holds across the switch between them. No reset is made at the crossing. The cumulative D change on any interval from this counter is less than 2/3. Consequently D≤5 suffices throughout the final phase, using the last J argument of ODD_PATHS. The estimates for the mean jump and feasibility still apply. The new miss deletes one four-set and two labels and inserts one triple. It needs no cleanup.

## 2. Price only the surviving links

Let U★=.226u★+.260(u−u★). The network estimate GLOBAL (3) holds with U★ and .003v in place of U and .014v, respectively. This also holds after virtual compression of long links, with their .182V loss as before.

To check, take the sixteen local bounds with provisional price .25 per dangling endpoint in GLOBAL §5. At a triple with a dangling links and j attached leaves, the worst price adjustment when a≥1 is

    (−.024+.010(a−1))/(1+j).

This allows one distinguished link and charges every other dangling link .260. No adjustment is needed for a=0. The least adjusted margin exceeds .003, at three ports with one dangling link and no attached leaf. The case of three dangling links costs only .004 in adjustment since two are ordinary. Pure stars and isolated four-sets are unchanged. The distinction depends only on the actual history. In particular a new outside endpoint created by detaching a genuine link cannot be distinguished.

## 3. Necessary inequality

Use the counters of ODD_PATHS. Kₚ counts port hits. Put

    B★ = U★ + .412R + .39c − .51K − .015Kₚ − .230L − .022s
         + .39X + .182V − .65J − .54Q − .226F₊.

Then for sufficiently large d the stated policy forces

    B★ ≥ .0001H.                                                   (1)

Indeed, after the new payments, the excess in ODD_PATHS §§4–5 is bounded below by

    .00039h + .003v + .193b + .01K + .005L + .01J + .018Q
       + .0018F₊ − B★ − .023H·I − o(n).

For completeness let A₀=K+L+J+Q and suppose (1) fails. Since s≤4K+3L+Q,

    .412R+.39c ≤ .0001H + .65A₀ + .226F₊.

If I=0, every opening triple survives or was removed by a counted deletion, and the opening also counts opening R moves. Thus H≤h+v+2A₀+R, giving .999H≤h+v+4A₀+F₊. The excess is positive for sufficiently large d.

If I=1, the same conclusion holds if any of A₀≥5H, v+b≥8H or F₊≥14H holds. Otherwise R+c≤17H, X,V≤10H and F₋≤10H for large H. There were no final free hits of sizes one through three. Hence h≤H+4A₀+R+F₋≤48H and k≥d−A₀−R−c−X≥d−32H. But at the stop

    k ≤ 100 + μh + pn + 3v + 4b + u + 2V,

where u≤3v and n≤3d+2. This is less than d−32H for large d. The bounded counter errors are absorbed in the asymptotic term.

## 4. Eliminating the four-set term

A distinguished link cannot participate in a J move because it goes outside. Removing it consumes either one R, one z or one cleanup. A cleanup can consume at most one distinguished link. Consequently

    F₊−u★ ≤ R+z+c,
    u+R+2c+z = P₃+F₊+s.

Combining these gives

    U★−.226F₊ ≤ .260(P₃+s) − .226R − .486c − .226z.

The odd-path correction equals .065X−.143V−.865Q and X≤Kₚ+L*+R+c. Substitution into (1) therefore gives

    .260P₃ + .251R + .238s − .510K + .050Kₚ − .230L + .065L*
      − .031c − .226z − .143V − .865Q ≥ .0001H.                 (2)

For a simpler list split off Q's one detachment, use the port bound of two detachments, and discard nonpositive terms. Let Kₚ₂ count port hits with two detachments. Then

    .260P₃ + .251R + .016Kₚ₂ + .204K₃ + .442K₄
       + .008L₁ + .246L₂ + .065L* ≥ .0001H.                    (3)

As in ODD_PATHS, L* may overlap L₁ or L₂. Neither four-set answer appears. This comes at a price. Compared with the earlier list, small positive coefficients now appear for two more deletion types. This is a different policy, so the two lists cannot be intersected. The signed form (2) is stronger.

## 5. An example and the next limitation

Consider n=3d+1 in the reduced problem. After the opening, repeatedly test four fresh items, then one member of that group with a fifth fresh item. Start with H disjoint opening triples. Reuse a released unconstrained label as fresh on a later repetition. Under the old hit-only rule each completed group is a positive triple with one dangling link, plus an unused label. Its exact independent-bit contribution is

    2+log₂(p+qp(1−q²)) < −.032.

This follows by conditioning on the shared member. The new rule pays for all these groups together, even allowing later genuine links. Here is a direct check that the repeated schedule has enough labels to reach the stop. Let f=1−q² and w=1/(1+qf). On a hit the shared item is defective with conditional probability w. The mean on the four constrained labels is

    m = w(1+3p)+(1−w)(1+2p/f).

Indeed when the shared item is good, the outside item must be defective and the remaining pair must be positive. The fifth label is released. The reduction in the stopping gap A is m−4p on a hit and μ−5p on a miss. Thus per complete group, up to a bounded cumulative rounding error, the average reduction exceeds .677 and the average number of fresh labels used is below 4.41, since

    (ρ(m−4p)+δ(μ−5p))/(ρ+δ) > .677,
    (4ρ+5δ)/(ρ+δ) < 4.41.

The gap just after the opening is at most d−pn<.428d. Fewer than .633d groups plus a constant suffice, using fewer than 2.80d items including the opening for large d. The opening has no correction and D remains negative because E is bounded. No event in (3) occurs on this prefix. Thus this schedule under the modified answers cannot occur in a tree with the proposed saving. This does not exclude a tester changing course after a miss.

## 6. Cancelling mixed tests on triples

There is a further version of (1)–(3). In the final phase when D≤−1, use the following rule before a P₃ move. If the triple dates from the opening, allow at most floor(H/2) such cancellations of opening triples in total. All other eligible cancellations are unrestricted. Count a cancelled query separately, excluding it from P₃.

* On an isolated triple, miss the queried private position and the fresh item. The two remaining positions form a pending pair.
* On a triple whose only incidence with another clause is one ordinary dangling link, again miss both queried items. Fix the port defective, releasing the outside endpoint and the unused third position. Count one z. This is a restriction, since the port need not have been forced. Do not count an L, K, s or cleanup.

On the first move ΔT=2 and one clause disappears. On the second ΔT=1 and two disappear. In both cases Δk=−1, Δl=−3, ΔW=0 and ΔD=δ. The change in C is δ or zero, respectively. The special counter E is untouched, even if the second move destroys a distinguished link. The loss is already allowed for in z. No neighbor is newly isolated. After the last J or cancellation the value of D is still negative and all free counters plus E can add less than five. The stop and feasibility checks continue to apply.

The only remaining issue is the counting contradiction in §3. For I=0 replace the opening inequality by H/2≤h+v+2A₀+R. This gives .499H≤h+v+4A₀+F₊. Even the smallest payment per unit, .00039, times .499 exceeds .0001.

For I=1 in the small-count case count cancelled triples by their origin. No final free triple hits occur. Opening and F moves contribute at most H+F₊+F₋≤25H such triples. Every other newly made triple starts with a connection to another triple, either directly or via a genuine link. This includes four-sets shortened for a mixed addition or join. Before cancellation that triple must lose its last such connection. A cancellation itself never destroys a connection between distinct triples. K,L,J,Q each affect at most four surviving neighboring triples, even allowing long paths. R only removes a dangling link. Thus at most 4A₀ additional triples can be cancelled. Total cancellations are bounded by 45H. Hence k≥d−77H, still greater than the upper bound at the stop. This proves the same necessary inequalities with the reduced P₃ count.

The new rule does not address all triples. In particular the opening itself is unchanged. Even for an isolated opening triple the natural miss erases it with no W gain. Removing the opening cap without replacing that part of the proof would invalidate the current counting argument.
