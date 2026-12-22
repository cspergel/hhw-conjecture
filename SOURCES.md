# Charging a mask to the item removed by a miss

Unreviewed continuation of [BRIDGE](BRIDGE.md), [MASKS](MASKS.md) and [CONTINUATIONS](CONTINUATIONS.md). Use their first-failure setting and $H=\lfloor d/80\rfloor$. Letters for the rolling phase are as in BRIDGE. In the terminal experiment call a bit old once it is available as padding rather than as a fresh candidate. "Exterior" means the terminal free items, four-sets, A components and linked triple network, including its dangling endpoints.

**Proposed necessary condition.** Either $R\ge H/10$ or
$$
1.4R+.00403(B-4C)_+
\ \ge\ .00029H+.012v+.045q+.040J. \tag{1}
$$
Here $C$ counts fresh M center contacts in expectation. The new $B$ counts only unpaid sparse contacts as defined below. **No contact counted by B can use even one exterior item as padding**, regardless of its dependencies. Many previously processed ordinary triples and M components are excluded as sources as well. The improvement concerns which contacts are counted, with smaller coefficients on several favorable terms.

If $R\le .0001H$, some realization of the terminal comparison at the exact count has more than $.0016H$ near-balanced sparse misses using **pairwise disjoint sets of original blocks** (for sufficiently large $H$). This is a packing statement, not probabilistic independence or a prefix of the original optimal tree. It does not exclude those misses.

## 1. One charge per old zero

Use $a=.0081$, $g=.00403$, $f=1-H_2$, $B_0(w)=1-\log_2(1+2^{-w})$. Prepay $a$ for every zero in a protected population. Its label as protected is public, but its value need not be known. A sparse query of MASKS involving at least one protected item gets its full $g$ without needing independence:
$$f(y)+ay\ge B_0(a)>.00403,$$
where $y$ is the real conditional miss probability. Charge one designated protected item only on a miss. On a hit the item keeps its protection. A miss fixes the item zero and removes it permanently. This is a pathwise bound on total expenditure by the number of protected zeros. The one query in this rule touches only one fresh M and no other candidate. Use its unchanged law and do not claim an additional return payment for it.

The rule is limited to these otherwise unpaid cases. If a specially reserved spare of CONTINUATIONS is required, its own .017 allowance takes priority. Do not spend two allowances on a single miss. Give this protection rule priority over starting a continuation on independent padding. This keeps the exterior separate from those continuations. Old items may still participate in arbitrary earlier ORs. An old item on which an auxiliary private test did not actually observe the real answer is not removed by a private miss unless selected.

## 2. Financing all exterior positions

At the terminal cut use the exact layers of MASKS. For example the free population costs $.8aF+O(1)$, as the count there is $F/5+O(1)$. Its total loss, including the old entropy term, is bounded by
$$
 (1/3-\log_2(5/4)+.8a) F\le .135 X
$$
using $F\le7.5X$ of BRIDGE. For four-sets spend $8a/3$ per set, and for A at most $5a$. The network needs a more precise bound because high link degree raises the mean and also reduces the number of bits needing protection.

Let $i$ be the link degree of a vertex. Write $m_i^0=5i/9+(3-i)/5$, $r_i=(4/9)^i(.8)^{3-i}/.715^i$, and
$$
d_i=m_i^0-\mu+\left(i/9+(3-i)/5\right)r_i/(1-r_i).
$$
The log derivative in BRIDGE §4 gives both
$$
5u/9+\sum m_i^0\le m_g\le 5u/9+\mu v+\sum d_i .
$$
Use $\sum d_i$ instead of $.502v$ in $X$. Replace the uniform .0719 in NETWORKS by the degree-specific lower bounds $s_i$ there at reserve 1/4. These are obtained using no dangling endpoints in the insertion estimates, still valid because the extra term per dangling endpoint is positive and fewer predecessors only help. The net amounts per vertex are as follows, rounded down.

| Degree | $s_i$ lower bound | $s_i-.135d_i-a(3-m_i^0)$ lower bound |
|---|---:|---:|
| 1 | .07226 | .05266 |
| 2 | .08274 | .03810 |
| 3 | .09234 | .01386 |

