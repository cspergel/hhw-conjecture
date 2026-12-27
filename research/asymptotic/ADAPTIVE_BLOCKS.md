# How long can an adaptive group-testing strategy keep information local?

Independent unreviewed research draft. The proof does not assume any of the other local drafts, computer searches, or threshold laws. The weighted adversary was developed in a parallel strategy investigation, using the pending-pair idea of the companion notes. No priority claim.

## 1. Statement

A deterministic noiseless adaptive OR tree knows that exactly d of n items are defective. Say the tree is at a reset when it has identified the status of **every item tested so far**. At that point no test has constrained the untouched items except through the remaining total. Start at a reset and stop the next block on the first new reset after at least one new item has been tested. Ignore already known items in queries, and prune forced tests. The block size counts distinct new items touched, including those identified early in the block. The choice of these items, the stopping time and the next block can all depend on answers.

Suppose 2d<n≤3d. Let B≥1 be a bound on block size on every feasible path for blocks starting with at least B remaining defectives and B remaining goods. There is no restriction on the final part once either count is below B. Then the worst depth satisfies

    depth ≥ n − 3B − 2√(Bn).                                 (1)

There is also a bound n−C(B) independent of n for fixed B, with an explicit though loose constant in §5. In particular, if a tree saves at least εn tests relative to n, it must have a block of at least ε²n/25 items on some path. Apply (1) with the actual maximum block size and use 3x+2√x≤5√x for 0≤x≤1.

A block need not be a fixed set. A single unresolved item carried along while testing many others can make a block large. Section 7 uses additional checkpoints to bound the number simultaneously unresolved. A lower bound within o(n) of n does not give exact individual optimality. In particular this argument does not settle the strict HHW question.

## 2. A distribution on outcomes of one unrestricted block

Let the block start with both counts at least B. Every assignment on any at most B new items can be extended to the total. Consequently all such answer paths are available. A leaf identifies all touched bits even if one forgets the total. Conversely, if a partial path were about to touch more than B distinct items in this block it would be a feasible violation of the size hypothesis. Thus the block is an unrestricted decision tree, allowed to draw new labels as it goes. For each terminal outcome write m for its size, D for its defectives, G=m−D for its goods and t for its actual test count.

**Lemma.** There is a probability distribution on terminal outcomes with

    E[t−m] ≥ 0,      E[3D−m] ≤ −1/(1000B).                       (2)

The distribution need not be used by the tester. The adversary will sample outcomes to prove existence of a long path.

For every real u we first show that on some outcome

    t−m ≥ u(3D−m+1/(1000B)).                                    (3)

Put b=1−u and a=3−2b. Then m+u(3D−m)=aD+bG. The following four ranges cover all slopes.

**u≤0.** Follow all defectives. Each touched item needs its own singleton test among the new labels to separate it from the outcome changing that one bit only. Hence t≥m, as required.

**0<u≤1/2.** Miss free singleton tests. On any larger free test impose a positive pair, ignoring the other labels. On the first nonforced touch of such a pair choose a queried member defective and release its partner as free. At creation charge both tests, the actual one and the first future touch. That future test merely redeems the earlier credit. No terminal can leave a pending pair untouched, since its two members are still interchangeable and their count is unknown. The pair gives 2−a≥0 excess and each singleton miss gives 1−b=u. At least one singleton miss is needed. Even the last pending touch releases a free label, which must eventually be determined. This proves (3).

**1/2<u≤.697.** Equivalently .303≤b<.5. Use §3.

**u≥.697.** Put Z=2^(−a)+2^(−b). Draw new labels independently with defective probability 2^(−a)/Z. The mass of a terminal outcome is exactly 2^(−aD−bG) Z^(−m) because the tree identifies all its touched bits and never looks at the rest. The masses sum to one. The binary tree inequality Σ2^(−t)≤1 gives an outcome with t≥aD+bG+m log₂ Z. We have log₂ Z>.001u throughout this range. At u=.697, 2^(−.303)+2^(−2.394)>2^(.000697), and the derivative of log₂ Z with respect to u is 1−3·2^(−a)/Z, increasing and greater than .4 there. The accompanying tests enclose the starting constants.

Finally take the convex hull of the finite outcome points (3D−m+1/(1000B),t−m). If it missed the closed quadrant with first coordinate nonpositive and second nonnegative, strict separation would give either a vertical separator, impossible by the all-good outcome, or a slope u≥0 for which every point violates (3). This proves (2). A maximizing distribution under the first-coordinate constraint can be chosen on at most two points by elementary linear programming.

## 3. The middle slopes

