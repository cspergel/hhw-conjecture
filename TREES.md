# Recursive payments for the seven small trees

Unreviewed proof draft. Use the original network of [NETWORKS](NETWORKS.md) with $t$ positive triples, $l$ disjoint positive links, $u$ dangling endpoints and $n$ items. Each bit is in at most two clauses. As there, no isolated ordinary triples here. Let $G(x)=4^{-|x|}/Z$ on satisfying assignments before imposing a count, and $m=\mathbb E_G|x|$.

**Proposed result.** For $|k-m|\le K\sqrt n$ with fixed $K$, unrestricted adaptive testing height satisfies
$$L(k)+t+l-n/3+u/6\ \ge\ 2k+.0001t-o(n).$$
The reserve $u/6$ is a hypothesis on the preceding ledger if using this as a terminal estimate. This does not supply it or cover intersecting pair clauses. The improvement is at the original mean, with all seven exceptional shapes allowed in arbitrary multiplicities.

## 1. What has to be paid

An exceptional component is an entire tree from NETWORKS §4 with all three positions linked at each vertex. Such trees are isolated from the rest even **before** splitting overlaps because all three bits already have degree two. A tree of $v$ vertices has $2v+1$ links and $v+2$ dangling endpoints. Call the triple positions ports and the outside endpoints leaves. Give each tree a target gain $g_v$ beyond Gibbs entropy.

| Shape | $g_v$ | Surplus including gain and reserve, rounded |
|---|---:|---:|
| Path 1 | .126 | .003211 |
| Path 2 | .118 | .022405 |
| Path 3 | .100 | .030162 |
| Path 4 | .080 | .035764 |
| Star 4 | .080 | .034310 |
| Path 5 | .070 | .051349 |
| Arms 1,1,2 | .070 | .049739 |

The local calculation below yields
$$L(k)\ge 2k+\log_2 Z+\sum_{\rm exceptional}g_v-o(n). \tag{1}$$
For the remaining components the bounds of NETWORKS suffice. To check the uniform .0001, a linked component on $v\ge7$ centers has at most $3v$ triples including attached leaves and surplus at least $.0208v-.143>.0003v$. Cyclic components satisfy the stronger $.0208v$ bound. For a tree with $2\le v\le6$ containing a center of link degree below three, the degree-one improvement gives at least $.0208v-.143+.1227$. If the improvement is instead at genuine degree two, the bound for $v\ge4$ is $.0208v-.143+.0619$ and the three-vertex case uses the improved middle contribution above .16. Six fully linked vertices give more than .00352. A lone linked center of degree below three clears .0001 per triple by the insertion table, as do pure overlap stars. Combining gives the claim.

## 2. Drawing the assignments

As in [PACKETS](PACKETS.md), always take the first query of an optimal tree on the **full residual family** and allow restrictions and reoptimization. No observation depends on an unexposed weight. Under a comparison law $Q$, draw the nonexceptional exterior from its Gibbs law, and each exceptional tree's total number of ones independently from its Gibbs histogram. Keep the totals hidden even from the observation history used for analysis. Within a tree, defer the choice of pattern until the first relevant query. Every mode below has the same total histogram. Implement it by sampling from the stated mode conditional on the stored total.

An active tree has never been examined since becoming isolated. A query that is settled privately does not examine unselected trees. When a mode finishes a tree, reveal all its bits for analysis unless specific children are retained as active. Bits revealed only for analysis are not given to the testing policy. Previously examined bits may pad any later query. Break ties by fixed rules.

Write $f(p)=1-H_2(p)$ and $B(V)=1-\log_2(1+2^{-V})$. All divergences use bits. The reference cost for a mode is the divergence of the revealed pattern law from Gibbs. Section 4 justifies this bookkeeping under the exact count.

**Port rule, first priority.** If the query touches any active port, choose one such port and require it defective. Earn one test without processing other components. At each total choose uniformly among assignments with this port defective. The net payment is
$$1+\sum_i G_i\log_2\Pr_G(\text{chosen port on}\mid i),$$
where $G_i$ denotes the total histogram. Every required conditional probability is positive and the payment exceeds $g_v$ for every port, including internal ones.