There is no reliance on independence after the cut. The number of network zeros to be covered is at most $\sum(3-m_i^0)+4u/9+O(1)$ on the selected count layer. Each dangling endpoint now costs at most
$$e=.25+.135(.223)+4a/9=.283705.$$
Since $2e>1/3+.135(.667)$, BRIDGE (2) pays for cleanup as well. Vertex removals of class $q,J$ retain respectively more than .045 and .040 after their count loss and stock charge. The R allowance 1.4 still suffices. The first extra cycle of BRIDGE §6 costs at most $.2p$ in $X$ rather than $p$: just one hit in five can decrease the control variable, by at most one. Partial cycles start with misses. The other cycle still costs at most $.27w$ in $X$.

## 3. Protecting newly examined blocks

Here are explicit sufficient rules. They limit the possible origin of the remaining dependent masks. A candidate is a group actually processed, not one present in a skipped portion of a private query. Keep the ordinary law of MASKS and its first-touch ordering. The mean number of zeros in a fresh ordinary triple or M under the comparison is $3-\mu$ or $4-\eta$ respectively. For a group of protected fresh candidates reserve $a$ per remaining zero, including any spare. A primary miss removes at least one zero per such fresh candidate, which is subtracted before reserving. A projected spare costs at most the original zeros, since a single in the pair has one zero and a double none.

For a step without an active continuation write $(i,j,k,r)$ for the WINGS counts of ordinary, fresh noncenter M, fresh center M and marked returning center. Outside the exceptions below, **protect all newly examined ordinary and fresh M blocks**. Do not newly protect the returning component. Use the private six rule for six or more candidates, including when all are ordinary, and the real answer below six. Private six chooses one bit per selected component. On real ordinary contacts contract the isolated pairs when each ordinary contact is single and the test misses. The bounded terminal exception now involves at most five contractions.

For verification put $N=i+j+k+r$, $s=.585$, $w_0=.177$, $b_0=.085788$, and use the M probabilities of MASKS. Put
$$
U=s^i\Pr(a_M=0)^j\Pr(x_M=0)^k(2+z)^{-r},
$$
$$
T=b_0i+g(j+r+5k)+a[(3-\mu)i+(4-\eta)(j+k)] .
$$
For $N<6$ the sufficient comparison is
$$
\min_{y\le U}\{f(y)+[iw_0+a(i+j+k)]y\}>T,\qquad 0\le y\le1.
$$
With a multiple ordinary touch drop $iw_0$ and replace $U$ by $U(1-w_0)/2$. At $N=6$ replace $iw_0$ by $-1$ for the private step. The inequality is only needed if there is a fresh group. For a step containing only returning centers use the prior payment. The target $5g$ for fresh centers leaves the $4C$ in (1). The checks use the same affine comparisons as MASKS, with the additional linear term for zeros deleted immediately. The reference expectation for total zeros uses only the new group laws, so its transfer uses the label-record budget. Actual immediate deletions use the public miss probability. The same argument transfers those separately. On a private six the five or fewer candidate cases are not applied.

The following exceptions have $k=r=0$. Unless the rule explicitly protects a newly processed block it remains unprotected. In each case still use the existing test payments of MASKS, the spare rule or the independent continuation when applicable.

* **One ordinary alone.** Protect it for a multiple ordinary contact, an unpadded singleton or at least three additional ordinary old positions satisfying the .853 bound. A singleton with one or two such positions can remain unprotected. When using the old position bound do not count reserved spares.
* **One ordinary and one noncenter M.** Protect both for a multiple ordinary contact or at least one additional old position satisfying the .853 bound. Otherwise leave both unprotected.
* **Three noncenter M's.** Protect all three if there is at least one additional old position satisfying the .853 bound. Otherwise they may remain unprotected.
* **Two noncenter M's.** Protect both for the two-pendant mode. Change its bias from .430 to .390. It still passes the live-bit flip bound and its comparison payment exceeds $2(g+a(4-\eta))$. Use it when each contributes just its pendant, with or without padding. Otherwise no protection is required.
* **One noncenter M.** Protect for an unpadded singleton, all three noncenter positions without padding, or the unpadded projected two-position rule of MASKS. For the latter use the entire original zero count as an upper bound. Otherwise keep the prior payment rules, using §1 when applicable. These other branches need not produce a protected block.

