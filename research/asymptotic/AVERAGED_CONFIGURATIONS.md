# Replacing the worst history by a path sum

Unreviewed extension of HALF_PRICE. All weighted policies are unchanged. This note permits exceptional histories with many simultaneous configurations.

## Statistic and consequence

For a feasible post-test history h write w(h) for the maximum number of disjoint configurations of GLOBAL_EXITS whose vertices are all individually ambiguous given the history and total. The configurations are minimal residual pools of size at least three, triangles of minimal pairs, and simple three-edge paths of minimal pairs. Let

    J = max over complete input paths of Σ_h w(h).

For 2d<n≤3d and trees of depth T≤n, the conclusion of HALF_PRICE holds under the condition J=o(n²). In particular this follows from W=o(n). The new sufficient condition is stated in terms of time spent in these states. No assertion of strict separation between the two classes of optimal trees is needed.

More quantitatively, if a fixed ε>0 satisfies

    T ≤ n − .00148(n−d) − εn,

one path has Ω_ε(n) distinct histories each with Ω_ε(n) disjoint configurations of bounded size on individually ambiguous labels. These histories occur in runs of consecutive **ordinary** query indices. Skips and pair redemptions may intervene. The constants depend on ε only. The result does not show that such a path is impossible.

## Proof

Use ordinary epoch length cap 2L in HALF_PRICE, starting with at least 88L remaining slots of each type after reservations. Define r at every consistent ordinary prefix as the minimum number of vertices needed to meet the configurations in the ordinary residual family, after removing singleton positives and supersets. End at the first ordinary time t≥L with r≤q, or at 2L, for any chosen q>0. The product arguments use the resulting prefix code of length at most 2L. The deterministic policies allow the same stopping time. In particular all weighted local inequalities remain valid and r≤2L since deleting one label from every ordinary positive leaves a subgraph of the initial fork forest.

On the selected path G≤40L for the entire epoch, hence at every prefix. At any such time the ordinary configurations occur literally in the original history. Older requirements are represented by the retained forks, by fixed defective witnesses, or by inaccessible pending pairs. A redeemed pair has a fixed witness. An accessible subset creating a smaller literal clause would therefore already be present in the ordinary minimization. No earlier negative is omitted.

For ambiguity of a remaining label, choose one witness avoiding it per incoming fork edge and per ordinary positive. To avoid the label in the incoming forest, take centers except at negative centers or the single center to avoid, where both leaves suffice. If a leaf is negative and its center is the label to avoid, that center would be a forced singleton, which is excluded. A remaining label also cannot be the sole possible witness for an ordinary positive. Thus at most c+G+1+2L witnesses suffice, where c is the initial number of forks. To require the label defective instead, use the ordinary center construction and add it. The reserves allow either choice to be completed to the total, including arbitrary permitted orientations of hidden pairs. Thus w(h) counts the ordinary packing.

Call an epoch expensive if its last r exceeds q. Each prefix at times L+1 through 2L then has r>q. The union of a maximal disjoint packing of configurations of size at most A≥4, plus independent sampling at rate δ and repair of missed larger pools, gives

    r ≤ A w(h) + δn + 2L exp(−δA).

Only ordinary pools enter the sampling term. Choose δ=q/(4n) and A=max(4,ceil(ln(8L/q)/δ)) for 0<q≤L. The last two terms total at most q/2. Thus each of these L histories has more than q/(2A) disjoint configurations of size ≤A. If E epochs are expensive, then E≤2AJ/(Lq). The total local witness charge is bounded by

    3Σr ≤ 3qn/L + 6LE ≤ 3qn/L + 12AJ/q.

The finite estimate of HALF_PRICE with cap 2L therefore gives

    T ≥ n − .00148(n−d) − 500L − 2H − n/L
          − 4200000 nL/H − 3qn/L − 12AJ/q.

For a fixed ε choose L=ceil(τn) and H=√τ n, with τ>0 sufficiently small depending only on ε. Choose q=εL/24 for 0<ε≤1. Then A is bounded independently of n. For sufficiently large n all error terms except the last sum to less than εn/2. Before substituting the bound on E, this implies 6LE≥εn/2 under the displayed saving hypothesis. This proves the quantitative statement and contradicts J=o(n²). Larger ε gives an impossible depth hypothesis.

The proof uses one path, with its actual variable stopping times. Neither a typical input nor an average over random trees is assumed.
