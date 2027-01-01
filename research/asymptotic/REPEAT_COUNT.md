# Counting repeated appearances in adaptive tests

Unreviewed research draft. This extends the density range of [Mixed fresh and previously tested items](INTERLEAVED_GAIN.md) and gives a larger quantitative gain near the lower golden density. The HHW worst-case question remains open.

Write $h$ for binary entropy and $p=d/n,\ q=1-p$. In the uniform weight-d problem let L denote the expected number of tests. For $.19\le p\le .276$,

$$(1-.99c)L\ge\log_2\binom nd+c(n-2(n-d))-O(\log(n+1)),$$

where $c=.0003$. For $.19\le p\le .191$ take $c=.003$. In particular at $p=(3-\sqrt5)/4$ up to rounding, the asymptotic gain over entropy per item is greater than .00023 bits. Throughout the interval there is a positive gain, since $.99h(p)>1-2p$ (check .19 then use monotonicity). These are lower bounds, not claimed optima.

## Why repeats matter

If all probes were balanced, the total expected number of live item appearances would be at most twice the number of goods, since each miss removes all its tested items. If each probe needed at least one old item, introducing all n items would then leave room for at most $2(n-d)-n$ probes, fewer than entropy requires. The qualifications are biased probes, tests of entirely fresh items, and very wide tests. We handle all three below.

## Conditional comparison

Use the public batch history and independent reference of [Layer average](LAYER_AVERAGE.md) with batches of widths 8 through 15 when splitting tests of width at least 16. As there, the original test is recovered by stopping batches on the first hit. Remove fixed goods. Skip initially forced tests. If a batch is forced positive by an earlier batch miss, count its probe with no further charge (it is funded by its predecessor). It may simply leave fresh labels unintroduced.

Initially all labels are fresh. On first use, transfer a fresh label to the exterior, with the following exception in the general interval. On an entirely fresh triple hit keep those labels as a pending positive triple. Each pending triple carries credit $P=.0008$ and is retired fully into the exterior on its next contact. For the narrower interval use no pending triples and put $P=0$. Keep the normalized reference law as independent fresh bits, independent pending triples conditioned positive and the exterior conditioned on its positive clauses. The actual true law is uniform on the given layer. Its full relative entropy to the reference is $O(\log(n+1))$.

For a batch let w be its width, f the number of fresh labels introduced, u the reference miss probability and V the total pending credit. We show, with a uniform strictly positive margin,

$$1-h(u)\ \ge\ \mathbb E_{\rm ref}[V_{\rm before}-V_{\rm after}]+c(f+.99-2wu)+\mathbf1_{w\ge8}u.$$

For a trivial continuation hit take $w=f=u=0$. In general $u\le q^w$ by positive association. Use $1-h(u)\ge K(u-.5)^2$ with $K=2/.694$.

* At widths 4 through 7 it suffices to pay $wP+c(.99+w(1-2u))$. The quadratic minus this cost decreases through $.81^4$. Check that endpoint with w=7. At widths 8 through 15 use the same check at $.81^8$ with w=15 and add u for continuation.
* At widths at most three with $f<w$ and no pending retirement, the required payment is at most $c(-.01+2w(.5-u))$. Completing the square suffices since $cw^2<.01K$.
* With one pending triple contacted, its one-bit hit probability is $\alpha=1/(1+q+q^2)$. Unpadded this is below .445. With any live padding the hit probability is at least $1-.81(1-1/(1+.81+.81^2))>.518$. Two members of the same triple give at least $2/3$. Thus $|u-.5|\ge.018$ and $K|u-.5|^2$ pays $P+6c|u-.5|$ for $c=.0003$. With two or more pending triples the hit probability is at least $1-.595^2$, sufficient for $3P+6c|u-.5|$.
* For entirely fresh width one or two, $u=q^w\ge.724^2$. At width two use the worst lower endpoint $.724^2$ with $c=.0003$, or $.809^2$ with $c=.003$. For width one use .724. An entirely fresh triple in the narrower range has $u\ge.809^3$ so $K(u-.5)^2\ge .003(.99+3(1-2u))$ with strict slack. In the general interval the pending rebate gives the quadratic
$$K t^2+P(.5-t)-c(.99+6t),\qquad t=.5-u,$$
whose global minimum is positive.

The conditional true deficit pays the same inequality in true expectation up to a constant times conditional divergence. Indeed all linear errors are bounded by a constant times the square root of that divergence by Pinsker, and the entropy error has the same bound by the square-root argument in Layer average. Absorb both using the fixed strict slack. Summing costs only $O(\log(n+1))$ in total.

At a true leaf the public history identifies the word, hence its residual reference surprisal has expectation $O(\log(n+1))$. It bounds both the unintroduced count and final V up to a constant factor. True answer entropies sum to $\log_2\binom nd$. Each batch miss removes w distinct goods, so their total is at most n-d. Each continuation subtracts one from the batch count, leaving the number of original tests processed. Skipped original tests can only increase the claimed lower bound on L since $1-.99c>0$. This proves the assertion.

Run `python -B -m unittest test_repeat_count` for arithmetic checks.
