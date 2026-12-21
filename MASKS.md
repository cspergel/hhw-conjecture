# What old padding can still do

Unreviewed refinement of [BRIDGE](BRIDGE.md), using [WINGS](WINGS.md) and the exposure argument of [TREES](TREES.md). The conclusion concerns the terminal experiment of a rolling minimax reduction. It is not a proof for all adaptive strategies.

**Proposed bound.** Keep the BRIDGE moves including §6. Either $R\ge H/10$ or, for sufficiently large $d$,
$$1.4R+.0042(B-10C)_+\ \ge\ .00029H+.027v+.089q+.057J.$$
Here $C$ is the expected number of fresh M components processed on a center query and $B$ counts in expectation only the following unpaid first contacts, after removing already known goods. Each involves just one fresh M, with no other candidate active in the test. A real query containing other candidates may instead be covered by the private rules below.

* One wing with **one or two** old positions. Count it only if the later x-before-y payment of WINGS §4 is not earned.
* The pendant y with **one** old position.

[CONTINUATIONS](CONTINUATIONS.md) removes the cases with specified independent padding from this list. An old position means a bit outside the currently processed fresh groups, not necessarily one already tested. In particular the bounds above include arbitrarily dependent old padding. Untouched components at a singleton terminal cost $o(H)$ as in §4 below.

## 1. Comparison probabilities

Keep the M odds $z=.235$ and ordinary mean $\mu=1.270715$. Write $\beta=.853$, $\rho=(1-\beta)/\beta$, $g=.0042$, and $f=1-H_2$. Work first in the unconditioned reference experiment $Q$, running the exact problem's deterministic choices on the observed history. Extend the choices canonically after an impossible history. Do not give the policy access to hidden totals or stop it based on their realized values.

Use these comparison laws.

* Ordinary triples, in first-touch order, have $s=.585,w=.177$, mass $sw$ on 011, $s(1-w)/2$ on each of 010,001, $c=sw\rho$ on 111, $e=(\mu-1-sw-2c)/2$ on each of 110,101 and the remaining mass on 100. Their entropy plus $1-\log_2(1+2^{-w})$ exceeds $2\mu+.00030$.
* Four-sets use the positive Gibbs law at odds .234 adjusted to mean $4/3$. Transfer the required difference of means from the weight-one bucket to weight two, uniform within weights. This retains more than .11 after the original height allowance. Other exterior bits and network components use the original Gibbs laws at odds .25. Use the full laws before any type or layer conditioning.
* The M comparison law $P_z$ and all query rules are as in WINGS with the changes below. A fresh center earns .05. Other paid M components earn at least $g$ each.

**Public miss bound.** Conditional on a public history of $Q$, the probability that $j$ distinct live old bits all miss is at most $\beta^j$. The statement excludes specially reserved spares in CONTINUATIONS. Remove bits fixed zero by real or private misses. Bits known positive cause no difficulty. It is not necessary to detect goods implied by the exact count: such positions are still subject to the comparison calculation if queried. One may remove redundant bits at the policy level before applying these rules.

To prove the bound, fix the public history including auxiliary observations but not the labels revealed solely for analysis. Each ordinary completed block, Gibbs block and modified joint block has mass ratio at least $\rho$ for changing one live zero to one while respecting that history. The Gibbs case follows from positivity and the odds. The ordinary and modified cases are verified in [test_masks.py](test_masks.py). A positive test remains positive. A negative test fixes all its positions, so none of its zero positions is still live. An observed history fixes the sequence of block choices and label order. Integrating hidden variables is allowed whenever the flip preserves the other variables and the ratio bound. In particular:

1. An ordinary projected spare has odds $w/(1-w)$, summing the two single orientations. Projection occurs only on a miss with no previous test of the group, so no earlier constraint distinguishes those orientations.
2. A special projected M block uses the live pattern law in §2 directly. The removed orientation is canonical. Its earlier answer is fixed.
3. A local OR within a larger positive test need not be preserved. Thus the joint laws used with padding must pass the flip check even across a local miss-to-hit change. Only the unpadded two-wing mode can use a check restricted to a local hit. On its miss the two selected bits are gone.
4. A pending return mark on xy is still Gibbs conditional on the wings. No decision to retain such a mark depends on private label values.

Equivalently the density on completed blocks on the fixed branch is a product of their selected pattern masses times the public restrictions, normalized. Unexamined factors integrate to one. Conditioning on the other positions therefore bounds the chance of a zero by $1/(1+\rho)$. Iterating gives the claim. This argument would fail on a fixed-weight slice.

## 2. Modified query rules

Use the ordinary, fresh M, center and return rules in WINGS §2, with the new $w,g$ and the new masses above. The finite mixed-query checks use .085788 as an upper bound on the ordinary payment. A multiple ordinary contact now has the extra miss factor $(1-w)/2$. For a private six choose one bit per candidate as before. On steps involving only ordinary candidates the original private four rule can be used.