Keep positive pair and triple clauses on unfixed labels, of item degree at most two. Repeated clauses count with multiplicity. A pair with two degree-one members is moved to the separate pending list and contracted as below. All other unfixed labels are free or in clauses. A label first encountered during a test can simply be introduced as free.

Here a block leaf means a reset, not necessarily a leaf of the entire tree. If an answer is forced only by the adversary's restrictions, follow the corresponding real branch. Count every newly touched item in m even if no test credit is claimed. A newly touched item without a status or constraint remains free until resolved.

Let e be the number of active clauses, w the number of labels of degree one belonging to a pair, and r=.5−b. Use the score

    T − aD₀ − bG₀ − e − rw,

where T counts charged tests including pending credit, D₀ counts fixed defectives and one reserved per pending pair, and G₀ counts fixed goods. Initially the score is zero. A pending pair has no active incidence. Upon isolating a pair book one future test and one reserved defective and take the pair off the active list. This changes the score by 1−a+1+2r=0. On first nonforced touch of any pending pair fix one queried member defective and free its partner, leaving the score unchanged. Skip tests already forced by known labels or positive clauses, without charging them. Delete known goods from queries.

1. If a queried label is in two clauses, fixing it defective and deleting both earns 3−a=2b before changes to w. At most four new outside ends can appear. When at most three would appear, take this hit. The increase is at least 2b−3r≥.015.
2. Otherwise all queried degree-two labels would expose four ends. Each such label is shared by two triples whose four remaining positions each belong to a pair. No other queried label belongs to those triples, since their other positions are degree two and a hit on a pair and a triple exposes at most three ends. For each such center strengthen one incident triple to the positive pair of its other positions. These choices are disjoint as triples, and the four positions keep degree two. No outside ends are created. The center now has degree one. This preliminary restriction costs nothing, and does not receive a test credit. All queried labels now have degree at most one.
3. At width at least three, require a positive triple on any three queried labels. At width two with both labels of degree one, require the tested positive pair. No new outside end appears and the test pays for the new clause. The same rule works on one outside end and one free item, replacing the old outside end by the new one.
4. The remaining width-two tests have two free labels or one free and one private triple member. Miss both. A shortened triple becomes a pair. The gain before outside ends is 1−2b=2r, paying for up to two ends.
5. On a free or private triple singleton take a miss. The gain is at least 1−b−2r=b. On an outside singleton take a miss and fix its neighbor defective. This neighbor has degree two, since isolated pairs were contracted. Delete both clauses. Before outside ends the gain is 3−a−b=b. At most two new ends arise and the queried outside end disappears, giving gain at least b−r.

Perform pending cleanup after each move. These restrictions are feasible because no total is imposed on the block and all residual clauses can be satisfied by all ones. All earlier answers follow from the fixed labels and clauses. Queries involving several pending pairs need settle only one pair. Redeeming its credit is legal even if other clauses occur in the query.

At a terminal no active or free label remains. Otherwise all ones on the unfixed labels and changing one of those ones to zero give two possibilities, since clauses have size at least two. This also excludes any pending pair. At least one move paid strictly. Indeed the last move fixing any status cannot be a pending redemption because it releases a free label. A width-two miss shortening a triple leaves its other two labels undetermined. A width-two miss of two free items earns 2r, which could be arbitrarily small near b=.5. For this last case use the refinement below.

When 2r≥1/(1000B) the preceding argument gives (3) directly. For 2r<1/(1000B) instead use the pending-only policy of §2 from the start. There are at most B reservations since each ultimately fixes a distinct defective. Their total loss is below .001 and at least one singleton miss earns u>.5. This proves the claimed uniform-in-history margin for the specified B.

## 4. Returning to the exact total

At a reset write l for untouched items and k for the defectives among them. Put v=l−3k. Initially v≤0. Stop at the first reset with k<B or l−k<B. Until then let X=3D−m in the next block, so v changes to v+X.

* If v<0, take the all-defective outcome. It costs at least m and gives X=2m.
* Otherwise use (2), conditional on the history.

Each outcome extends to the remaining total, so this defines a distribution on feasible paths, which can be completed arbitrarily after the stop. The expected test count before stopping is at least n−E[l at stop], by summing conditional expectations over at most n blocks.

With v₊=max(0,v), the conditional expected increase in v₊² is at most 4B E[m]. When v<0 this follows from (2m)²≤4Bm. Otherwise expand (v+X)², using E[X]≤0 and X²≤4Bm. Summation gives E[v₊² at stop]≤4Bn.

