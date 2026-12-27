# A necessary prefix inequality at record savings

Unreviewed research draft. This argument uses only exact decision trees and the isolated-pair idea. It does not assume the epoch estimates. It applies separately to the strict and inclusive questions.

## The comparison

Choose b = 0 or 1 and work throughout in the region 0 < d < n ≤ 3d−b. Fix 0 ≤ α < 1. Define the score

    S(d,n) = n − M(d,n) − αn.

Suppose S(d,n) is strictly greater than the score at every smaller population in the region. Consider **any** feasible history of t tests in an optimal tree here. Let G be the number of distinct items in negative tests. Delete them from all positives.

Choose x remaining items to fix defective and disjoint groups of size at least two on other remaining items. Require at most one good in each group. Every residual positive must contain a fixed defective or at least two members of one group. Put p = Σ(group size − 1). Require

    k = d−x−p ≥ 1,    n−d−G ≥ 1,
    N = min(n−G−x−p, 3k−b) < n.

Then for **every** such choice,

    C = max{G+x, 3x+2p−(3d−b−n)} − t > α(n−N).            (1)

In particular at the first population saving two tests in the strict region take b = 1 and α = 0. Every admissible comparison must have C ≥ 1. More generally if a fixed proportional saving εn occurs for unbounded n, take any 0 < α < ε. Scores are unbounded, so there must be infinitely many strict population records for this α. At these records even C = o(n) is impossible when n−N is linear.

For example at n = 3d−b, one pair miss and one disjoint triple hit as the first two answers give G = 2, x = 0, p = 1 by requiring a pair inside the triple. Thus C = 0, excluding that prefix at a record whenever the count conditions hold. More generally j disjoint residual positives of size at least two after j hits and j misses, with G ≤ 2j, give C ≤ 0 by choosing a pair from each. This applies in either order and does not require the original positive pools to have been disjoint.

## Proof

The required statuses and groups define a subfamily of the continuation. After setting aside the G goods and x defectives, contracting a group of size m costs at least m−1 tests and leaves one free item. Here is the argument, adapting the isolated-pair proof in [Draft](DRAFT.md). Outside requirements consist only of other disjoint groups.

For the first contraction designate a particular member defective. This leaves the same condition on m−1 members. Both families are feasible since one can put at most one good per group plus arbitrary free goods, with the same available good capacity before and after designation. The assumed counts allow the entire sequence of contractions.

Every longest path of an optimal tree without forced tests must touch the group. Otherwise its assignment has the entire group defective, by permutation symmetry and unique identification. In a depth-zero tree one could exchange a group member with an outside good, contradicting uniqueness. Otherwise the sibling at the last test is also a leaf, likewise with all group members defective. Add to the first assignment an outside defective present only in the sibling, removing a group member. This respects all earlier answers and the outside restrictions, giving a third candidate at their parent. That is impossible.

At the first touch on each branch the test meets exactly one group member, since testing two would force a hit. Permute the members locally to make the queried member the designated one, relabeling the subtree and outputs. All first-touch subtrees are disjoint and earlier answers are invariant. Restrict to the designated member defective and suppress this forced test. Every originally longest path has lost at least one test or disappeared. Iterating proves the contraction cost. This is a comparison of optimal depths and need not be a literal continuation in the supplied tree.

After contraction there are k defectives in n−G−x−p items. If necessary fix surplus goods to reach N. We have k < N ≤ 3k−b. Therefore

    M(d,n) ≥ t+p+M(k,N).
    S(d,n) − S(k,N) ≤ n−N−p−t − α(n−N).

Expanding n−N−p−t gives C. Strict record status proves (1). No asymptotic error or computation enters this argument.

## Overlapping positives

Suppose there are i hits and j misses and no residual singleton. Keep multiplicities. While some item belongs to at least two remaining pools, fix it defective and erase all pools it meets. When this ends use one pair from each remaining pool. The selected items are distinct and outside those pairs. If x items were fixed and p pairs selected, then

    e = i−2x−p ≥ 0.

Each erasure of a pools contributes a−2 to e. Write z = i−j−x, w = 2j−G and h = 3d−b−n. Substitution gives exactly

    C = max{−z−w, z−2e−h}.

Thus at a record the closed interval

    −w−α(n−N) ≤ z ≤ 2e+h+α(n−N)

is forbidden whenever the comparison counts are admissible. This applies to every erasure order. A sufficient count check for a nonempty history with a hit is i < d and G < n−d. If the misses average at most two new goods, z = 0 always suffices to contradict record status. Repeated contacts at a common item can enlarge the forbidden interval on the positive side. The argument does not require the positives to have been queried together or to have bounded width.

## Why the previous prefix filter alone is insufficient

The example below concerns the inclusive boundary. It separates the numerical condition in [Prefix filter](PREFIX_FILTER.md) from what is needed to bound a fixed proportional saving. It does not disprove that draft's conditional implication.

Take n = 3d, d ≥ 10, r = floor(d/2). Use r disjoint fresh pair tests. After each pair miss from the third through the last, test one fresh triple. After the last such triple test one more fresh triple. The triple outcomes do not affect this schedule. The total number of triples is r−1, and 2r+3(r−1) ≤ n. Stop the schedule on a pair hit. Omit forced tests if needed.

* A pair hit after zero or one miss uses the same propagation strategy as in Prefix filter. There are no earlier triples on these branches.
* After i ≥ 2 pair misses and before another pair test, at most i−2 triples have been asked. On a pair hit, spend one further test to find a defective in it. Ignore the triple information and use individual testing on at most n−2i−1 other labels. Total cost is at most i+(i−2)+2+n−2i−2 = n−2.
* If all pairs miss, individual testing after the schedule costs at most n−2r−1, for total n−2.

Follow pair misses and triple hits. The final remaining population is at least 2d. Every triple label remains individually ambiguous throughout the schedule by choosing representatives and filling out to d on the remaining population. All scheduled answers are unforced. One can miss the next triple while keeping earlier representatives, or insert a defective in the next pair. The final individual order and swaps in Prefix filter apply unchanged, so this prefix extends to a path of length n−2.

After i pair misses and j triple hits the old filter has G = 2i, f = 0, m = j and t = i+j. Hence B = |i−j| ≤ 3, with equality just before the first triple. For any fixed δ > 0 the entire schedule passes for large n. The retained path sum is at least r(r−1)/2, even on this longest path. A constant allowance of three already suffices.

In contrast, just after the last triple take one private pair in every triple. We get C = 1 and n−N = 3r−1. Such a history is impossible at sufficiently large records for any fixed positive α by (1). This explains why maximizing the old count over all depth n−2 trees cannot finish the argument. The example is not asserted optimal.

## Tests and remaining problem

Run `python -B -m unittest test_record_prefix test_prefix_filter test_split_gap`. The new test uses binary decision recursion over all splitting OR pools with individual and information bounds. It checks 103 disjoint group families through seven labels, the cost algebra and the schedule through d = 500. The propagation base is taken from [Boundary family](../../BOUNDARY_FAMILY.md). The finite tests do not establish asymptotic optimality.

What remains is to force a prefix violating (1) in any hypothetical record tree, or to control the histories for which every available choice has large C. The obstruction is joint coverage of overlapping positives without spending too many fixed defectives. The inequality alone gives no proof that such a cheap choice always exists.
