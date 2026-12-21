# Independent padding after a masked hit

Unreviewed addendum to [MASKS](MASKS.md). A close comparison in this argument requires changing the common noncenter payment from .0042 to **.00403**. The resulting alternative is $R\ge H/10$ or
$$1.4R+.00403(B-10C)_+\ge .00029H+.027v+.089q+.057J$$
in BRIDGE notation. Indeed $.00362+.00030(1.308)<.00403$ and $.05-.00403>10(.00403)$. The component letters below are local to this note.

Exclude from the unpaid count B all three sparse patterns in MASKS if **all** their padding is drawn from the independent pool defined here. They can occur interleaved with other tests. This does not cover an arbitrary bit merely because it is free in the exact testing problem.

## 1. Entry and exposure

Use $z=.235$. Under the comparison experiment, label as independent pool items the initial free exterior bits with odds .25, and the untouched a,b released by a masked y miss on an otherwise fresh M under its ordinary Gibbs law (x forced one, leaving two independent bits of odds $z$). Remove a pool label on the first observation using that position. Do not expose the values of these bits privately in advance. They remain independent of the past under the comparison law. The designation can be determined without seeing private labels. In particular a mere hit on a query containing a free bit does not let us treat it as fresh later.

For a sparse test on a fresh M with independent padding let $p$ be the comparison miss probability. Use the unmodified Gibbs law. With just one wing and one pool item, $f(p)>.00403$. For y with one item w, keep a G component on a hit. For a wing a with two items u,v, keep a J component on a hit. Give G target .0174 and J target .00533. In either case $f(p)+(1-p)g_{\rm child}>.00403$ by direct substitution for each choice of padding odds. We claim no further x-before-y payment for an M processed this way.

A retained component is a full group of positions isolated from the other active components. Its comparison law is the product with the original odds restricted to its positive clauses. On a hit only reveal the answer, not the member values. A retained component is always processed at its first subsequent examination. Private tests settling a query by other components are not examinations. New children below arise only on real misses. Given such a miss, the restrictions on the touched components factor, even when other items were in the query. All bits outside a retained child can be exposed for analysis. Under the comparison law the active children stay independent of this history.

## 2. Five small components

A string is a required-positive pool. The following row gives an upper bound $u$ on local miss probability, a lower bound $V$ for a payment or child target **on a real miss**, and the target $g$ to recover when processing the component. Use the low row whenever the probability is at most the indicated low cutoff.

| Component | Clauses | Low cutoff (then $V=0$) | Otherwise $u$ | Otherwise $V$ | $g$ |
|---|---|---:|---:|---:|---:|
| T | xab | .336 | .610 | .088 | .04330 |
| H | xb, xy, yw | .336 | .610 | .088 | .04330 |
| G | xab, xy, yw | .360 | .657 | .04330 | .01740 |
| K | xab, xy, av | .360 | .776 | .04330 | .01740 |
| J | xab, xy, auv | .350 | .758 | .01740 | .00533 |

All positions have odds $z$ except that the following may also have odds .25: every T position, endpoints b,w of H, a,b,w of G, v of K, and u,v of J. These sets include all inherited possibilities under relabeling.

On a real hit retire the component. On a real miss delete queried items and then clauses satisfied by forced ones. Above the low cutoff use the following rules.

* On J, testing b leaves G. Testing u or v leaves K. Testing b with u or v leaves H.
* On G, testing a or b leaves H. On K, testing b leaves H.
* A sole remaining triple becomes T. Otherwise choose an isolated positive pair and contract it. Any unneeded remaining constraints can be kept but their positions become ordinary old items. No height gain is claimed by discarding a constraint.

The small table is checked for every local subset and inherited choice of odds by [test_continuations.py](test_continuations.py). For a contracted pair the double probability is at least $z/(2+z)>.105$. Use .088 of this expected payment and attach a reserve of .017 to the resulting spare. The spare's probability of being zero can exceed .853, so **never apply the MASKS flip bound to such a bit**. The reserve pays as follows. On an observation where a special old-bit bound would be needed and any reserved spare is used, we can instead use $f(p)+.017p$, spending a reserve only on an actual miss when the position disappears. This is greater than $2(.00403)$ for every $p$. In that case use the unchanged fresh M law, not the padded two-wing tilt. In the exceptional combination in §3 use the indicated additional miss credit. No reserve can be spent twice. On other steps a spare can be treated as arbitrary padding. For all other live bits the old flip comparison still holds because the contraction occurred on an isolated pair and subsequent public OR constraints remain increasing on the live positions.

## 3. Mixed queries

Whenever a query examines any of these components, include them as candidates together with ordinary triples, new M contacts and returning centers as in WINGS. If there are seven or more candidates, select seven including an active component. Observe privately the OR of **all queried positions in these seven**, earning one on a hit and zero on a miss. Retire these seven, with no new children or pair payments. Leave the rest untouched. Otherwise use the real answer. Nonactive fresh M candidates on such steps use the unchanged Gibbs law and earn .05 at a center or .00403 otherwise. Returning marked centers earn .00403. Ordinary triples still use the new packet from MASKS with its usual contraction on a single-position miss.

For each candidate use the rows above or the following bounds $(u,V,g)$: ordinary triple $(.585,.177,.085788)$, ordinary multiple contact $(.241,0,.085788)$, noncenter M $(.731,0,.00403)$, center M $(.220,0,.05)$, returning center $(.448,0,.00403)$. The ordinary target here is a conservative upper bound. Set $U=\prod u$, $V_*=\sum V$, replacing $V_*$ by $-1$ on private steps. Except for the single combination below, the checker verifies
$$\min_{0\le p\le U}\{ f(p)+pV_* \}\ge\sum g.$$
It uses the lower quadratic for $f$ when the quadratic minimizer is allowed, and otherwise the first four even powers of $1-2p$ at $U$, with $\ln 2$ bounded above by .694. All omitted powers are nonnegative and the truncated function plus $pV_*$ is decreasing up to $U$ in the latter case. As in TREES, a supporting tangent at the constrained minimum suffices for transfer.

**Exception.** One J above the low cutoff and one noncenter M require .00936. For J every miss probability above .64 is a singleton b test, with probability between .756 and .758. Below .64, the public miss is at most $.64\Pr(a_M=0)$. With a pendant or multiple M bits use $.758\Pr(y_M=0)$. For a single wing and high J singleton, the unpadded probability is at least $.756\Pr(a_M=0)$. With additional ordinary old padding it is at most $.758\Pr(a_M=0)(.853)$. On each indicated interval $f(p)+.0174p>.00936$. With a reserved spare use $f(p)+(.0174+.017)p$ instead. This latter distinction matters for previously contracted pairs.

## 4. Transfer

All new transitions preserve the original comparison probabilities on assignments before projections. Splitting the reveal of a component into its OR and conditional patterns just factors its probability. Retain the fixed original count law via the two transfers in MASKS §4. On a miss, the conditional double credit of a contracted pair depends on the local odds only. Unused active children at a singleton cost $O(\log(n+1))$ in expectation by the label-record divergence, since their comparison pattern laws have maximum mass uniformly below one. There are only linearly many activations, as each descendant has strictly fewer live positions than its parent. The new targets telescope and unused spare reserves can be dropped.

A sparse test with a genuinely dependent padding item is still outside this extension. In particular a previous positive answer coupling two otherwise free bits is not an independence certificate.