If k<B at the stop then l≤3B+v₊. If l−k<B, the all-defective choice could not have decreased the good count. On entry from v≥0 one has v≥−B after the last block, so l=(3(l−k)−v)/2≤2B. An immediate stop with too few goods also has l<2B by 2d<n. Thus E[l at stop]≤3B+2√(Bn). The maximum test count is at least the expectation, proving (1).

## 5. A constant for fixed B

Let η=1/(1000B), c=η/(2B) and λ=η/(36B²). Consider exp(λ(v−cl)). When v≥0 its conditional expected multiplicative change is at most one. Indeed Y=X+cm satisfies E[Y]≤−η/2 and |Y|≤3B, so exp(x)≤1+x+x² for |x|≤1 gives

    E[exp(λY)] ≤ 1−λη/2+9λ²B² ≤ 1.

When v<0 the next value is at most exp(λ(2+c)B) exp(−λcl). The pre-block populations l are strictly decreasing positive integers. Summing the upper bounds on expected increases over these visits gives

    E[exp(λ(v−cl)) at stop] ≤ 1 + exp(λ(2+c)B)/(exp(λc)−1) = H.

At the stop v≥l−3B if k<B. For the other stopping condition l≤2B, so in either case exp(λ(1−c)l)≤exp(3λB)(1+exp(λ(v−cl))). Jensen's inequality gives the explicit bound

    C(B) = (3B + log(1+H)/λ)/(1−c)

on the expected number left, using natural log. This is only a theoretical constant. The simpler bound (1) is preferable for many finite parameters.

## 6. Scope

As a corollary no fixed unrestricted block of m items admits a uniform bound t≤AD+BG+h with (A+2B)/3+h/m<1. Here A and B are coefficients, unrelated to the earlier size cap. Use (3) with u=(A−B)/3, dropping the strict margin for u<0 by the all-defective argument. Equivalently, mix the outcomes of (2) with the all-defective leaf to get expected D=m/3 and expected depth at least m. The mixture can use two outcomes by maximizing depth under the single mean constraint. Its weights can be rational since the counts are integral. Repeating a fixed block realizes such a mixture at exact density one third on suitable lengths.

This is a restriction on constructions. General exact-count trees can carry unresolved information between large sets and need never return to a reset until the end. No claim about optimality for a fixed additive saving follows from (1) or §5.

## 7. Simultaneously unresolved items

In a pruned exact-count tree let w be the maximum, over all feasible histories, of the number of distinct already tested items whose status is not determined by that history and the total. Put W=max(1,w). If the tree has height T, then for any positive integer L with B=L+W−1,

    T ≥ n − 3B − 2√(Bn) − nw/L.                                (4)

First remove determined good items from all future tests, including determined items never previously touched. Prune forced tests. This leaves the same information and cannot increase w. Each remaining test introduces at most W new labels. To see this, suppose it introduces m≥2. Some feasible parent assignment has a defective among these labels. If the assignment is mixed on them it already gives the desired mixed hit. If all m are defective, move one of these defectives to an outside good not contained in any earlier negative test. Such a good exists because a feasible miss places all d defectives outside the m and outside all earlier negative tests. Earlier hits are preserved since they avoided the m. The new test still hits. By permuting the m in this mixed hit, every one is ambiguous on that branch. Hence m≤w.

Simulate the tree, ignoring extra information when choosing its next query. After every group of original tests that introduces at least L new labels since the last checkpoint, pause at the first such time and test individually every still-ambiguous item among the labels seen so far. This takes at most w additional tests, since the simulation has at least the original information. At most n/L pauses are possible. The pause ends at a reset. Each group, including its pause, uses at most L−1+W distinct new labels. The final incomplete group also ends at a reset. If the extra information forces an original answer, the simulation can skip its test while still keeping the original checkpoint schedule. Even labels skipped in this way and first queried during the pause are included in the original group's bound. Pruning cannot destroy identifiability of the already tested items at checkpoints. Applying (1) to the simulation proves (4).

For example if T≤(1−ε)n with 0<ε≤1, then W≥ε³n/100. Otherwise ε²n>100. Set L=ceil(ε²n/25), giving B≤.05ε²n, and nw/L≤.25εn. The total error in (4) is at most (.15+2√.05+.25)εn<εn, a contradiction. In particular for fixed ε and sufficiently large n the ambiguity w itself is linear on some feasible branch. This is a necessary structural condition, not a bound excluding such a branch.

## Checks

Run `python -B -m unittest test_adaptive_blocks` using Python 3.10 or later. The tests include a minimax calculation on variable-size trees with at most four labels and an enumeration of fresh-label ambiguity for several small exact-count problems. They check examples and arithmetic. They do not certify the general argument. No literature priority check or independent human review has been performed.