For the special cases of WINGS §3 make these changes.

**One M, two noncenter bits, no padding.** For ab or ay up to symmetry use the WINGS weight-preserving split, but miss at weight two with probability .3 and take only **one** contraction on a hit. On an ab hit retain both positive pairs and contract one. On an ay hit impose the positive triangle and perform its first symmetric reduction. Both leave a free bit and a positive pair. Given total $i$ on a hit distribute $i-1$ ones uniformly over legal residual patterns. The counts are 2,3,1 at $i=2,3,4$. On a miss the center is fixed and the remaining position is free. With $Q_i$ the original M weight histogram and $y=Q_1+.3Q_2$, let $P'$ be the joint law of answer and projected pattern. The net gain is
$$f(y)+(1-y)+H(P')-H(P_z)>g.$$
Canonical lifts recover the original generated pattern without orientation cost. The residual law passes the flip bound on either branch.

**Two fresh M's with one noncenter bit each.** Use the joint weight-preserving rule of WINGS §3. The parameters for wing-wing without padding, wing-pendant and pendant-pendant are respectively .628, .394, .430. The latter two allow any padding. The comparison payment exceeds $2g$ in all three cases.

**Two wings from different M's with padding.** At each combined weight multiply local miss masses by $3/4$ and leave local hits unchanged, then renormalize within that weight. Call the resulting joint law $L$ and its local miss probability $u$. The selected fresh variables are independent of the old padding given the public history under $Q$. The public miss probability is therefore at most $\beta u<1/2$. Direct calculation gives
$$ f(\beta u)-D(L\Vert P_z\otimes P_z)>.0118>2g.$$
This uses the supporting tangent at $\beta u$ and preserves the total law. The decrease in joint miss probability pays for the entropy loss. This is why a comparison of the raw unmodified misses alone is insufficient.

**Other padded contacts.** On one fresh M use the unchanged law. A double noncenter contact plus one old bit, a pendant plus two old bits, or a wing plus three old bits has miss probability at most the corresponding local miss times $\beta^j$, with $j=1,2,3$ respectively. These bounds are below one half and each earns $g$ via $f$. Extra padding can only improve these comparisons. Unpadded singletons and three noncenters work as before. The WINGS §4 return mark still applies to an otherwise unpaid wing. No gain is claimed merely for having hidden information about a mask.

## 3. Returning to the ledger

Keep the stock and count estimates of BRIDGE. The mean of every population is unchanged. At the stop replace the ordinary surplus by $.00030h$. The M contribution is bounded below by
$$-.00362M+.0042(M-B)+.0458C.$$
This pays $.00030(1.308)M$ and leaves at worst the claimed residual penalty. The lower coefficient on stock does not weaken the previously reserved margins on $v,q,J,E,R$ or the two extra cycles. The original no-switch check still applies. The remaining $.00001H$ slack absorbs the sublinear error.

## 4. Why adaptivity and exact counts do not invalidate the bound

As in TREES §4 and WINGS §5, impose the rounded population counts, or types, in the latent experiment. When a special joint mode is used it need preserve only the sum of its input counts, never the individual original labels. The layer or type conditioning costs $O(\log(n+1))$ divergence in total, for $n$ residual bits. The network count is within bounded distance of its Gibbs mean, so the two-sided layer estimate applies. Exterior ordinary free bits have mean one fifth. Rounding is adjusted in a largest population by bounded amounts.

There are **two distinct transfers**. For pattern entropy and the expected local credits use the completed-label history, as in TREES. The reference log mass is controlled by the conserved counts or types. The difference for a special kernel is its expected log reference-to-comparison ratio. For the public miss bounds instead use the chain rule for divergence on the public observation record, a deterministic function of the latent run. The sum under the exact law of conditional binary divergences between the true and comparison answer laws is $O(\log(n+1))$. Hence replacing true public miss probabilities in bounded affine tangents by their comparison counterparts costs $O(\sqrt{n\log(n+1)})$ by Pinsker and Cauchy–Schwarz. The number of observations is linear since private steps consume marks and other steps decrease height. Use this public transfer for bounds on old padding, not the distribution after exposing hidden bits.

When a payment includes doubles on a contracting miss, the conditional expectation of their number under the comparison given the exposed past is the local double probability times the miss probability: the other positions of the contracting pair have been untouched. After the local transfer this identity uses the **actual** probability of a miss up to the same total error, by applying the transfer to the bounded difference between the double count and that multiple of the miss indicator. The public transfer can then be applied to the combined affine statistic. Terminal unused fresh patterns have constant comparison surprise since the exact assignment is determined. Their expected number is $O(\log(n+1))$ by the label-record divergence. This proves the proposed bound subject to the predecessor lemmas.