For steps with active continuations use CONTINUATIONS unchanged, with the lower ordinary and M targets as there. Protect fresh centers using $.05>5g+3a$; a positive four-bit block has at most three zeros. No other newly exposed blocks need protection there. Continue to reserve the .017 spares separately. New continuation children are formed only from unprotected blocks. Assign an original position to each surviving bit. A contracted pair keeps a single spare position, never used for a second incarnation after it has been removed.

[test_sources.py](test_sources.py) checks the comparisons with the rational logarithm enclosures of test_tree_packets. The close ordinary-only case with two single contacts is why the immediate miss deletions were included in the calculation.

## 4. Final inequalities

Let $B$ be the expected number of otherwise unpaid sparse M contacts still unpaid at termination. This excludes contacts paid later on an x-before-y mark and excludes the protected or reserved charges. Before recording a sparse contact as potentially unpaid, also check its comparison miss probability at the public history. Outside $(.46,.54)$ the entropy deficit alone suffices because $f(.46)>g$. Use the tangent at the corresponding endpoint. This choice is determined without seeing the answer. A paid contact cannot collect another payment by a later return. As in MASKS any terminal unexamined slots are accounted for in the sublinear error.

Using §§1–3, the position term after allowing for B is at least $-.00362M+g(M-B)+4gC$, apart from the prepayments already counted against the relevant sources. This covers the $.00030(1.308)M$ stock cost since $.00362+.00030(1.308)<g$. With the other BRIDGE estimates the excess is at least
$$
.00030H+.012v+.045q+.040J+.088b+.17A+.18E+.10p+.03w
-1.4R-g(B-4C)_+-.037HI-o(H).
$$
Here $p,w$ count the optional cycles, not probabilities. If $I=1$ and the terms in $b,A,E,p,w$ do not absorb $.037H$, then $b<.43H$, $E<.21H$, $p<.38H$, $w<1.24H$. As $R<H/10$, we have $q+J,v+A+M\le H+2w<3.5H$, $u\le10.5H$, $c\le3.6H$. The revised $X$ is below $10H$ for large $H$. BRIDGE §6 would give
$$3d+2\le10.5X+u+3H+4(b+E+R+2w)+2(A+M+E+R+p)+c+R+w<240H,$$
impossible. This proves the proposed (1).

## 5. Extracting disjoint dependencies

Suppose $R\le .0001H$. By (1), $B\ge .00015H/.00403$. Consider **all** sparse attempts meeting the unpaid eligibility criteria before the answer, including any later rescued by a center payment. Their expected number is at least $B$. Each has comparison miss probability above .46. The public divergence transfer from MASKS §4 gives at least $.46B-o(H)$ expected real misses on these attempts. One must not condition on failing to earn a later payment here.

On any realized experiment, form one hyperedge per such miss. Include its fresh M block and the original blocks of its one or two padding positions, ignoring duplicates. Only ordinary triples and M blocks can occur because all exterior items were protected. A block is the fresh recipient at most once. Each time it is a source on one of these misses a distinct live position is removed. At most three such removals are possible per block. For an unprojected M at least one of its four bits is positive, and any projection has already reduced its size to at most three. Ordinary triples have at most three positions. Projected continuation spares have their own reserve and cannot be sources here. Thus degree is at most four, and edge size at most three. Greedy selection discards at most $1+3(4-1)=10$ edges per chosen edge. Some realization therefore has more than $.0016H$ disjoint edges for sufficiently large $H$.

The selected edges need not be probabilistically independent. Earlier positive clauses may couple different selected blocks through other positions. The unresolved alternatives are now many rolling fallback moves or substantial dependence generated inside the ordinary and M populations. A purely local count of masks does not exclude either.