**One selected leaf.** For a chosen leaf in a tree let $s$ be its Gibbs miss probability and $h$ the total histogram conditional on its being one. A zero forces the adjacent port one. The other two ports of that vertex lead to two independent pieces in the Gibbs law. Each is either an isolated positive pair, or a smaller tree with the severed link now dangling. The old vertex clause has already been satisfied.

Keep the probability $s$ of zero. On zero, use independent child tree Gibbs histograms and give each isolated pair double probability $w=.154$, splitting singles equally. Denote the resulting parent total histogram on zero by $m_0$, including the forced one. On one use
$$h'=(G-s m_0)/(1-s)$$
with uniform conditional patterns. Here $G$ in the numerator denotes the parent's total histogram. All entries are nonnegative, verified below. Thus this mode preserves that histogram exactly. In particular it never needs to change a predetermined count.

On a **real query miss**, leave tree children active with their weights hidden and contract the isolated pairs by [DRAFT §1](DRAFT.md). On a **real hit**, including a local zero masked by other items, finish the component. For a masked zero fill tree children uniformly at their weights. Do not claim any contraction on a masked zero. For $b$ pair children put
$$
V=bw+\sum_{\text{tree children}}g_{v'},\qquad
C=sbD_2(w\|1/9)+(1-s)D(h'\|h).
$$
Here $D_2$ is binary relative entropy. The cost $C$ is paid even on masked zeros, in expectation over both local outcomes. On the real miss, each projected pair loses at most one orientation bit on a single, so its extra test pays the double probability. The child targets count once as new active potential. Thus for public miss probability $p$ the comparison payment including continuation targets is $f(p)+pV-C$. For one component this is at least $B(V)-C>g_v$. The smallest checked slack using a lower approximation to $B$ exceeds .00023.

## 3. Simultaneous leaf contacts

After the port rule, let $a$ be the number of distinct active trees touched. At zero take the ordinary test. At one or two with one leaf each, use the single-leaf modes independently. For two put $z=s_1s_2$. Then $p\le z$ in the comparison,
$$f'(z)+V_1+V_2<0,\qquad f(z)+z(V_1+V_2)-C_1-C_2>g_{v_1}+g_{v_2}.$$
The bounds include arbitrary exterior padding.

For one or two trees with a multiple leaf contact, finish all touched trees using ordinary Gibbs conditional patterns at their totals. The joint miss is at most $.27(.5)^{a-1}$ and $f$ alone pays the targets. For three or four, also finish using Gibbs patterns. The miss bound is $.5^a$ and $f$ suffices. At five or more select one leaf in each of five trees, using ordinary Gibbs patterns just there. Observe privately only their OR. A hit earns one test, a miss earns none and restricts the current family. The miss bound is $.5^5$ and $f(p)-p$ covers the five targets. Reoptimize on each restricted family.

All these local claims are checked by [test_tree_packets.py](test_tree_packets.py). It lists three statuses per link (10, 01, 11), discards uncovered triples and counts by number of doubles, equal to the total minus the link count. This is a check of seven fixed polynomials, not a search over testing policies. All probability arithmetic is rational. After reducing a logarithm argument to $[1,2)$ the code truncates to 64 binary places and uses the odd series for $2\,\mathrm{atanh}((x-1)/(x+1))$ through degree 39. The tail is below $10^{-20}$ by the geometric bound at $1/3$. The code takes a lower endpoint and allows $10^{-16}$ for an upper endpoint. It uses $B(V)\ge V/2-.694V^2/8$ from $\ln\cosh t\le t^2/2$. The displayed decimal surpluses are rounded, not used as exact inputs.

## 4. Exact transfer and telescoping

Here are details to avoid conditioning on future counts. The exact law $P$ conditions $Q$ on total $k$. Under $Q$ this total has exactly the original Gibbs distribution, because every mode preserves its preselected root total. On histories inconsistent with the target, extend the assignment procedure by an arbitrary deterministic policy using only exposed data, for instance completing unfinished components by Gibbs conditional patterns. In particular do not use the remaining hidden weights to decide when to switch modes.

**Layer probability.** The event has probability $\Omega_K(1/\sqrt n)$. Choose at least $n/5$ bits with no two in a common clause by greedily coloring the co-occurrence graph of maximum degree four and taking a largest class. Expose its complement under the original Gibbs law. Each chosen bit is now independently forced one or Bernoulli(.2). For a given chosen bit, one neighbor per incident clause suffices to leave it free. These neighbors lie outside the class. The event they are all one has probability at least $.2^2$ by increasing-event correlation under the original product measure conditioned on all clauses succeeding (Harris inequality applied before conditioning). Thus the expected number free is at least $.008n$, so with probability at least .004 there are at least $.004n$ free. By [CHAINS §3](CHAINS.md), $\mathrm{Var}_G(|x|)\le n$. The conditional mean given the complement is therefore within $25\sqrt n$ of $m$ except with probability at most $1/625$. On the intersection the desired point lies within $O_K(\sqrt b)$ of the mean of a shifted binomial with $b\ge .004n$ trials. Stirling gives the claim for sufficiently large $n$. This also strengthens NETWORKS §3 to a two-sided count window.

**Exposure.** In the analysis history record exterior data, completed patterns and the two fixed bits at a split, including contracted pair orientations, but not pending child weights. Under $Q$ the unexamined components retain independent Gibbs weight histograms given this history. Indeed a split is used only on a real miss, which depends on the selected leaves and exterior, never on child weights once those leaves are zero. Conditional on zero the construction samples independent child weights. On a masked zero the children are completed immediately instead. Thus every step uses the local comparison laws above even if some earlier exterior bits provided padding. The procedure is a deterministic replay given the original labeled assignment. Conversely its completed record recovers that assignment. Complete all pending marks at termination, one at a time.

**Entropy accounting.** For each step let $q_i$ be the conditional probability under $Q$ of the new record given earlier records. Let $b_i$ be the corresponding reference Gibbs factor for those exposed bits. For a completed component this is its full Gibbs mass. For a split use $s$ times the Gibbs masses of the exposed pairs, leaving tree children out. Include the exterior once. Because the Gibbs law factors at a forced leaf zero, the product of all $b_i$ is $G(x)$, irrespective of the order of examination. Thus
$$
H(P)=2k+\log_2 Z+\mathbb E_P\sum_i\log_2(b_i/q_i)-D(P\|Q).
$$
Here $D(P\|Q)=O_K(\log n)$ by the layer probability. For a single-leaf mode the expected log ratio under the comparison law is $-C$: on a local zero, exposed pair patterns cost their divergences whether masked or not, and completed child trees have Gibbs law. On a one, only the changed histogram contributes. For a port it is the expected log conditional port probability.

Separately telescope minimum height minus the entropy of the projected assignment conditional on **public observations**. A real answer costs its binary entropy, a private answer does too but earns height only on a hit, and a forced port earns one without an answer cost. Projection drops at most the expected number of pair singles in entropy, since only those orientations are discarded. The no-goods exception is terminal and costs at most four units. Every real answer and private restriction is deterministic on the current projected assignment. These statements concern full families, not trees optimized on a type.

Add to each step the targets of activated children and subtract the targets of processed trees. The potential differences telescope. At each public history use a fixed supporting tangent to $f$ at the comparison upper bound in the decreasing cases, or at $1/(1+2^V)$ for a single leaf. This gives an affine statistic in the answer, permitting averaging over analysis histories with the exterior law unchanged. The sum of this statistic, log ratio, actual double credits and potential change has nonnegative conditional comparison expectation by §§2–3. No convexity estimate uses hidden information as public.

**Transfer error.** On each active step these statistics have bounded range since there are only finitely many shapes and modes and at most five processed trees. Evaluating at the true law instead costs $O_K(\sqrt{n\log n})$ in total by the chain rule for divergence, Pinsker and Cauchy–Schwarz. There are $O(n)$ activations because each removes at least one vertex, and nonactive steps need no comparison. The exterior itself has zero log ratio. At a terminal singleton any untouched active tree must be all ones. At minimum weight there are multiple orientations (root at any dangling endpoint and direct the true links away from its vertex, covering the root from outside). At every higher weight below full, choosing which links to double or which one to leave single still gives at least two assignments. Hence each terminal reveal is certain under $P$ but has comparison probability bounded away from one. The expected number of such reveals is $O_K(\log n)$ by the same divergence budget. This pays the unused targets and proves (1).

The smaller surplus than in a calculation that changes tree means is intentional. Here the original total distribution is preserved at every root. The estimates have not been independently peer reviewed.
